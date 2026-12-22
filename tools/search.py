#!/usr/bin/env python3
"""Local search over the wiki and its raw sources. Pure stdlib, no dependencies.

The wiki pages are the map. The raw sources hold the exact facts that a
summary can drop: numbers, quotes, and parameter names. This tool searches
both, and labels each result so you know which one you are reading.

Usage:
    python3 tools/search.py "your query"              BM25 over wiki/ and raw/
    python3 tools/search.py "q" --scope wiki          only wiki pages
    python3 tools/search.py "q" --scope raw           only raw sources
    python3 tools/search.py "q" -n 20                 up to 20 results (default 10)
    python3 tools/search.py --list [--scope ...]      every document with its title
    python3 tools/search.py --orphans                 wiki pages with no inbound [[wikilinks]]

Each result line starts with [wiki] or [raw] and gives `path:line` for the
line that best matches the query. A wiki source page also names the raw file
it summarizes, and a raw file names the wiki source page(s) that cite it.

Run from anywhere; paths resolve from this file's location.
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from collections import Counter

from wikilib import lines as split_lines, load, load_wiki, require_layout, source_map, tokenize

# BM25 parameters
K1 = 1.5
B = 0.75
TITLE_BOOST = 0.5  # added per query term found in the slug or title


def bm25_search(query: str, docs: list[dict], limit: int) -> list[tuple[float, dict]]:
    q_terms = tokenize(query)
    if not q_terms or not docs:
        return []

    n = len(docs)
    avgdl = sum(len(d["tokens"]) for d in docs) / n
    df: Counter = Counter()
    tfs = []
    for d in docs:
        counts = Counter(d["tokens"])
        tfs.append(counts)
        for term in set(q_terms):
            if term in counts:
                df[term] += 1

    scored = []
    for d, counts in zip(docs, tfs):
        dl = len(d["tokens"]) or 1
        score = 0.0
        for term in q_terms:
            if term not in counts:
                continue
            idf = math.log(1 + (n - df[term] + 0.5) / (df[term] + 0.5))
            tf = counts[term]
            score += idf * (tf * (K1 + 1)) / (tf + K1 * (1 - B + B * dl / avgdl))
        slug_title = set(tokenize(d["slug"] + " " + d["title"]))
        score += TITLE_BOOST * sum(1 for t in q_terms if t in slug_title)
        if score > 0:
            scored.append((score, d))

    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:limit]


def best_line(doc: dict, query: str, width: int = 160) -> tuple[int, str]:
    """Return (1-based line number, excerpt) of the line that best matches.

    When no body line holds a query term, the excerpt says so, because the
    match came from the slug or title.

    The best line holds the most distinct query terms; ties go to the earlier
    line. Frontmatter lines are skipped, but numbering counts them, so the
    number matches the file on disk.
    """
    q_terms = set(tokenize(query))
    lines = split_lines(doc["text"])
    skip = len(doc["text"]) - len(doc["body"])  # characters of frontmatter
    start_line = doc["text"][:skip].count("\n")
    best_no, best_hits = start_line + 1, 0
    for i in range(start_line, len(lines)):
        hits = len(q_terms & set(tokenize(lines[i])))
        if hits > best_hits:
            best_no, best_hits = i + 1, hits
    text = re.sub(r"\s+", " ", lines[best_no - 1] if lines else "").strip()
    if not best_hits:
        return best_no, "(title or file name match only; no body line matches)"
    if len(text) > width:
        low = text.lower()
        pos = min((low.find(t) for t in q_terms if t in low), default=0)
        cut = max(0, pos - width // 3)
        text = ("…" if cut else "") + text[cut : cut + width] + "…"
    return best_no, text


def cmd_search(query: str, scope: str, limit: int) -> int:
    docs = load(scope)
    results = bm25_search(query, docs, limit)
    if not results:
        print(f"No matches for {query!r} in scope {scope}.")
        return 0
    cited_by = source_map([d for d in docs if d["scope"] == "wiki"] or load_wiki())
    for score, d in results:
        line_no, text = best_line(d, query)
        print(f"\n[{d['scope']}] [{score:5.2f}] {d['title']}")
        print(f"        {d['rel']}:{line_no}  {text}")
        if d["scope"] == "wiki" and d["fm"].get("source_path"):
            print(f"        summarizes: {d['fm']['source_path']}")
        if d["scope"] == "raw":
            slugs = cited_by.get(d["rel"], [])
            if slugs:
                print("        summarized in: " + ", ".join(f"[[{s}]]" for s in slugs))
            else:
                print("        summarized in: (no wiki source page cites this file)")
    print()
    counts = Counter(d["scope"] for _, d in results)
    print(f"{len(results)} result(s): {counts['wiki']} wiki, {counts['raw']} raw.")
    return 0


def cmd_list(scope: str) -> int:
    docs = load(scope)
    if not docs:
        print(f"No documents in scope {scope}.")
        return 0
    for d in docs:
        print(f"[{d['scope']}] {d['rel']}  —  {d['title']}")
    counts = Counter(d["scope"] for d in docs)
    print(f"\n{len(docs)} document(s): {counts['wiki']} wiki, {counts['raw']} raw.")
    return 0


def find_orphans(pages: list[dict]) -> list[dict]:
    """Wiki pages that no other wiki page links to (self-links do not count)."""
    inbound: set[str] = set()
    for p in pages:
        inbound |= {link for link in p["links"] if link != p["slug"].lower()}
    return [p for p in pages if p["slug"].lower() not in inbound]


def cmd_orphans() -> int:
    pages = load_wiki()
    if not pages:
        print("No pages in wiki/ yet.")
        return 0
    orphans = find_orphans(pages)
    print(f"Checked {len(pages)} wiki page(s) for inbound [[wikilinks]].")
    for p in orphans:
        print(f"  {p['rel']}  —  {p['title']}")
    print(f"{len(orphans)} orphan(s).")
    return 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(
        description="BM25 search over wiki/ and raw/.",
        epilog="Run python3 tools/search.py with no arguments for examples.",
    )
    ap.add_argument("query", nargs="*", help="search terms")
    ap.add_argument("--scope", choices=("all", "wiki", "raw"), default="all",
                    help="where to search (default: all)")
    ap.add_argument("-n", type=int, default=10, metavar="N",
                    help="maximum results (default: 10)")
    ap.add_argument("--list", action="store_true", help="list documents in scope")
    ap.add_argument("--orphans", action="store_true",
                    help="wiki pages with no inbound wikilinks")
    if len(argv) <= 1:
        print(__doc__)
        return 0
    args = ap.parse_args(argv[1:])
    require_layout()
    if args.list and args.orphans:
        ap.error("--list and --orphans cannot be used together")
    if (args.list or args.orphans) and args.query:
        ap.error("--list and --orphans take no query")
    if args.orphans and args.scope != "all":
        ap.error("--orphans checks wiki pages only; it takes no --scope")
    if args.list:
        return cmd_list(args.scope)
    if args.orphans:
        return cmd_orphans()
    query = " ".join(args.query).strip()
    if not query:
        ap.error("empty query")
    if not tokenize(query):
        ap.error("query has no searchable terms (the tokenizer keeps a-z and 0-9)")
    if args.n < 1:
        ap.error("-n must be at least 1")
    return cmd_search(query, args.scope, args.n)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
