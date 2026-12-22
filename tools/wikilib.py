"""Shared loaders for the wiki tools. Pure stdlib, no dependencies.

`search.py`, `dedup.py`, and `lint.py` import this module. It knows the
repository layout from `CLAUDE.md` and nothing about the wiki's subject:

    raw/              immutable source documents; raw/assets/ is skipped
    wiki/             LLM-written pages with YAML frontmatter and [[wikilinks]]
    index.md          the catalog
    dedup-ignore.txt  optional; page pairs a human judged "not duplicates"

Every path is resolved from this file's location, so a copy of `tools/` works
in any wiki that uses the same layout. `search.py`, `dedup.py`, and `lint.py`
call `require_layout()` first: a missing `raw/`, `wiki/`, or `index.md` is an
error (exit 2), never an empty result.

Line numbers: the tools split text on "\\n" only. Python's `splitlines()` also
splits on characters such as U+2028, which would make a `path:line` citation
disagree with the file on disk.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI_DIR = ROOT / "wiki"
RAW_DIR = ROOT / "raw"
INDEX_FILE = ROOT / "index.md"

# Raw files with these suffixes are text the tools can read and search.
RAW_TEXT_SUFFIXES = {".md", ".txt"}
# Raw subfolders that hold attachments for other sources, not sources.
RAW_SKIP_DIRS = {"assets"}

WORD_RE = re.compile(r"[a-z0-9]+")
# [[slug]], [[slug|alias]], [[slug\|alias]] (in tables), [[slug#section]] -> slug
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
# An opening fence may follow list markers or `>`. A closing fence is alone.
FENCE_OPEN_RE = re.compile(r"^\s*(?:(?:[-*+]|\d+[.)])\s+|>\s*)*(`{3,}|~{3,})(.*)$")
FENCE_CLOSE_RE = re.compile(r"^\s*(?:>\s*)*(`{3,}|~{3,})\s*$")
# A code span opens and closes with backtick runs of the same length, and it
# may wrap across lines inside one block.
INLINE_CODE_RE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.DOTALL)
# A new block starts after a blank line, or at a list item, heading, table
# row, or quote. A code span cannot cross that boundary.
BLOCK_BREAK_RE = re.compile(r"\n(?=[ \t]*(?:\n|[-*+] |\d+[.)] |#{1,6} |\||>))")
DOUBLE_QUOTED_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')
SINGLE_QUOTED_RE = re.compile(r"'((?:[^']|'')*)'")
KEY_RE = re.compile(r"^([A-Za-z_][\w-]*):(.*)$")
LIST_ITEM_RE = re.compile(r"^\s*-\s+(.*)$")

# The page type that each wiki/ folder holds; "" is wiki/ itself.
FOLDER_TYPES = {"sources": "source", "entities": "entity", "concepts": "concept",
                "synthesis": "synthesis", "": "overview"}


def require(*paths: Path) -> None:
    """Exit 2 with a message if a path the layout needs does not exist."""
    missing = [p for p in paths if not p.exists()]
    if missing:
        names = ", ".join(p.relative_to(ROOT).as_posix() for p in missing)
        print(f"error: {names} not found under {ROOT}. "
              "These tools expect the raw/, wiki/, index.md layout.", file=sys.stderr)
        raise SystemExit(2)


def require_layout() -> None:
    require(WIKI_DIR, RAW_DIR, INDEX_FILE)


def under_raw(path: str) -> bool:
    """True if `path` (relative to the root, or absolute) is a file in raw/."""
    p = Path(path)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    return p.is_file() and p.is_relative_to(RAW_DIR.resolve())


def tokenize(text: str) -> list[str]:
    return WORD_RE.findall(text.lower())


def lines(text: str) -> list[str]:
    """Split on "\\n" only, so line numbers match `sed -n Np` and editors."""
    return text.split("\n")


def _scalar(value: str) -> str:
    """Return a scalar without its quotes or its ` # comment`.

    A double-quoted value may hold \\" and \\\\ escapes, and a single-quoted
    value may hold '' for one quote. A quoted value that does not close, or
    that has other text after it, returns "", so lint reports the field.
    """
    value = value.strip()
    if value[:1] in ('"', "'"):
        m = (DOUBLE_QUOTED_RE if value[0] == '"' else SINGLE_QUOTED_RE).match(value)
        rest = value[m.end():].strip() if m else ""
        if not m or (rest and not rest.startswith("#")):
            return ""
        if value[0] == '"':
            return re.sub(r'\\(["\\])', r"\1", m.group(1))
        return m.group(1).replace("''", "'")
    return re.split(r"(?:^|\s)#", value, maxsplit=1)[0].strip()


def parse_frontmatter(text: str) -> dict[str, str]:
    """Return top-level frontmatter keys as strings.

    This is not a full YAML parser. It reads flat `key: value` lines, and a
    block list (`key:` then indented `- item` lines) becomes "[item, item]".
    Quotes and ` # comments` are removed, so `as_of:  # required` is empty.
    Blank and comment lines inside a block list are skipped.
    """
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}
    fields: dict[str, str] = {}
    key = None
    items: list[str] = []
    for line in m.group(1).split("\n"):
        if key is not None and (not line.strip() or line.lstrip().startswith("#")):
            continue  # blank or comment lines inside a pending block list
        item = LIST_ITEM_RE.match(line)
        if key is not None and item:
            items.append(_scalar(item.group(1)))
            continue
        if key is not None and items:
            fields[key] = "[" + ", ".join(items) + "]"
        key, items = None, []
        km = KEY_RE.match(line)
        if not km:
            continue
        value = _scalar(km.group(2))
        fields[km.group(1)] = value
        if not value:
            key = km.group(1)  # may be followed by a block list
    if key is not None and items:
        fields[key] = "[" + ", ".join(items) + "]"
    return fields


def is_empty(value: str) -> bool:
    """True for an empty value or list, null, a `<placeholder>`, or a bare
    block marker such as `>-`, whose text this parser does not read."""
    v = value.strip()
    return v in ("", "''", '""', "null", "~") or bool(
        re.fullmatch(r"\[\s*\]|<[^<>]*>|[>|][+-]?", v))


def split_fences(text: str) -> tuple[list[str], int | None]:
    """Return (lines outside fenced code, line number of an unclosed fence).

    A fence may open after a list marker or `>`. A line such as ```x``` is
    inline code, not a fence, because a backtick fence's info string has no
    backtick. A fence closes on a line that holds the same fence character, at
    least as many times, and nothing else. An unclosed fence hides the rest of
    the file, so lint reports its line number.
    """
    kept: list[str] = []
    fence = None  # (char, length, line number) while inside a fenced block
    for number, line in enumerate(lines(text), 1):
        if fence is None:
            m = FENCE_OPEN_RE.match(line)
            if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
                fence = (m.group(1)[0], len(m.group(1)), number)
                continue
            kept.append(line)
        else:
            m = FENCE_CLOSE_RE.match(line)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= fence[1]:
                fence = None
    return kept, fence[2] if fence else None


def strip_code(text: str) -> str:
    """Remove fenced and inline code so `[[example]]` in code is not a link."""
    prose = "\n".join(split_fences(text)[0])
    return "\n".join(INLINE_CODE_RE.sub("", block) for block in BLOCK_BREAK_RE.split(prose))


def norm_path(path: str) -> str:
    """Return a source_path relative to the root, e.g. "raw/x.md"."""
    if not path or path == "external":
        return path
    p = Path(path)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return path


def extract_links(text: str) -> list[str]:
    """Return wikilink targets in order, lowercased, code excluded.

    The `#section` part is dropped, so a link to a missing section of an
    existing page counts as a good link.
    """
    return [m.strip().rstrip("\\").strip().lower()
            for m in WIKILINK_RE.findall(strip_code(text))]


def first_heading(text: str) -> str | None:
    for line in lines(text):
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
    require(WIKI_DIR)
    return [
        _doc(p, "wiki", p.read_text(encoding="utf-8", errors="replace"))
        for p in sorted(WIKI_DIR.rglob("*.md"))
    ]


def raw_files() -> list[Path]:
    """Every source file in raw/: dotfiles and raw/assets/ are skipped."""
    require(RAW_DIR)
    out = []
    for p in sorted(RAW_DIR.rglob("*")):
        parts = p.relative_to(RAW_DIR).parts
        if not p.is_file() or any(x.startswith(".") for x in parts):
            continue
        if RAW_SKIP_DIRS & set(parts[:-1]):
            continue
        out.append(p)
    return out


def unreadable_raw() -> list[Path]:
    """Raw source files that the tools cannot search (not .md or .txt)."""
    return [p for p in raw_files() if p.suffix.lower() not in RAW_TEXT_SUFFIXES]


def load_raw() -> list[dict]:
    return [
        _doc(p, "raw", p.read_text(encoding="utf-8", errors="replace"))
        for p in raw_files()
        if p.suffix.lower() in RAW_TEXT_SUFFIXES
    ]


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
        sp = norm_path(d["fm"].get("source_path", ""))
        if sp:
            cited.setdefault(sp, []).append(d["slug"])
    return cited
