"""Registers the `services` marker and skips those tests when Postgres or Qdrant is not reachable. Answer settings that
.env may set (python-dotenv loads it when rvs.generate.answer is imported) are cleared for every test, so the tests
see the code defaults and not the chosen setup (for example CONTEXT_EXPAND=unit, which refuses LLM_PROVIDER=ollama).
That module is imported here, before the first test: an import inside a test would load .env after the clearing.
Run records and cached replies of a test go to its temporary folder, never to runs/ or cache/llm/."""
import sys
from pathlib import Path

import pytest

import rvs.generate.answer  # noqa: F401  loads .env

sys.path.insert(0, str(Path(__file__).parents[1] / "eval"))  # the eval scripts import each other by module name

ANSWER_SETTINGS = ("ANSWER_K", "PROMPT_VERSION", "REFUSAL_DESIGN", "CITATION_PASS", "GREY_HIGH", "CASCADE_MODEL",
                   "CONTEXT_EXPAND", "CONTEXT_EXPAND_TOP")


@pytest.fixture(autouse=True)
def default_answer_settings(monkeypatch):
    for name in ANSWER_SETTINGS:
        monkeypatch.delenv(name, raising=False)


@pytest.fixture(autouse=True)
def temporary_runs_and_cache(monkeypatch, tmp_path):
    from rvs.eval import runs
    from rvs.llm import client
    monkeypatch.setattr(runs, "RUNS_DIR", tmp_path / "runs")
    monkeypatch.setattr(client, "CACHE_DIR", tmp_path / "cache")
    monkeypatch.setattr(client, "_cache_on", False)
    monkeypatch.setattr(client, "_last_call", {})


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
