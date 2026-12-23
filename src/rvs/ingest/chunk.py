"""Chunk the three regulations two ways: data/chunks/legal_unit.jsonl and data/chunks/fixed.jsonl.

legal_unit: one chunk per recital, per numbered article paragraph (an article without
numbered paragraphs is one chunk) and per annex (split at its headings if it is too long);
each text starts with its context. A unit over the limit is cut into parts :p1, :p2, ...
at line boundaries (list points), then sentence boundaries.
fixed: the same text in reading order, cut into overlapping windows of tokens.

Tokens are counted with the BAAI/bge-small-en-v1.5 tokenizer *including* [CLS] and [SEP],
so every chunk fits the embedding model's 512-token input without being truncated.
"""
import argparse
import hashlib
import json
import logging
import re
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString
from bs4.element import PreformattedString

CODES = ("AIA", "GDPR", "MDR")
TOKENIZER = "BAAI/bge-small-en-v1.5"
MAX_TOKENS = 512                # model input limit, counted with [CLS] and [SEP]
SPECIAL = 2                     # [CLS] + [SEP]
WINDOW = MAX_TOKENS - SPECIAL   # 510 text tokens per fixed window
OVERLAP = 64

UNIT_ID = re.compile(r"^(rct_\d+|art_\d+|anx_[IVXLC]+)$")  # skips MDR's "anx_ES" list of annexes
PARA_ID = re.compile(r"^\d{3}\.\d{3}$")                    # e.g. "006.001" = Article 6(1)
HEADINGS = {"oj-doc-ti", "oj-ti-grseq-1"}                  # annex label, title and section headings
BLOCK_TAGS = {"p", "div", "table", "tr", "br", "li", "ul", "ol"}
SENT_END = re.compile(r"(?<=[.;:])\s+")                    # list items end with ";" or ":"

log = logging.getLogger("chunk")
_tok = None


def tokenizer():
    global _tok
    if _tok is None:
        from transformers import AutoTokenizer
        _tok = AutoTokenizer.from_pretrained(TOKENIZER)
    return _tok


def text_tokens(texts: list[str]) -> list[int]:
    """Token counts without [CLS]/[SEP]."""
    return [len(ids) for ids in tokenizer()(texts, add_special_tokens=False, verbose=False)["input_ids"]]


def n_tokens(text: str) -> int:
    """Token count as the model sees it, with [CLS]/[SEP]."""
    return text_tokens([text])[0] + SPECIAL


def load(path: Path) -> BeautifulSoup:
    soup = BeautifulSoup(path.read_bytes(), "lxml")
    for tag in soup.select(".oj-note-tag"):      # footnote markers such as "(3)" inside the text
        (tag.parent if tag.parent.name == "a" else tag).decompose()
    for note in soup.select("p.oj-note"):        # the footnotes themselves
        note.decompose()
    for sup in soup.select("sup, span.oj-super"):  # after the footnotes: only real superscripts are left (10^25)
        if sup.get_text(strip=True):
            sup.insert(0, "^")
    return soup


def text_of(*els) -> str:
    """Visible text, one line per block, whitespace collapsed; a table row stays on one line."""
    out = []
    for el in els:
        out.append("\n")
        cell_start = False  # the first block inside a <td> stays on the cell's line
        for d in el.descendants:
            if isinstance(d, NavigableString):
                if not isinstance(d, PreformattedString):   # skip comments
                    out.append(re.sub(r"\s+", " ", str(d)))  # source newlines are not line breaks
                    cell_start = cell_start and not d.strip()
            elif d.name == "td":
                out.append(" ")
                cell_start = True
            elif d.name in BLOCK_TAGS and not cell_start:
                out.append("\n")
    lines = (re.sub(r"\s+", " ", line).strip() for line in "".join(out).split("\n"))
    return "\n".join(line for line in lines if line)


def make_chunk(chunk_id, code, unit_type, key, paragraph, title, text, strategy="legal_unit", articles=None):
    return {
        "chunk_id": chunk_id, "regulation": code, "unit_type": unit_type, "article_key": key,
        "articles": articles or [key], "paragraph": paragraph, "title": title, "text": text,
        "content_hash": hashlib.sha256(text.encode()).hexdigest(), "strategy": strategy,
    }


def hard_split(text: str, budget: int) -> list[str]:
    """Last resort for a single sentence longer than the budget: cut at token offsets."""
    offs = tokenizer()(text, add_special_tokens=False, return_offsets_mapping=True,
                       verbose=False)["offset_mapping"]
    return [text[offs[i][0]:offs[min(i + budget, len(offs)) - 1][1]] for i in range(0, len(offs), budget)]


def pack(pieces: list[str], budget: int, sep: str, stats: Counter, sentences: bool) -> list[str]:
    """Greedily join pieces into groups of at most `budget` tokens. Whitespace adds no BERT
    token, so a group's count is the sum of its pieces. A piece over the budget is split into
    sentences (first level) or cut at token offsets (second level)."""
    groups, cur, cur_n = [], [], 0
    for piece, n in zip(pieces, text_tokens(pieces)):
        if n > budget:
            if cur:
                groups.append(sep.join(cur))
                cur, cur_n = [], 0
            if sentences:
                groups += pack([s for s in SENT_END.split(piece) if s], budget, " ", stats, False)
            else:
                stats["hard_splits"] += 1
                groups += hard_split(piece, budget)
            continue
        if cur and cur_n + n > budget:
            groups.append(sep.join(cur))
            cur, cur_n = [], 0
        cur.append(piece)
        cur_n += n
    if cur:
        groups.append(sep.join(cur))
    return groups


def emit(out: list, base_id: str, prefix: str, body: str, stats: Counter, **fields) -> None:
    """One chunk if prefix + body fits, else parts base_id:p1, :p2, ... (lines, then sentences)."""
    lines = [line for line in body.split("\n") if line]
    texts = pack(lines, MAX_TOKENS - n_tokens(prefix), "\n", stats, True)
    if len(texts) > 1:
        stats["units_split"] += 1
        stats["parts"] += len(texts)
    for i, text in enumerate(texts, 1):
        cid = base_id if len(texts) == 1 else f"{base_id}:p{i}"
        out.append(make_chunk(cid, text=prefix + text, **fields))


def units(soup: BeautifulSoup):
    """(unit_type, number, element, article key) for every recital, article and annex, in reading order."""
    kinds = {"rct": "recital", "art": "article", "anx": "annex"}
    for el in soup.find_all(id=UNIT_ID):
        kind, number = el["id"].split("_", 1)
        yield kinds[kind], number, el, f"{kind}:{number}"


def legal_unit_chunks(soup: BeautifulSoup, code: str, stats: Counter) -> list[dict]:
    out = []
    for unit_type, num, el, key in units(soup):
        key = f"{code}:{key}"                         # e.g. GDPR:art:6
        common = dict(code=code, unit_type=unit_type, key=key)

        if unit_type == "recital":
            body = re.sub(r"^\(\d+\)\s*", "", text_of(el))
            emit(out, key, f"{code} Recital {num}: ", body, stats, paragraph=None, title="", **common)

        elif unit_type == "article":
            title = text_of(el.find(class_="oj-sti-art"))
            # Direct children only: deeper "001.002" divs are paragraphs of other acts quoted
            # inside amending articles (e.g. AIA Articles 105 to 109).
            paras = el.find_all("div", id=PARA_ID, recursive=False)
            for p in paras:
                n = str(int(p["id"].split(".")[1]))
                body = re.sub(r"^\d+\.\s*", "", text_of(p))
                emit(out, f"{key}:{n}", f"{code} Article {num} {title}, paragraph {n}: ", body, stats,
                     paragraph=n, title=title, **common)
            if not paras:
                rest = [k for k in el.find_all(recursive=False)
                        if not {"oj-ti-art", "eli-title"} & set(k.get("class", []))]
                emit(out, key, f"{code} Article {num} {title}: ", text_of(*rest), stats,
                     paragraph=None, title=title, **common)

        else:  # annex: label ("ANNEX III"), title, then a flat list of headings and blocks
            kids = el.find_all(recursive=False)
            has_title = len(kids) > 1 and bool(HEADINGS & set(kids[1].get("class", [])))
            title = text_of(kids[1]) if has_title else ""
            body_els = kids[2:] if has_title else kids[1:]
            name = f"{code} Annex {num} {title}".strip()
            body = text_of(*body_els)
            if n_tokens(f"{name}: {body}") <= MAX_TOKENS:
                emit(out, key, f"{name}: ", body, stats, paragraph=None, title=title, **common)
                continue
            # Too long: one section per heading (consecutive headings form one), heading in the prefix.
            sections, head, blocks = [], [], []
            for k in body_els:
                if HEADINGS & set(k.get("class", [])):
                    if blocks:
                        sections.append((head, blocks))
                        head, blocks = [], []
                    head.append(text_of(k))
                else:
                    blocks.append(k)
            sections.append((head, blocks))
            sections = [(h, b) for h, b in sections if text_of(*b)]
            for s, (head, blocks) in enumerate(sections, 1):
                prefix = f"{name}, {' '.join(head)}: " if head else f"{name}: "
                base = key if len(sections) == 1 else f"{key}:s{s}"
                emit(out, base, prefix, text_of(*blocks), stats,
                     paragraph=None if len(sections) == 1 else f"s{s}", title=title, **common)
    return out


def token_windows(word_start: list[bool], size: int = WINDOW, overlap: int = OVERLAP) -> list[tuple[int, int]]:
    """[start, end) token ranges of at most `size` tokens. Each window starts `overlap` tokens
    before the previous one ends, moved back to the start of its word: a window never begins
    inside a word, so its text re-tokenizes to the same count, and the overlap is >= `overlap`."""
    n, out, start = len(word_start), [], 0
    while True:
        end = min(start + size, n)
        out.append((start, end))
        if end == n:
            return out
        start = end - overlap
        while start > 0 and not word_start[start]:
            start -= 1


def fixed_chunks(soup: BeautifulSoup, code: str) -> list[dict]:
    """The units' plain text in reading order (no context prefixes), windowed by tokens."""
    texts, spans, pos = [], [], 0
    for _, _, el, key in units(soup):
        text = text_of(el)
        spans.append((pos, pos + len(text), f"{code}:{key}"))
        texts.append(text)
        pos += len(text) + 2
    full = "\n\n".join(texts)
    enc = tokenizer()(full, add_special_tokens=False, return_offsets_mapping=True, verbose=False)
    offs, words = enc["offset_mapping"], enc.word_ids()
    word_start = [i == 0 or words[i] != words[i - 1] for i in range(len(words))]
    out = []
    for i, (s, e) in enumerate(token_windows(word_start)):
        a, b = offs[s][0], offs[e - 1][1]
        keys = [k for x, y, k in spans if x < b and y > a]
        out.append(make_chunk(f"{code}:fx:{i:05d}", code, "window", keys[0], None, "", full[a:b],
                              strategy="fixed", articles=keys))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default="data", type=Path)
    args = ap.parse_args()
    out_dir = args.data / "chunks"
    out_dir.mkdir(parents=True, exist_ok=True)

    legal, fixed = [], []
    for code in CODES:
        soup = load(args.data / "raw" / f"{code}.html")
        stats = Counter()
        lu, fx = legal_unit_chunks(soup, code, stats), fixed_chunks(soup, code)
        kinds = Counter(k.split(":")[1] for k in {c["article_key"] for c in lu})
        log.info("%s: recitals %d, articles %d, annexes %d | legal_unit chunks %d (units over %d "
                 "tokens: %d, split into %d parts; hard splits: %d) | fixed windows %d",
                 code, kinds["rct"], kinds["art"], kinds["anx"], len(lu), MAX_TOKENS,
                 stats["units_split"], stats["parts"], stats["hard_splits"], len(fx))
        legal += lu
        fixed += fx

    for name, rows in (("legal_unit", legal), ("fixed", fixed)):
        path = out_dir / f"{name}.jsonl"
        with path.open("w") as f:
            for row in rows:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
        log.info("wrote %s (%d chunks)", path, len(rows))


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(message)s")  # quiet library INFO lines
    log.setLevel(logging.INFO)
    main()
