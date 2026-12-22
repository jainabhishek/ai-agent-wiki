#!/usr/bin/env python3
"""Mechanical health check for the wiki. Pure stdlib, no dependencies.

Every check prints what it examined and how many problems it found, so
"0 found" means "checked and found none", not "did not look". The tool only
reports. It changes no files.

Usage:
    python3 tools/lint.py

Checks:
    frontmatter        wiki pages missing title, type, created, updated, or tags
    page-type          pages whose type does not match their folder (for
                       example a page in wiki/sources/ without type: source)
    broken-links       [[wikilinks]] in wiki/ and index.md with no target page
                       (the #section part is not checked), and code fences that
                       never close, which would hide the links after them
    orphans            wiki pages with no inbound [[wikilink]] from another page
    not-in-index       wiki pages that index.md does not link to
    no-citation        non-source pages that link to no source page
    source-file        source pages with no source_path, or whose source_path
                       is not a file under raw/ (`source_path: external` is
                       allowed and counted). A source page is any page in
                       wiki/sources/ or with type: source.
    uncited-raw        raw files that no source page names in source_path
    unsearchable-raw   raw files that search.py cannot read (not .md or .txt)
    model-scope        pages with `models:` but no `as_of:`, and legacy pages
                       whose `superseded_by:` is empty or names no page
    duplicates         possible duplicate pages (same logic as tools/dedup.py),
                       and dedup-ignore.txt entries that name no page

Not checked here: contradictions, stale claims, missing concept pages, and data
gaps. The agent finds those by reading pages, as CLAUDE.md describes.

Exit status: 0 = every check found 0 problems, 1 = at least one problem,
2 = the raw/, wiki/, or index.md layout is missing.
"""
from __future__ import annotations

import sys

from dedup import all_pairs, load_ignore
from search import find_orphans
from wikilib import (FOLDER_TYPES, INDEX_FILE, ROOT, WIKI_DIR, extract_links,
                     is_empty, load_raw, load_wiki, norm_path, raw_files,
                     require_layout, split_fences, under_raw, unreadable_raw)

REQUIRED_FIELDS = ("title", "type", "created", "updated", "tags")


def check_frontmatter(pages):
    found = []
    for p in pages:
        missing = [f for f in REQUIRED_FIELDS if is_empty(p["fm"].get(f, ""))]
        if missing:
            found.append(f"{p['rel']}: missing {', '.join(missing)}")
    return f"{len(pages)} wiki page(s)", found


def folder_of(page) -> str:
    parts = page["path"].relative_to(WIKI_DIR).parts
    return parts[0] if len(parts) > 1 else ""


def check_page_type(pages):
    found = []
    for p in pages:
        folder, ptype = folder_of(p), p["fm"].get("type", "")
        want = FOLDER_TYPES.get(folder)
        if want is None:
            found.append(f"{p['rel']}: folder wiki/{folder}/ is not in the schema")
        elif ptype != want:
            found.append(f"{p['rel']}: type {ptype!r}, but wiki/{folder or ''} holds type {want!r}")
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
    texts = [(p["rel"], p["text"]) for p in pages]
    texts.append((INDEX_FILE.name, index_text))
    for rel, text in texts:
        line = split_fences(text)[1]
        if line:
            found.append(f"{rel}:{line}: code fence never closes; later links not checked")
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
    found, external = [], 0
    for p in source_pages:
        sp = p["fm"].get("source_path", "")
        if sp == "external":
            external += 1
        elif is_empty(sp):
            found.append(f"{p['rel']}: no source_path")
        elif not under_raw(sp):
            found.append(f"{p['rel']}: source_path {sp} is not a file under raw/")
    return f"{len(source_pages)} source page(s); {external} marked external", found


def check_uncited_raw(raw_paths, source_pages):
    cited = {norm_path(p["fm"].get("source_path", "")) for p in source_pages}
    rels = [r.relative_to(ROOT).as_posix() for r in raw_paths]
    return f"{len(rels)} raw file(s)", [r for r in rels if r not in cited]


def check_unsearchable_raw(raw_paths):
    return f"{len(raw_paths)} raw file(s)", [
        r.relative_to(ROOT).as_posix() for r in unreadable_raw()
    ]


def check_model_scope(pages):
    def has(p, key):
        return not is_empty(p["fm"].get(key, ""))

    def legacy(p):
        return p["fm"].get("status", "").lower() == "legacy"

    slugs = {p["slug"].lower() for p in pages}
    scoped = [p for p in pages if has(p, "models") or legacy(p)]
    found = []
    for p in scoped:
        if has(p, "models") and not has(p, "as_of"):
            found.append(f"{p['rel']}: has models: but no as_of:")
        if legacy(p) and not has(p, "superseded_by"):
            found.append(f"{p['rel']}: status legacy but no superseded_by:")
        elif legacy(p):
            for slug in p["fm"]["superseded_by"].strip("[]").split(","):
                slug = slug.strip().strip("\"'").lower()
                if slug and slug not in slugs:
                    found.append(f"{p['rel']}: superseded_by names no page: {slug}")
    return f"{len(scoped)} model-scoped or legacy page(s)", found


def check_duplicates():
    r = all_pairs()
    found = [
        f"{fold['rel']} <-> {keep['rel']}: {', '.join(reasons)}"
        for keep, fold, reasons in r["found"]
    ]
    slugs = {p["slug"] for p in load_wiki()}
    found += [
        f"dedup-ignore.txt names no page: {slug}"
        for slug in sorted(set().union(*load_ignore()) - slugs)
    ]
    what = (f"{r['compared']} page pair(s); {r['siblings']} version siblings, "
            f"{r['ignored']} in dedup-ignore.txt")
    return what, found


def main() -> int:
    require_layout()
    pages = load_wiki()
    raw = load_raw()
    raw_paths = raw_files()
    index_text = INDEX_FILE.read_text(encoding="utf-8")
    slugs = {p["slug"].lower() for p in pages}
    source_pages = [p for p in pages
                    if p["fm"].get("type") == "source" or folder_of(p) == "sources"]
    source_slugs = {p["slug"].lower() for p in source_pages}

    checks = [
        ("frontmatter", check_frontmatter(pages)),
        ("page-type", check_page_type(pages)),
        ("broken-links", check_broken_links(pages, slugs, index_text)),
        ("orphans", check_orphans(pages)),
        ("not-in-index", check_not_in_index(pages, index_text)),
        ("no-citation", check_no_citation(pages, source_slugs)),
        ("source-file", check_source_file(source_pages)),
        ("uncited-raw", check_uncited_raw(raw_paths, source_pages)),
        ("unsearchable-raw", check_unsearchable_raw(raw_paths)),
        ("model-scope", check_model_scope(pages)),
        ("duplicates", check_duplicates()),
    ]

    print(f"Lint: {len(pages)} wiki page(s), {len(raw_paths)} raw file(s) "
          f"({len(raw)} searchable).\n")
    if not pages and not raw_paths:
        print("The wiki is empty: nothing to check.")
        return 0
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
