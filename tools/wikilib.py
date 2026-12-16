"""Shared loaders for the wiki tools. Pure stdlib, no dependencies.

`search.py`, `dedup.py`, and `lint.py` import this module. It knows the
repository layout from `CLAUDE.md` and nothing about the wiki's subject:

    raw/     immutable source documents (.md, .txt); raw/assets/ is skipped
    wiki/    LLM-written pages with YAML frontmatter and [[wikilinks]]
    index.md the catalog

Every path is resolved from this file's location, so a copy of `tools/` works
in any wiki that uses the same layout.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI_DIR = ROOT / "wiki"
RAW_DIR = ROOT / "raw"
INDEX_FILE = ROOT / "index.md"

# Raw files with these suffixes are text the tools can read and search.
RAW_TEXT_SUFFIXES = {".md", ".txt"}
# Raw subfolders that hold binary attachments, not sources.
RAW_SKIP_DIRS = {"assets"}

WORD_RE = re.compile(r"[a-z0-9]+")
# [[slug]], [[slug|alias]], [[slug#section]] -> slug
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
FENCED_CODE_RE = re.compile(r"^(```|~~~).*?^\1", re.DOTALL | re.MULTILINE)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


def tokenize(text: str) -> list[str]:
    return WORD_RE.findall(text.lower())


def parse_frontmatter(text: str) -> dict[str, str]:
    """Return top-level `key: value` pairs as raw strings.

    This is not a YAML parser. It reads the flat keys that the templates use
    (title, type, source_path, ...) and keeps list values as their literal
    text, for example "[a, b]".
    """
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}
    fields: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if not line or line[0] in " \t#-":
            continue
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip("\"'")
    return fields


def strip_code(text: str) -> str:
    """Remove fenced and inline code so `[[example]]` in code is not a link."""
    return INLINE_CODE_RE.sub("", FENCED_CODE_RE.sub("", text))


def extract_links(text: str) -> list[str]:
    """Return wikilink targets in order, lowercased, code excluded."""
    return [m.strip().lower() for m in WIKILINK_RE.findall(strip_code(text))]


def first_heading(text: str) -> str | None:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return None


def _doc(path: Path, scope: str, text: str) -> dict:
    fm = parse_frontmatter(text) if scope == "wiki" else {}
    body = FRONTMATTER_RE.sub("", text)
    title = fm.get("title") or first_heading(body) or path.stem
    return {
        "scope": scope,  # "wiki" or "raw"
        "path": path,
        "rel": path.relative_to(ROOT).as_posix(),
        "slug": path.stem,
        "title": title,
        "fm": fm,
        "text": text,
        "body": body,
        "tokens": tokenize(body + " " + path.stem.replace("-", " ")),
        "links": extract_links(text) if scope == "wiki" else [],
    }


def load_wiki() -> list[dict]:
    if not WIKI_DIR.exists():
        return []
    return [
        _doc(p, "wiki", p.read_text(encoding="utf-8", errors="replace"))
        for p in sorted(WIKI_DIR.rglob("*.md"))
    ]


def load_raw() -> list[dict]:
    if not RAW_DIR.exists():
        return []
    docs = []
    for p in sorted(RAW_DIR.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in RAW_TEXT_SUFFIXES:
            continue
        if RAW_SKIP_DIRS & set(p.relative_to(RAW_DIR).parts[:-1]):
            continue
        docs.append(_doc(p, "raw", p.read_text(encoding="utf-8", errors="replace")))
    return docs


def load(scope: str = "all") -> list[dict]:
    if scope not in ("wiki", "raw", "all"):
        raise ValueError(f"unknown scope {scope!r}; use wiki, raw, or all")
    docs: list[dict] = []
    if scope in ("wiki", "all"):
        docs += load_wiki()
    if scope in ("raw", "all"):
        docs += load_raw()
    return docs


def source_map(wiki: list[dict]) -> dict[str, list[str]]:
    """Map each raw path (e.g. "raw/x.md") to the wiki source slugs citing it."""
    cited: dict[str, list[str]] = {}
    for d in wiki:
        sp = d["fm"].get("source_path", "")
        if sp:
            cited.setdefault(sp, []).append(d["slug"])
    return cited
