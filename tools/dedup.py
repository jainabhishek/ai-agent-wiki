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

Source URLs are compared after normalization: scheme, `www.`, letter case of
the host, trailing `/`, `#fragment`, `utm_*` query parameters, and the order
of the other parameters are ignored. Different URLs for one document, such as
an arXiv `/abs/` and `/pdf/` link, do not match.
Source paths are compared relative to the repository root.

Pairs whose slugs both contain numbers and differ only in those numbers (for
example the model versions `x-5` and `x-5-5`, or two identifiers) count as
distinct versions, and the near-match tests skip them. Exact slug, title, and
source matches still apply. The output counts the pairs that were skipped.
A pair such as `x` and `x-2` is still compared, because only one slug has a
number.

Pairs a human has already judged "not duplicates" go in `dedup-ignore.txt` at
the repository root, one pair per line: `slug-a slug-b  # reason`.

Matching is a heuristic. "No candidates" does not prove that no duplicate
exists, so `check` then lists the 3 nearest pages by shared words. Read
them and index.md before you create the page.

Exit status: 0 = no candidates, 1 = candidates found (a human must decide),
2 = usage error or missing layout.
"""
from __future__ import annotations

import argparse
import itertools
import re
import sys
from difflib import SequenceMatcher
from urllib.parse import parse_qsl, urlencode, urlsplit

from wikilib import ROOT, load_wiki, norm_path, require_layout, tokenize, under_raw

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


def fold(word: str) -> str:
    """Fold a simple English plural, so "agents" matches "agent"."""
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def words(slug: str, title: str) -> set[str]:
    return {fold(w) for w in tokenize(slug.replace("-", " ") + " " + title)
            if w not in STOPWORDS}


def norm_url(url: str) -> str:
    if not url or url == "external":
        return url
    url = url.strip()
    s = urlsplit(url if "://" in url else f"https://{url}")
    host = s.netloc.lower().removeprefix("www.")
    query = urlencode(sorted((k, v) for k, v in parse_qsl(s.query)
                             if not k.startswith("utm_")))
    return f"{host}{s.path.rstrip('/')}" + (f"?{query}" if query else "")


def version_siblings(a: str, b: str) -> bool:
    """True if both slugs have numeric tokens and differ only in those."""
    ta, tb = a.split("-"), b.split("-")
    if ta == tb:
        return False
    if not any(t.isdigit() for t in ta) or not any(t.isdigit() for t in tb):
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
            print(f"error: {IGNORE_FILE.name}:{n}: expected two slugs, got {line!r}",
                  file=sys.stderr)
            raise SystemExit(2)
        pairs.add(frozenset(parts))
    return pairs


def overlap(a: dict, b: dict) -> float:
    """Word overlap (Jaccard) of two pages' slugs and titles."""
    wa, wb = words(a["slug"], a["title"]), words(b["slug"], b["title"])
    return len(wa & wb) / len(wa | wb) if wa and wb else 0.0


def containment(a: dict, b: dict) -> float:
    """Share of the shorter slug's words that the other slug also holds."""
    sa, sb = words(a["slug"], ""), words(b["slug"], "")
    return len(sa & sb) / min(len(sa), len(sb)) if sa and sb else 0.0


def nearest_pages(new: dict, pages: list[dict], limit: int = 3) -> list[tuple[float, dict]]:
    """Return up to `limit` pages to read: slug containment first, then overlap."""
    ranked = sorted(pages, key=lambda p: (-containment(new, p), -overlap(new, p), p["slug"]))
    return [(overlap(new, p), p) for p in ranked[:limit]
            if containment(new, p) or overlap(new, p)]


def compare(a: dict, b: dict) -> list[str] | None:
    """Return the reasons that page `a` and page `b` may be duplicates.

    `a` and `b` are dicts with keys slug, title, url, path; url and path are
    already normalized. Returns None when the pair is version siblings with
    no exact match, so callers can count the skipped near-match tests.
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
    if reasons:
        return reasons
    if version_siblings(a["slug"], b["slug"]):
        return None
    r = SequenceMatcher(None, a["slug"], b["slug"]).ratio()
    if r >= SLUG_RATIO:
        reasons.append(f"near-slug ({r:.2f})")
    r = SequenceMatcher(None, ta, tb).ratio()
    if r >= TITLE_RATIO:
        reasons.append(f"near-title ({r:.2f})")
    j = overlap(a, b)
    if j >= JACCARD:
        reasons.append(f"shared-words ({j:.2f})")
    return reasons


def as_candidate(page: dict) -> dict:
    try:
        url = norm_url(page["fm"].get("source_url", ""))
    except ValueError as e:
        print(f"error: {page['rel']}: source_url is not a valid URL: {e}", file=sys.stderr)
        raise SystemExit(2)
    return {
        "slug": page["slug"],
        "title": page["title"],
        "url": url,
        "path": norm_path(page["fm"].get("source_path", "")),
        "rel": page["rel"],
        "created": page["fm"].get("created", ""),
    }


def cmd_check(slug: str, title: str, url: str, path: str) -> int:
    pages = [as_candidate(p) for p in load_wiki()]
    ignore = load_ignore()
    new = {"slug": slug, "title": title or slug.replace("-", " "),
           "url": norm_url(url), "path": norm_path(path)}
    hits, judged, siblings = [], [], []
    for p in pages:
        reasons = compare(new, p)
        if reasons is None:
            siblings.append(p["slug"])
        elif reasons and frozenset((slug, p["slug"])) in ignore:
            judged.append(p)
        elif reasons:
            hits.append((p, reasons))
    print(f"Checked proposed page `{slug}` against {len(pages)} wiki page(s); "
          f"{len(siblings)} version sibling(s) skipped the near-match tests.")
    for s in siblings:
        print(f"  version sibling (look at it): [[{s}]]")
    for p in judged:
        print(f"  already judged distinct in dedup-ignore.txt: [[{p['slug']}]]")
    if not hits:
        for score, p in nearest_pages(new, pages):
            print(f"  nearest page (read it): [[{p['slug']}]]  overlap {score:.2f}")
        print("No candidates found. Check the nearest pages and index.md, then create the page.")
        return 0
    print(f"{len(hits)} possible duplicate(s). Do not create the page until the human decides:\n")
    for p, reasons in hits:
        print(f"  {p['rel']}  —  {p['title']}")
        print(f"    reasons: {', '.join(reasons)}")
        print(f"    PROPOSE: update [[{p['slug']}]] instead of creating `{slug}`,")
        print(f"             or, if they are distinct, add `{slug} {p['slug']}` to dedup-ignore.txt.")
    print("\nThis tool changed no files. A human approves every merge.")
    return 1


def all_pairs() -> dict:
    """Compare every pair of wiki pages.

    Returns a dict with keys pages, compared, ignored, siblings, and found.
    `found` is a list of (keep, fold, reasons) tuples.
    """
    pages = [as_candidate(p) for p in load_wiki()]
    ignore = load_ignore()
    out = {"pages": len(pages), "compared": 0, "ignored": 0, "siblings": 0, "found": []}
    for a, b in itertools.combinations(pages, 2):
        if frozenset((a["slug"], b["slug"])) in ignore:
            out["ignored"] += 1
            continue
        out["compared"] += 1
        reasons = compare(a, b)
        if reasons is None:
            out["siblings"] += 1
        elif reasons:
            # Propose keeping the older page; ties keep the first by path.
            keep, fold = (a, b) if (a["created"] or "9") <= (b["created"] or "9") else (b, a)
            out["found"].append((keep, fold, reasons))
    return out


def describe(r: dict) -> str:
    return (f"{r['compared']} page pair(s) across {r['pages']} wiki page(s); "
            f"{r['siblings']} version sibling pair(s) skipped the near-match tests; "
            f"{r['ignored']} pair(s) skipped by dedup-ignore.txt")


def cmd_all() -> int:
    r = all_pairs()
    found = r["found"]
    print(f"Checked {describe(r)}.")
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
    require_layout()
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
    try:
        norm_url(args.url)
    except ValueError as e:
        print(f"error: --url {args.url!r} is not a valid URL: {e}", file=sys.stderr)
        return 2
    if args.path:
        if not under_raw(args.path):
            print(f"error: --path {args.path!r} is not a file under raw/", file=sys.stderr)
            return 2
    return cmd_check(slug, args.title, args.url, args.path)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
