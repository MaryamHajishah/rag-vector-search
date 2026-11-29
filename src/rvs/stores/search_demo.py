"""Print the top-5 chunk ids and scores for one question.

    python -m rvs.stores.search_demo "What is a high-risk AI system?" --store qdrant --regulation AIA
"""
import argparse

from rvs.ingest.embed import embed_query
from rvs.stores.build import STRATEGIES, open_store


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("question")
    ap.add_argument("--store", choices=("pgvector", "qdrant"), default="pgvector")
    ap.add_argument("--index", choices=("exact", "hnsw", "ivfflat"), default="hnsw")
    ap.add_argument("--strategy", choices=STRATEGIES, default="legal_unit")
    ap.add_argument("--regulation", choices=("AIA", "GDPR", "MDR"))
    ap.add_argument("--probes", type=int, help="IVFFlat only; default round(sqrt(lists))")
    ap.add_argument("-k", type=int, default=5)
    ap.add_argument("--explain", action="store_true", help="pgvector only: print the query plan")
    args = ap.parse_args()

    store = open_store(args.store, args.index, args.strategy, args.probes)
    vector = embed_query(args.question)
    for rank, hit in enumerate(store.search(vector, args.k, args.regulation), 1):
        print(f"{rank}. {hit.chunk_id:<20} {hit.score:.4f}  {hit.payload['title'][:60]}")
    if args.explain:
        print("\n".join(store.explain(vector, args.k, args.regulation)))


if __name__ == "__main__":
    main()
