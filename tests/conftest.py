"""Registers the `services` marker and skips those tests when Postgres or Qdrant is not reachable."""
import pytest


def pytest_configure(config):
    config.addinivalue_line("markers", "services: needs Postgres and Qdrant from `make up`")


def services_up() -> bool:
    try:
        import psycopg
        from qdrant_client import QdrantClient

        from rvs.stores.pgvector_store import PG_DSN
        from rvs.stores.qdrant_store import QDRANT_URL
        psycopg.connect(PG_DSN, connect_timeout=2).close()
        QdrantClient(url=QDRANT_URL, prefer_grpc=True, timeout=2).get_collections()  # the port the stores use
        return True
    except Exception:
        return False


def pytest_collection_modifyitems(config, items):
    marked = [item for item in items if "services" in item.keywords]
    if marked and not services_up():
        for item in marked:
            item.add_marker(pytest.mark.skip(reason="Postgres or Qdrant is down (run make up)"))
