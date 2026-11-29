"""What every vector store offers: the same five calls, and search results as Hit."""
from dataclasses import dataclass
from typing import Protocol

import numpy as np


@dataclass
class Hit:
    chunk_id: str
    score: float   # cosine similarity: higher is closer, same scale in both stores
    payload: dict  # the chunk's fields (regulation, articles, title, text, ...)


class VectorStore(Protocol):
    def reset(self, strategy: str) -> None: ...
    def upsert(self, chunks: list[dict], vectors: np.ndarray) -> None: ...
    def search(self, vector: np.ndarray, k: int, regulation: str | None = None) -> list[Hit]: ...
    def delete(self, chunk_ids: list[str]) -> None: ...
    def hashes(self) -> dict[str, str]: ...  # chunk_id -> content_hash of every stored chunk (for rvs.ingest.sync)
