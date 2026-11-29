"""Postgres full-text search on the generated `tsv` column (english config), ranked with ts_rank_cd.

websearch_to_tsquery turns the question into terms joined with AND (stop words dropped, words stemmed),
so a chunk must contain every remaining term to match. Qdrant runs use this same list (rules.md 2).
"""
import psycopg

from rvs.stores.base import Hit
from rvs.stores.pgvector_store import FIELDS, NAME, PG_DSN

TOP_K = 20
_conn = None


def connection() -> psycopg.Connection:
    global _conn
    if _conn is None:
        _conn = psycopg.connect(PG_DSN, autocommit=True)
    return _conn


def keyword_search(query: str, strategy: str, k: int = TOP_K, regulation: str | None = None) -> list[Hit]:
    """Top k chunks of chunks_<strategy> matching the query, best ts_rank_cd first (ties by chunk_id)."""
    if not NAME.match(strategy):
        raise ValueError(f"bad strategy name {strategy!r}")
    where = "AND regulation = %(reg)s" if regulation else ""
    sql = (f"SELECT {', '.join(FIELDS)}, ts_rank_cd(tsv, query) AS rank "
           f"FROM chunks_{strategy}, websearch_to_tsquery('english', %(q)s) query "
           f"WHERE tsv @@ query {where} ORDER BY rank DESC, chunk_id LIMIT %(k)s")
    rows = connection().execute(sql, {"q": query, "reg": regulation, "k": k}).fetchall()
    return [Hit(r[0], float(r[-1]), dict(zip(FIELDS, r))) for r in rows]
