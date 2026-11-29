"""Embedding tests on three tiny texts, with the cache in a temporary folder.

They load the real bge-small model (downloaded once into ~/.cache/huggingface).
"""
import hashlib

import numpy as np

from rvs.ingest import embed as E

TEXTS = ["Processing shall be lawful.", "High-risk AI systems need a risk management system.",
         "Medical devices carry a CE marking."]


def test_vectors_have_384_dims_and_unit_norm():
    vectors = E.embed_passages(TEXTS)
    assert vectors.shape == (3, 384) and vectors.dtype == np.float32
    assert np.allclose(np.linalg.norm(vectors, axis=1), 1, atol=1e-4)
    query = E.embed_query("When is processing lawful?")
    assert query.shape == (384,) and abs(np.linalg.norm(query) - 1) < 1e-4


def test_query_prefix_changes_the_vector():
    # same words, with and without the query prefix: different vectors
    assert not np.allclose(E.embed_query(TEXTS[0]), E.embed_passages(TEXTS[:1])[0])


def test_second_run_embeds_nothing(tmp_path):
    chunks = [{"text": t, "content_hash": hashlib.sha256(t.encode()).hexdigest()} for t in TEXTS]
    first = E.embed_cached(chunks, tmp_path)
    assert (first["embedded"], first["cache_hits"]) == (3, 0)
    second = E.embed_cached(chunks, tmp_path)
    assert (second["embedded"], second["cache_hits"]) == (0, 3)
    vectors, hashes = E.load_cache(tmp_path)
    assert vectors.shape == (3, 384) and hashes == [c["content_hash"] for c in chunks]
    assert np.allclose(vectors, E.embed_passages(TEXTS), atol=1e-5)  # row i belongs to hash i
