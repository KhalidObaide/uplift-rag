#!/usr/bin/env python3
"""Populate ./data with Paris 2024 article extracts from the Wikipedia API."""
import json
import os
import re
import sys
import urllib.parse
import urllib.request

API = "https://en.wikipedia.org/w/api.php"
USER_AGENT = "uplift-rag/1.0 (portfolio project; https://en.wikipedia.org)"

ARTICLES = [
    "2024 Summer Olympics",
    "2024 Summer Olympics opening ceremony",
    "2024 Summer Olympics medal table",
    "France at the 2024 Summer Olympics",
    "United States at the 2024 Summer Olympics",
    "Athletics at the 2024 Summer Olympics",
    "Swimming at the 2024 Summer Olympics",
    "Tennis at the 2024 Summer Olympics – Men's singles",
    "Léon Marchand",
    "Simone Biles",
    "Novak Djokovic",
    "Noah Lyles",
    "Katie Ledecky",
    "Teddy Riner",
]

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")


def fetch_extract(title: str) -> str:
    params = {
        "action": "query",
        "format": "json",
        "prop": "extracts",
        "explaintext": "1",
        "redirects": "1",
        "titles": title,
    }
    url = f"{API}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)

    pages = data.get("query", {}).get("pages", {})
    page = next(iter(pages.values()), {})
    return page.get("extract", "")


def slugify(title: str) -> str:
    return re.sub(r"[^\w]+", "_", title).strip("_") + ".txt"


def main() -> int:
    os.makedirs(DATA_DIR, exist_ok=True)
    written = 0
    for title in ARTICLES:
        extract = fetch_extract(title)
        if not extract.strip():
            print(f"  ! no extract for {title!r} — skipping", file=sys.stderr)
            continue
        with open(os.path.join(DATA_DIR, slugify(title)), "w", encoding="utf-8") as fh:
            fh.write(extract)
        written += 1
        print(f"  ✓ {title}  ({len(extract):,} chars)")

    print(f"\nWrote {written}/{len(ARTICLES)} articles to {os.path.abspath(DATA_DIR)}")
    return 0 if written else 1


if __name__ == "__main__":
    raise SystemExit(main())
