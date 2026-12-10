"""Article mode: BM25 tokenizer and ranking, weighted fusion, one result per article, recital rules."""
import pytest

from rvs.generate.answer import top_score
from rvs.retrieve import article, hybrid
from rvs.retrieve.bm25 import Bm25Index, tokenize
from rvs.stores.base import Hit


def chunk(cid, text="text", regulation="AIA"):
    kind = cid.split(":")[1]
    return {"chunk_id": cid, "article_key": ":".join(cid.split(":")[:3]), "regulation": regulation, "text": text,
            "unit_type": {"art": "article", "rct": "recital", "anx": "annex"}[kind]}


def hit(cid, score=1.0):
    return Hit(cid, score, chunk(cid))


def ids(hits):
    return [h.chunk_id for h in hits]


def test_tokenizer_keeps_act_numbers_and_drops_stopwords():
    assert tokenize("What does the Regulation (EU) 2016/679 say about DPIA?") == ["regulation", "eu", "2016/679", "say",
                                                                               "about", "dpia"]
    assert tokenize("post-market, 10^25 FLOPs. 3 %") == ["post-market", "10^25", "flops", "3"]
    assert tokenize("Is it the?") == []


def test_bm25_ranks_the_matching_chunk_first_and_filters():
    index = Bm25Index([chunk("AIA:art:1:1", "notified body fees"), chunk("AIA:art:2:1", "logs kept six months"),
                       chunk("MDR:art:3:1", "notified body tasks and other duties", "MDR"),
                       chunk("AIA:art:4:1", "literacy"), chunk("AIA:art:5:1", "banned practices")])
    assert ids(index.search("How long are logs kept?", 5)) == ["AIA:art:2:1"]   # chunks with score 0 are left out
    assert ids(index.search("notified body", 5, "MDR")) == ["MDR:art:3:1"]
    assert index.search("the of", 5) == []


def test_weighted_rrf():
    fused = dict(article.weighted_rrf([(["a", "b"], 1.0), (["b", "c"], 0.25)], k=60))
    assert fused == pytest.approx({"a": 1 / 61, "b": 1 / 62 + 0.25 / 61, "c": 0.25 / 62})
    assert [i for i, _ in article.weighted_rrf([(["a"], 1.0), (["z"], 0)])] == ["a"]   # weight 0 drops the list


def test_collapse_keeps_the_best_chunk_of_each_article():
    hits = [hit("AIA:art:6:2"), hit("AIA:art:6:1"), hit("AIA:rct:53:p1"), hit("AIA:art:9:1"), hit("AIA:rct:53:p2")]
    assert ids(article.collapse(hits)) == ["AIA:art:6:2", "AIA:rct:53:p1", "AIA:art:9:1"]


def test_recital_rules():
    hits = [hit("AIA:rct:1", 1.0), hit("AIA:art:1:1", 0.95), hit("AIA:rct:2", 0.9), hit("AIA:art:2:1", 0.5)]
    assert ids(article.weigh_recitals(hits, 0.9)) == ["AIA:art:1:1", "AIA:rct:1", "AIA:rct:2", "AIA:art:2:1"]
    assert ids(article.cap_recitals(hits, 3, 1)) == ["AIA:rct:1", "AIA:art:1:1", "AIA:art:2:1", "AIA:rct:2"]


def test_select_orders_by_fused_score_but_reports_cosines():
    vec = [hit("AIA:rct:1", 0.80), hit("AIA:art:1:1", 0.75), hit("AIA:art:1:2", 0.70)]
    out = article.select(vec, [hit("AIA:art:1:1", 9.0), hit("AIA:art:7:1", 5.0)])
    assert [(h.chunk_id, h.score) for h in out] == [("AIA:art:1:1", 0.75), ("AIA:rct:1", 0.80), ("AIA:art:7:1", 0.0)]
    assert top_score(out) == 0.80   # refusal uses the best cosine, not the first hit's


def test_article_mode_uses_its_model_list_size_and_filter(monkeypatch):
    class Store:
        def search(self, vector, k, regulation=None):
            self.call = (vector, k, regulation)
            return [hit("AIA:art:1:1", 0.75), hit("AIA:art:1:2", 0.7), hit("AIA:art:2:1", 0.6)]

        def chunks(self):
            return [chunk("AIA:art:1:1", "alpha"), chunk("AIA:art:2:1", "beta"), chunk("AIA:art:3:1", "gamma")]
    monkeypatch.setattr(hybrid, "embed_query", lambda text, name="small": name)
    store = Store()
    hits, ms = hybrid.retrieve("gamma", store, "legal_unit", "article", "AIA", k=3)
    assert store.call == ("BAAI/bge-base-en-v1.5", 50, "AIA")
    assert ids(hits) == ["AIA:art:1:1", "AIA:art:2:1", "AIA:art:3:1"]
    assert {"embed", "search", "keyword", "e2e"} == set(ms)
    assert (hybrid.store_model("article"), hybrid.store_model("vector")) == ("bge_base", "bge_small")


def test_default_mode_is_article(monkeypatch):
    from rvs.generate import answer as A
    monkeypatch.delenv("RETRIEVAL_MODE", raising=False)
    assert A.settings()["mode"] == "article"
