#!/usr/bin/env python3
"""Mechanical health check for the wiki. Pure stdlib, no dependencies.

Every check prints what it examined and how many problems it found, so
"0 found" means "checked and found none", not "did not look". The tool only
reports. It changes no files.

Usage:
    python3 tools/lint.py

Checks:
    frontmatter        wiki pages missing title, type, created, updated, or tags
    broken-links       [[wikilinks]] in wiki/ and index.md with no target page
    orphans            wiki pages with no inbound [[wikilink]] from another page
    not-in-index       wiki pages that index.md does not link to
    no-citation        non-source pages that link to no source page
    source-file        source pages whose source_path is missing from raw/
    uncited-raw        raw files that no source page names in source_path
    model-scope        pages with `models:` but no `as_of:`, and legacy pages
                       with no `superseded_by:`
    duplicates         possible duplicate pages (same logic as tools/dedup.py)

Not checked here: contradictions, stale claims, missing concept pages, and data
gaps. The agent finds those by reading pages, as CLAUDE.md describes.

Exit status: 0 = every check found 0 problems, 1 = at least one problem.
"""
from __future__ import annotations

import sys

from dedup import all_pairs
from search import find_orphans
from wikilib import INDEX_FILE, ROOT, extract_links, load_raw, load_wiki

REQUIRED_FIELDS = ("title", "type", "created", "updated", "tags")


def check_frontmatter(pages):
    found = []
    for p in pages:
        missing = [f for f in REQUIRED_FIELDS if not p["fm"].get(f)]
        if missing:
            found.append(f"{p['rel']}: missing {', '.join(missing)}")
    return f"{len(pages)} wiki page(s)", found


def check_broken_links(pages, slugs, index_text):
    found, n_links = [], 0
    sources = [(p["rel"], p["links"]) for p in pages]
    sources.append((INDEX_FILE.name, extract_links(index_text)))
    for rel, links in sources:
        for target in links:
            n_links += 1
            if target not in slugs:
                found.append(f"{rel}: [[{target}]]")
    return f"{n_links} wikilink(s) in {len(sources)} file(s)", found


def check_orphans(pages):
    return f"{len(pages)} wiki page(s)", [
        f"{p['rel']}  —  {p['title']}" for p in find_orphans(pages)
    ]


def check_not_in_index(pages, index_text):
    linked = set(extract_links(index_text))
    return f"{len(pages)} wiki page(s) against index.md", [
        p["rel"] for p in pages if p["slug"].lower() not in linked
    ]


def check_no_citation(pages, source_slugs):
    others = [p for p in pages if p["fm"].get("type") != "source"]
    found = [
        f"{p['rel']} (type: {p['fm'].get('type', '?')})"
        for p in others
        if not any(link in source_slugs for link in p["links"])
    ]
    return f"{len(others)} non-source page(s)", found


def check_source_file(source_pages):
    found = []
    for p in source_pages:
        sp, url = p["fm"].get("source_path", ""), p["fm"].get("source_url", "")
        if not sp and not url:
            found.append(f"{p['rel']}: no source_path and no source_url")
        elif sp and sp != "external" and not (ROOT / sp).is_file():
            found.append(f"{p['rel']}: source_path {sp} does not exist")
    return f"{len(source_pages)} source page(s)", found


def check_uncited_raw(raw, source_pages):
    cited = {p["fm"].get("source_path", "") for p in source_pages}
    return f"{len(raw)} raw file(s)", [d["rel"] for d in raw if d["rel"] not in cited]


def check_model_scope(pages):
    scoped = [p for p in pages if p["fm"].get("models") or p["fm"].get("status") == "legacy"]
    found = []
    for p in scoped:
        if p["fm"].get("models") and not p["fm"].get("as_of"):
            found.append(f"{p['rel']}: has models: but no as_of:")
        if p["fm"].get("status") == "legacy" and not p["fm"].get("superseded_by"):
            found.append(f"{p['rel']}: status legacy but no superseded_by:")
    return f"{len(scoped)} model-scoped or legacy page(s)", found


def check_duplicates():
    n_pages, compared, ignored, pairs = all_pairs()
    found = [
        f"{fold['rel']} <-> {keep['rel']}: {', '.join(reasons)}"
        for keep, fold, reasons in pairs
    ]
    what = f"{compared} page pair(s) ({ignored} skipped by dedup-ignore.txt)"
    return what, found


def main() -> int:
    pages = load_wiki()
    raw = load_raw()
    index_text = INDEX_FILE.read_text(encoding="utf-8") if INDEX_FILE.exists() else ""
    slugs = {p["slug"].lower() for p in pages}
    source_pages = [p for p in pages if p["fm"].get("type") == "source"]
    source_slugs = {p["slug"].lower() for p in source_pages}

    checks = [
        ("frontmatter", check_frontmatter(pages)),
        ("broken-links", check_broken_links(pages, slugs, index_text)),
        ("orphans", check_orphans(pages)),
        ("not-in-index", check_not_in_index(pages, index_text)),
        ("no-citation", check_no_citation(pages, source_slugs)),
        ("source-file", check_source_file(source_pages)),
        ("uncited-raw", check_uncited_raw(raw, source_pages)),
        ("model-scope", check_model_scope(pages)),
        ("duplicates", check_duplicates()),
    ]

    print(f"Lint: {len(pages)} wiki page(s), {len(raw)} raw file(s).\n")
    width = max(len(name) for name, _ in checks)
    for name, (what, found) in checks:
        print(f"  {name:<{width}}  {len(found):>3} found   (checked {what})")
    for name, (_, found) in checks:
        if found:
            print(f"\n{name} ({len(found)}):")
            for line in found:
                print(f"  {line}")
    failed = sum(1 for _, (_, found) in checks if found)
    print(f"\n{len(checks)} check(s) ran; {failed} found problems. "
          "Not checked: contradictions, stale claims, data gaps (read pages for those).")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
