"""Chunker tests on small fixtures cut from the real EUR-Lex pages (tests/fixtures/).

The fixtures hold GDPR Recitals 1-2 and Articles 4 and 6; AIA Recital 1, Articles 9 and 105
and Annexes III and V; MDR Recital 1 and Annex XII. Long units (GDPR Art. 4, AIA Annex III,
MDR Annex XII) make the part and section splitting run.
"""
from collections import Counter
from pathlib import Path

import pytest

from rvs.ingest import chunk as C

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture(scope="module")
def chunks():
    out = {}
    for code in C.CODES:
        soup = C.load(FIXTURES / f"{code}.html")
        out[code] = (C.legal_unit_chunks(soup, code, Counter()), C.fixed_chunks(soup, code))
    return out


def every_chunk(chunks):
    return [c for lu, fx in chunks.values() for c in lu + fx]


def test_known_paragraphs_get_id_and_title(chunks):
    by_id = {c["chunk_id"]: c for lu, _ in chunks.values() for c in lu}
    gdpr = by_id["GDPR:art:6:1"]
    assert (gdpr["article_key"], gdpr["paragraph"], gdpr["title"]) == ("GDPR:art:6", "1", "Lawfulness of processing")
    assert gdpr["text"].startswith(
        "GDPR Article 6 Lawfulness of processing, paragraph 1: Processing shall be lawful only if")
    aia = by_id["AIA:art:9:2"]
    assert (aia["article_key"], aia["paragraph"], aia["title"]) == ("AIA:art:9", "2", "Risk management system")
    assert aia["text"].startswith(
        "AIA Article 9 Risk management system, paragraph 2: The risk management system shall be")


def test_no_empty_chunks(chunks):
    for c in every_chunk(chunks):
        # legal-unit text is "<context>: <body>"; the body must not be empty
        body = c["text"].split(": ", 1)[1] if c["strategy"] == "legal_unit" else c["text"]
        assert body.strip(), c["chunk_id"]


def test_no_chunk_over_512_tokens(chunks):
    texts = [c["text"] for c in every_chunk(chunks)]
    lengths = [len(ids) for ids in C.tokenizer()(texts, verbose=False)["input_ids"]]  # with [CLS]/[SEP]
    assert max(lengths) <= 512
    ids = {c["chunk_id"] for lu, _ in chunks.values() for c in lu}
    assert {"GDPR:art:4:p1", "AIA:anx:III:p1", "MDR:anx:XII:s1"} <= ids  # splitting really ran


def test_token_windows_overlap_by_64():
    windows = C.token_windows([True] * 2000)  # every token starts a word
    assert windows[0][0] == 0 and windows[-1][1] == 2000
    assert all(end - start <= 510 for start, end in windows)
    assert all(a[1] - b[0] == 64 for a, b in zip(windows, windows[1:]))


def test_fixed_windows_overlap_on_real_text(chunks):
    _, fixed = chunks["GDPR"]
    assert len(fixed) >= 3
    for a, b in zip(fixed, fixed[1:]):
        # longest end of window a that is also the start of window b
        shared = next((a["text"][i:] for i in range(len(a["text"])) if b["text"].startswith(a["text"][i:])), "")
        # 64 tokens, or a few more when the start moved back to the beginning of a word
        assert 64 <= C.text_tokens([shared])[0] <= 72, (a["chunk_id"], b["chunk_id"])


def test_superscripts_become_carets_and_footnote_markers_are_dropped(tmp_path):
    from rvs.ingest.chunk import load, text_of
    html = tmp_path / "x.html"
    html.write_text('<p id="t">greater than 10<span class="oj-super">25</span>, 2<sup>3</sup> and Directive'
                    '<a href="#n"> (<span class="oj-super oj-note-tag">3</span>)</a> applies</p>')
    text = text_of(load(html).find(id="t"))
    assert "10^25" in text and "2^3" in text
    assert "Directive" in text and "^3)" not in text and "(3" not in text
