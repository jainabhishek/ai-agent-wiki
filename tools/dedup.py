#!/usr/bin/env python3
"""Find possible duplicate wiki pages. Pure stdlib, no dependencies.

This tool only proposes merges. It never edits, merges, renames, or deletes a
file. The human approves every merge; the agent then does the merge by hand
and sweeps the back-references.

Usage:
    python3 tools/dedup.py check <slug> [--title "Title"] [--url URL] [--path raw/x.md]
        Run before you create a page at ingest. Compares the proposed page
        with every existing wiki page.
    python3 tools/dedup.py --all
        Compares every pair of existing wiki pages. `tools/lint.py` runs this.

What counts as a candidate:
    same-slug     the slug already exists
    same-source   another source page has the same source_url or source_path
    same-title    the normalized titles are equal
    near-slug     slug similarity  >= SLUG_RATIO   (difflib ratio)
    near-title    title similarity >= TITLE_RATIO  (difflib ratio)
    shared-words  word overlap (Jaccard, stopwords removed) >= JACCARD

Pairs whose slugs differ only in numbers (for example a model version or an
identifier such as `x-5` and `x-5-5`) count as distinct versions and are not
near matches. Exact slug, title, and source matches still apply to them.

Pairs a human has already judged "not duplicates" go in `dedup-ignore.txt` at
the repository root, one pair per line: `slug-a slug-b  # reason`.

Exit status: 0 = no candidates, 1 = candidates found (a human must decide),
2 = usage error.
"""
from __future__ import annotations

import argparse
import itertools
import re
import sys
from difflib import SequenceMatcher

from wikilib import ROOT, load_wiki, tokenize

SLUG_RATIO = 0.90
TITLE_RATIO = 0.90
JACCARD = 0.75
IGNORE_FILE = ROOT / "dedup-ignore.txt"

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "how", "in",
    "is", "it", "of", "on", "or", "the", "to", "vs", "what", "when", "why",
    "with", "your", "you", "we", "our",
}


def norm_title(title: str) -> str:
    return " ".join(tokenize(title))


def words(slug: str, title: str) -> set[str]:
    return {w for w in tokenize(slug.replace("-", " ") + " " + title) if w not in STOPWORDS}


def version_siblings(a: str, b: str) -> bool:
    """True if the slugs differ, but only in numeric tokens."""
    ta, tb = a.split("-"), b.split("-")
    if ta == tb:
        return False
    strip = lambda ts: [t for t in ts if not t.isdigit()]
    return strip(ta) == strip(tb)


def load_ignore() -> set[frozenset[str]]:
    pairs: set[frozenset[str]] = set()
    if not IGNORE_FILE.exists():
        return pairs
    for n, line in enumerate(IGNORE_FILE.read_text(encoding="utf-8").splitlines(), 1):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) != 2:
            raise SystemExit(f"{IGNORE_FILE.name}:{n}: expected two slugs, got {line!r}")
        pairs.add(frozenset(parts))
    return pairs


def compare(a: dict, b: dict) -> list[str]:
    """Return the reasons that page `a` and page `b` may be duplicates.

    `a` and `b` are dicts with keys slug, title, url, path.
    """
    reasons = []
    if a["slug"] == b["slug"]:
        reasons.append("same-slug")
    for key in ("url", "path"):
        if a[key] and a[key] == b[key] and a[key] != "external":
            reasons.append(f"same-source ({key}: {a[key]})")
    ta, tb = norm_title(a["title"]), norm_title(b["title"])
    if ta and ta == tb:
        reasons.append("same-title")
    if reasons or version_siblings(a["slug"], b["slug"]):
        return reasons
    r = SequenceMatcher(None, a["slug"], b["slug"]).ratio()
    if r >= SLUG_RATIO:
        reasons.append(f"near-slug ({r:.2f})")
    r = SequenceMatcher(None, ta, tb).ratio()
    if r >= TITLE_RATIO:
        reasons.append(f"near-title ({r:.2f})")
    wa, wb = words(a["slug"], a["title"]), words(b["slug"], b["title"])
    if wa and wb:
        j = len(wa & wb) / len(wa | wb)
        if j >= JACCARD:
            reasons.append(f"shared-words ({j:.2f})")
    return reasons


def as_candidate(page: dict) -> dict:
    return {
        "slug": page["slug"],
        "title": page["title"],
        "url": page["fm"].get("source_url", ""),
        "path": page["fm"].get("source_path", ""),
        "rel": page["rel"],
        "created": page["fm"].get("created", ""),
    }


def cmd_check(slug: str, title: str, url: str, path: str) -> int:
    pages = [as_candidate(p) for p in load_wiki()]
    new = {"slug": slug, "title": title or slug.replace("-", " "), "url": url, "path": path}
    hits = [(p, compare(new, p)) for p in pages]
    hits = [(p, r) for p, r in hits if r]
    print(f"Checked proposed page `{slug}` against {len(pages)} wiki page(s).")
    if not hits:
        print("0 possible duplicates. Safe to create the page.")
        return 0
    print(f"{len(hits)} possible duplicate(s). Do not create the page until the human decides:\n")
    for p, reasons in hits:
        print(f"  {p['rel']}  —  {p['title']}")
        print(f"    reasons: {', '.join(reasons)}")
        print(f"    PROPOSE: update [[{p['slug']}]] instead of creating `{slug}`,")
        print(f"             or, if they are distinct, add `{slug} {p['slug']}` to dedup-ignore.txt.")
    print("\nThis tool changed no files. A human approves every merge.")
    return 1


def all_pairs() -> tuple[int, int, int, list[tuple[dict, dict, list[str]]]]:
    """Return (pages, pairs compared, pairs ignored, candidate pairs)."""
    pages = [as_candidate(p) for p in load_wiki()]
    ignore = load_ignore()
    compared = ignored = 0
    found = []
    for a, b in itertools.combinations(pages, 2):
        if frozenset((a["slug"], b["slug"])) in ignore:
            ignored += 1
            continue
        compared += 1
        reasons = compare(a, b)
        if reasons:
            # Propose keeping the older page; ties keep the first by path.
            keep, fold = (a, b) if (a["created"] or "9") <= (b["created"] or "9") else (b, a)
            found.append((keep, fold, reasons))
    return len(pages), compared, ignored, found


def cmd_all() -> int:
    n_pages, compared, ignored, found = all_pairs()
    print(f"Checked {compared} page pair(s) across {n_pages} wiki page(s); "
          f"{ignored} pair(s) skipped by dedup-ignore.txt.")
    print(f"{len(found)} possible duplicate pair(s).")
    for keep, fold, reasons in found:
        print(f"\n  {fold['rel']}  <->  {keep['rel']}")
        print(f"    reasons: {', '.join(reasons)}")
        print(f"    PROPOSE: merge [[{fold['slug']}]] into [[{keep['slug']}]] (older page),")
        print(f"             or add `{fold['slug']} {keep['slug']}` to dedup-ignore.txt.")
    if found:
        print("\nThis tool changed no files. A human approves every merge.")
    return 1 if found else 0


def main(argv: list[str]) -> int:
    if len(argv) <= 1 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[1] == "--all":
        if len(argv) > 2:
            print("error: --all takes no other arguments", file=sys.stderr)
            return 2
        return cmd_all()
    ap = argparse.ArgumentParser(prog="dedup.py check")
    ap.add_argument("slug", help="proposed page slug (file name without .md)")
    ap.add_argument("--title", default="", help="proposed page title")
    ap.add_argument("--url", default="", help="source_url of a proposed source page")
    ap.add_argument("--path", default="", help="source_path of a proposed source page")
    if argv[1] != "check":
        print(f"error: unknown command {argv[1]!r}; use `check` or `--all`", file=sys.stderr)
        return 2
    args = ap.parse_args(argv[2:])
    slug = args.slug.removesuffix(".md")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        print(f"error: slug {slug!r} is not lowercase kebab-case", file=sys.stderr)
        return 2
    return cmd_check(slug, args.title, args.url, args.path)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
