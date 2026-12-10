"""PostgreSQL + pgvector: one table per strategy and embedding model (chunks_legal_unit, chunks_fixed for bge-small;
chunks_legal_unit_bge_base for bge-base).

Index modes on the embedding column:
  exact    no ANN index; every search scans all rows, so it is the recall ceiling
  hnsw     graph index, m=16, ef_construction=100; searched with hnsw.ef_search=64
  ivfflat  k-means lists, lists=round(sqrt(rows)); searched with ivfflat.probes
Both ANN modes use iterative_scan = relaxed_order (pgvector >= 0.8), so filtered queries return k rows.
A table holds one ANN index at a time: building one mode drops the other.
"""
import math
import os
import re

import numpy as np
import psycopg
from pgvector.psycopg import register_vector

from rvs.stores.base import Hit

PG_DSN = os.environ.get("PG_DSN", "postgresql://rvs:rvs@localhost:5433/rvs")  # same as .env.example
INDEXES = ("exact", "hnsw", "ivfflat")
HNSW_M = 16                # links per node: the usual default, a good recall/size balance at this scale
HNSW_EF_CONSTRUCTION = 100 # candidates while building: more = better graph, slower build
HNSW_EF_SEARCH = 64        # candidates while searching: >= k (5, or 20 for the reranker)
FIELDS = ("chunk_id", "regulation", "unit_type", "article_key", "articles", "paragraph", "title",
          "text", "content_hash", "strategy")
NAME = re.compile(r"^[a-z_]+$")  # strategy names go into table names


class PgVectorStore:
    def __init__(self, strategy: str, index: str = "exact", probes: int | None = None, dsn: str = PG_DSN,
                 model: str = "bge_small"):
        if index not in INDEXES:
            raise ValueError(f"index must be one of {INDEXES}")
        self.strategy, self.index, self.probes, self.model = strategy, index, probes, model
        self.conn = psycopg.connect(dsn, autocommit=True)
        self.conn.execute("CREATE EXTENSION IF NOT EXISTS vector")
        register_vector(self.conn)
        self.version = self.conn.execute(
            "SELECT extversion FROM pg_extension WHERE extname = 'vector'").fetchone()[0]
        self.iterative = tuple(int(x) for x in self.version.split(".")[:2]) >= (0, 8)
        self._index_checked = False

    @property
    def table(self) -> str:
        if not (NAME.match(self.strategy) and NAME.match(self.model)):
            raise ValueError(f"bad strategy or model name {self.strategy!r}, {self.model!r}")
        return f"chunks_{self.strategy}" + ("" if self.model == "bge_small" else f"_{self.model}")

    def reset(self, strategy: str, dim: int = 384) -> None:
        """Drop and recreate the strategy's table, with the full-text column and its GIN index."""
        self.strategy, self._index_checked = strategy, False
        t = self.table
        self.conn.execute(f"DROP TABLE IF EXISTS {t}")
        self.conn.execute(f"""
            CREATE TABLE {t} (
                chunk_id text PRIMARY KEY,
                regulation text NOT NULL,
                unit_type text NOT NULL,
                article_key text NOT NULL,
                articles text[] NOT NULL,
                paragraph text,
                title text NOT NULL,
                text text NOT NULL,
                content_hash text NOT NULL,
                strategy text NOT NULL,
                embedding vector({int(dim)}) NOT NULL,
                tsv tsvector GENERATED ALWAYS AS (to_tsvector('english', text)) STORED
            )""")
        self.conn.execute(f"CREATE INDEX {t}_tsv ON {t} USING gin (tsv)")  # for keyword search (Subplan 5)

    def upsert(self, chunks: list[dict], vectors: np.ndarray) -> None:
        cols = FIELDS + ("embedding",)
        sql = (f"INSERT INTO {self.table} ({', '.join(cols)}) VALUES ({', '.join(['%s'] * len(cols))}) "
               f"ON CONFLICT (chunk_id) DO UPDATE SET " + ", ".join(f"{c} = EXCLUDED.{c}" for c in cols[1:]))
        with self.conn.transaction(), self.conn.cursor() as cur:
            cur.executemany(sql, [[c[f] for f in FIELDS] + [v] for c, v in zip(chunks, vectors)])

    def build_index(self) -> dict:
        """Create this mode's ANN index (none for exact) after dropping any other one, then ANALYZE."""
        t = self.table
        for mode in ("hnsw", "ivfflat"):
            self.conn.execute(f"DROP INDEX IF EXISTS {t}_{mode}")
        rows = self.conn.execute(f"SELECT count(*) FROM {t}").fetchone()[0]
        info = {"rows": rows, "pgvector": self.version}
        if self.index == "hnsw":
            self.conn.execute(f"CREATE INDEX {t}_hnsw ON {t} USING hnsw (embedding vector_cosine_ops) "
                              f"WITH (m = {HNSW_M}, ef_construction = {HNSW_EF_CONSTRUCTION})")
        elif self.index == "ivfflat":
            lists = round(math.sqrt(rows))
            self.conn.execute(f"CREATE INDEX {t}_ivfflat ON {t} USING ivfflat (embedding vector_cosine_ops) "
                              f"WITH (lists = {lists})")
            info |= {"lists": lists, "probes": [1, round(math.sqrt(lists))]}
        self.conn.execute(f"ANALYZE {t}")  # fresh row statistics for the planner
        self._index_checked = False
        return info

    def _check_index(self) -> None:
        """Refuse to search a mode whose index is not on the table, so a run never measures the wrong index."""
        if self._index_checked or self.index == "exact":
            return
        row = self.conn.execute("SELECT indexdef FROM pg_indexes WHERE tablename = %s AND indexname = %s",
                                (self.table, f"{self.table}_{self.index}")).fetchone()
        if row is None:
            raise RuntimeError(f"{self.table} has no {self.index} index; run: python -m rvs.stores.build "
                               f"--store pgvector --index {self.index} --strategy {self.strategy}")
        if self.index == "ivfflat" and self.probes is None:
            lists = int(re.search(r"lists='?(\d+)", row[0]).group(1))
            self.probes = round(math.sqrt(lists))
        self._index_checked = True

    def _settings(self) -> None:
        """Per-query settings (SET LOCAL: only for the current transaction), sent as one statement:
        each statement is a round trip (~0.5 ms to the Docker container), Qdrant pays one gRPC call."""
        if self.index == "exact":
            sets = ["enable_indexscan = off"]  # never an ANN index: scan every row
        else:
            # On tables this small the planner prices a full scan + sort below the ANN index (EXPLAIN:
            # 414 vs 645 for chunks_legal_unit) and would silently search exactly. Forbid the full scan.
            sets = ["enable_seqscan = off"]
            sets.append(f"hnsw.ef_search = {HNSW_EF_SEARCH}" if self.index == "hnsw"
                        else f"ivfflat.probes = {int(self.probes)}")
            if self.iterative:  # pgvector >= 0.8: keep scanning when a filter removes candidates, so k rows come back
                sets.append(f"{self.index}.iterative_scan = relaxed_order")
        self.conn.execute("; ".join(f"SET LOCAL {s}" for s in sets))  # no parameters, so one simple query

    def _query(self, regulation: str | None) -> str:
        where = "WHERE regulation = %(reg)s" if regulation else ""
        return (f"SELECT {', '.join(FIELDS)}, embedding <=> %(q)s AS distance FROM {self.table} {where} "
                f"ORDER BY distance LIMIT %(k)s")

    def search(self, vector: np.ndarray, k: int, regulation: str | None = None) -> list[Hit]:
        self._check_index()
        with self.conn.transaction():
            self._settings()
            rows = self.conn.execute(self._query(regulation), {"q": vector, "k": k, "reg": regulation}).fetchall()
        rows.sort(key=lambda r: r[-1])  # relaxed_order may return near-ties slightly out of order
        return [Hit(r[0], 1 - r[-1], dict(zip(FIELDS, r))) for r in rows]

    def explain(self, vector: np.ndarray, k: int, regulation: str | None = None) -> list[str]:
        """The query plan of search(), to check that the ANN index is really used."""
        self._check_index()
        with self.conn.transaction():
            self._settings()
            rows = self.conn.execute("EXPLAIN " + self._query(regulation),
                                     {"q": vector, "k": k, "reg": regulation}).fetchall()
        return [re.sub(r"'\[[^\]]*\]'", "'[...]'", r[0]) for r in rows]  # hide the 384 numbers

    def delete(self, chunk_ids: list[str]) -> None:
        self.conn.execute(f"DELETE FROM {self.table} WHERE chunk_id = ANY(%s)", (list(chunk_ids),))

    def hashes(self) -> dict[str, str]:
        return dict(self.conn.execute(f"SELECT chunk_id, content_hash FROM {self.table}").fetchall())

    def chunks(self) -> list[dict]:
        """Every chunk without its vector, in chunk_id order (for BM25)."""
        rows = self.conn.execute(f"SELECT {', '.join(FIELDS)} FROM {self.table} ORDER BY chunk_id").fetchall()
        return [dict(zip(FIELDS, r)) for r in rows]

    def ann_indexes(self) -> list[str]:
        """The ANN index names on the table (at most one: hnsw or ivfflat)."""
        rows = self.conn.execute("SELECT indexname FROM pg_indexes WHERE tablename = %s AND indexname IN (%s, %s)",
                                 (self.table, f"{self.table}_hnsw", f"{self.table}_ivfflat")).fetchall()
        return [r[0] for r in rows]
