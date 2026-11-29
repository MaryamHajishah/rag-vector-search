"""Fetch the three regulations from EUR-Lex into data/raw/ and write data/manifest.json.

A file that already exists in data/raw/ is kept (e.g. saved from a browser) and only
hashed into the manifest, so re-running never hits EUR-Lex twice.
"""
import argparse
import datetime as dt
import hashlib
import json
import logging
import re
import sys
from pathlib import Path

import requests

ACTS = {"AIA": "32024R1689", "GDPR": "32016R0679", "MDR": "32017R0745"}
URL = "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:{celex}"
# A bot-check page will not contain the act's first article. EUR-Lex often writes
# "Article&nbsp;1", so accept a space, a raw no-break space or the entity.
MARKER = re.compile(rb"Article(?: |\xc2\xa0|&nbsp;)1\b")

log = logging.getLogger("download")


def utc_iso(ts: float) -> str:
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).isoformat(timespec="seconds")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default="data", type=Path)
    args = ap.parse_args()
    raw = args.data / "raw"
    raw.mkdir(parents=True, exist_ok=True)

    manifest = []
    for code, celex in ACTS.items():
        url = URL.format(celex=celex)
        path = raw / f"{code}.html"
        if path.exists():
            body, source = path.read_bytes(), "existing file"
        else:
            log.info("GET %s", url)
            r = requests.get(url, timeout=120, headers={"User-Agent": "rvs-ingest/0.1"})
            r.raise_for_status()
            body, source = r.content, "download.py"
            if not MARKER.search(body):
                log.error("%s: response has no 'Article 1' (bot check?). Save the page from a "
                          "browser as %s and re-run.", code, path)
                sys.exit(1)
            path.write_bytes(body)
        if not MARKER.search(body):
            log.error("%s: %s has no 'Article 1'; replace it with the real page.", code, path)
            sys.exit(1)
        manifest.append({
            "code": code,
            "celex": celex,
            "url": url,
            "file": str(path),
            "downloaded_at_utc": utc_iso(path.stat().st_mtime),
            "source": source,
            "bytes": len(body),
            "sha256": hashlib.sha256(body).hexdigest(),
        })
        log.info("%s: %d bytes, sha256 %s", code, len(body), manifest[-1]["sha256"][:12])

    (args.data / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    log.info("wrote %s", args.data / "manifest.json")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    main()
