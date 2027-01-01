# Wiki Schema

This repository is an **LLM-maintained research wiki**, built on the pattern in
[`README.md`](README.md). You (the LLM agent) are the sole author and maintainer
of everything under `wiki/`. The human curates sources, directs analysis, and
asks questions. You do all the reading, summarizing, cross-referencing, filing,
and bookkeeping.

Read this file at the start of every session. It is the contract.

---

## Layers

1. **`raw/`** — Immutable source documents (articles, papers, reports, notes,
   data). You **read** from here but **never modify or delete** anything in it.
   This is the source of truth. Images go in `raw/assets/`.
2. **`wiki/`** — Everything you generate. You own this layer entirely.
3. **This file (`CLAUDE.md`)** — The schema. Conventions and workflows. You and
   the human co-evolve it as the wiki matures. When you discover a convention
   that works, write it down here.
   <!-- sync-note -->
   `AGENTS.md` is a generated copy of this file for agents that read that file
   name. After any change here, run `python3 tools/sync_agents.py`.
   <!-- /sync-note -->

Navigation files at the repo root:
- **`index.md`** — content catalog (what exists, by category).
- **`log.md`** — append-only chronological record (what happened, when).

---

## Wiki structure

```
wiki/
  overview.md          # Top-level orientation + the current thesis/synthesis
  sources/             # One page per ingested source (the summary)
  entities/            # People, orgs, products, datasets, places — proper nouns
  concepts/            # Ideas, methods, theories, recurring topics
  synthesis/           # Comparisons, analyses, answers worth keeping (from queries)
```

Filenames: lowercase `kebab-case.md` (e.g. `transformer-architecture.md`).
Keep names stable — pages are linked by filename. Rename only with a full
back-reference sweep.

## Page conventions

- Every page starts with **YAML frontmatter** (see `templates/`). At minimum:
  `title`, `type`, `created`, `updated`, `tags`. Source pages also carry
  `source_url`/`source_path` and `author`/`date`.
- **Every source page names its raw file** in `source_path: raw/<file>`. If no
  capture exists in `raw/` (for example, the source could not be fetched), set
  `source_path: external` and keep `source_url`. Claims from an `external` page
  cannot be confirmed in `raw/`: Query step 3 says so in the answer.
- **Wikilinks**: link with Obsidian-style double-bracket links using the target
  page slug, with no `.md` and no path. Cross-reference aggressively — a fact
  about an entity that appears in a source should link both ways.
- **Cite sources inline.** Any non-obvious claim on an entity/concept/synthesis
  page should cite the real source page it came from.
- **Atomic pages.** One entity or one concept per page. If a page is growing two
  distinct topics, split it.
- Prefer **updating** an existing page over creating a near-duplicate. Run
  `tools/dedup.py check <slug>` before you create any page (see Ingest).
- When new data **contradicts** an existing claim, do not silently overwrite.
  Add a `## Contradictions / open questions` note recording both claims, their
  sources, and dates. Flag it to the human.

### Model-scoped pages

Prompting guidance is a **per-model contract**, not shared theory — a prompt is
written against one model's behavior, so cross-vendor or cross-generation
synthesis of prompting advice is not actionable and must not be filed. Compare
labs only for *architecture* claims, where independent convergence is evidence.

Any page carrying claims true only of specific models must declare:

```yaml
models: [claude-opus-5, gpt-5.6-sol]   # exact API model IDs
as_of: YYYY-MM-DD                       # date the claims were verified
```

Rules for these pages:

- **Scope follows the vendor's own current/legacy split.** Ingest guidance only
  for models the vendor lists as current; do not invent a version rule of our own
  (e.g. "5-series only"), which needs hand-editing at every release.
- **Values live in `wiki/sources/`, never in concepts.** Concept pages hold
  durable axes and frameworks; a concept page must not contain effort settings,
  token limits, parameter names, or per-model behaviors.
- **A model leaving its vendor's current list makes every page scoped to it stale
  by construction.** Re-verify, retire, or mark legacy; do not silently carry
  forward.
- **Marking a page legacy.** Keep the page, and add `status: legacy` plus
  `superseded_by: [<slug>, ...]` to its frontmatter. Put a one-line banner at
  the top of the body that names the vendor's legacy listing, the date checked,
  and the replacement pages. Move the page to the "Legacy" subsection of
  `index.md`. Do not edit the page's claims: they stay true of the legacy model.

---

## Operations

### Ingest (a new source arrives in `raw/`)

1. Read the source fully. For markdown with inline images, read the text first,
   then view referenced images in `raw/assets/` separately if they add context.
2. Discuss key takeaways with the human (unless told to batch silently).
3. **Check for duplicates before you create any page.** Run
   `python3 tools/dedup.py check <slug> --title "<title>"`, and for a source
   page add `--url <source_url> --path raw/<file>`. Omit `--path` when the
   source page will have `source_path: external`. The tool compares the slug,
   the title, and the source with every existing page, near matches included.
   It normalizes URLs (scheme, `www.`, trailing `/`, `#fragment`, `utm_*`)
   and paths. Exit 2 means a usage error, such as a `--path` outside `raw/`.
   - Exit 0: no candidates. This does not prove that no duplicate exists. Read
     the nearest pages that the tool lists, check `index.md`, and run
     `python3 tools/search.py "<title>" --scope wiki`. If one of those pages
     covers the same subject, treat it as a candidate. Otherwise create the
     page.
   - Exit 1: candidates found. Do not create the page. Show the human each
     proposed merge and wait. The tool never merges, and neither do you
     without the human's approval. If the human approves a merge, update the
     existing page instead. If the human says the pages are distinct, add the
     pair to `dedup-ignore.txt` with the reason, then create the page.
4. Create `wiki/sources/<slug>.md` from `templates/source.md` — a faithful
   summary with citations back to specific sections. Keep the source's exact
   numbers, names, and short quotes on the source page, so a concept page can
   cite them instead of restating them.
5. Update or create affected **entity** and **concept** pages (step 3 applies
   to each new page). A single source typically touches **10–15 pages**. Add
   wikilinks both directions.
6. Update **`wiki/overview.md`** if the source shifts the thesis.
7. Update **`index.md`** (add new pages, refresh one-line summaries).
8. Append an entry to **`log.md`** (see format below).
9. Bump `updated:` frontmatter on every page you touched.
10. Run `python3 tools/lint.py`. Fix any problem that your ingest caused.

**Agent-written captures of web sources.** When the agent fetches a web page
into `raw/`, the capture is a verbatim copy of the page text. Keep every
heading, paragraph, list, table, number, example prompt, and code block, in the
order that the page gives them. Do not summarize, shorten, or reword the text.
Leave out only the parts that are not the document: navigation, cookie banners,
and footers. Where the capture cannot hold a part of the page, such as an image
or a diagram, say so at that place. The header records the URL, publisher,
byline date, capture date, and the fetch method actually used. Captures written
before 2027-01-01 are condensed paraphrases, and their headers say "condensed"
or "paraphrase". They stay as they are, because `raw/` is immutable. A quote
taken from a condensed capture can differ from the words of the page, so say
that next to the quote.

### Query (the human asks a question)

The wiki is the map; `raw/` is the record. A wiki page tells you which sources
matter and how they connect. A summary can drop or round a specific fact, so
exact facts come from the raw source.

1. **Find pages from the map.** Read `index.md` to locate candidate pages. Run
   `python3 tools/search.py "<query>" --scope wiki` for anything not obvious
   from the index.
2. Read the relevant pages and draft the answer from them.
3. **Confirm specific claims in `raw/` before you answer.** For every exact
   number, quote, date, parameter name, or other specific claim in the answer:
   - Follow the wiki page's citation to its source page, then open the file in
     that page's `source_path`.
   - Find the passage, for example with
     `python3 tools/search.py "<terms>" --scope raw`. Each raw result gives a
     `path:line` and the source page that cites it.
   - Cite the raw line next to the source page, for example
     `[[source-slug]] (raw/source-slug.md:42)`.
   - If the raw source disagrees with the wiki page, the raw source wins. Answer
     from the raw source, fix the wiki page, and record the fix in `log.md`.
   - If no raw source supports the claim, or the source page has
     `source_path: external`, say so in the answer. Do not present the claim as
     a fact confirmed in `raw/`.
4. Run `python3 tools/search.py "<query>" --scope raw` once more for detail
   that no wiki page summarizes. A strong raw match with no matching wiki
   page is a gap: mention it, and offer to update the wiki.
5. If the answer is durable and reusable (a comparison, an analysis, a discovered
   connection), **file it** into `wiki/synthesis/` so the exploration compounds.
   Then update `index.md` and `log.md`.
6. Answers may take other forms when asked: comparison table, Marp slides,
   matplotlib chart. Default to a markdown page.

### Lint (health check, run periodically)

Lint has two parts. Report both, and don't auto-fix without confirmation.

**1. Mechanical checks.** Run `python3 tools/lint.py` and paste its summary
table into the report. Every check prints what it examined and how many
problems it found, so "0 found" means "checked and found none". The checks:

| Check | What it finds |
|-------|---------------|
| `frontmatter` | pages missing `title`, `type`, `created`, `updated`, or `tags` |
| `page-type` | pages whose `type` does not match their folder (`wiki/sources/` holds `type: source`) |
| `broken-links` | `[[wikilinks]]` in `wiki/` and `index.md` with no target page; code fences that never close |
| `orphans` | pages with no inbound wikilink from another page |
| `not-in-index` | pages that `index.md` does not link to |
| `no-citation` | non-source pages that link to no source page |
| `source-file` | source pages with no `source_path`, or one that is not a file under `raw/`; counts `external` pages |
| `uncited-raw` | raw files that no source page names in `source_path` |
| `unsearchable-raw` | raw files that `tools/search.py` cannot read (not `.md` or `.txt`); add a text capture |
| `model-scope` | `models:` with no `as_of:`; `status: legacy` whose `superseded_by:` is empty or names no page |
| `duplicates` | possible duplicate pages, from `tools/dedup.py --all`; `dedup-ignore.txt` entries that name no page |

For each duplicate pair, propose a merge and let the human decide, as in
Ingest step 3.

**2. Judgment checks.** The tool cannot do these. Read pages, and for each one
say what you read, so the human knows its coverage:
- **Contradictions** between pages.
- **Stale claims** superseded by newer sources.
- **Missing pages** — concepts/entities referenced but with no page.
- **Missing cross-references** — pages that should link but don't.
- **Data gaps** — open questions a web search or new source could fill.
- Suggest new questions to investigate and sources to seek.

---

## `log.md` entry format

Append-only. Newest at the bottom. One line per event, parseable with
`grep "^## \[" log.md`:

```
## [YYYY-MM-DD] ingest | <Source Title>
- summary: wiki/sources/<slug>.md
- touched: <entity-page>, <concept-page>, overview
```

Use the event types: `ingest`, `query`, `lint`, `schema` (changes to this file).

---

## Tools

All tools are pure stdlib Python with no install step. They resolve paths from
their own location. `search.py`, `dedup.py`, and `lint.py` know only the layout
(`raw/`, `wiki/` with the folders above, `index.md`, and an optional
`dedup-ignore.txt`), so another wiki with the same layout can copy `tools/`
unchanged. `sync_agents.py` also needs the sync-note block that Layers shows.

- **`tools/search.py "<query>"`** — local BM25 search over `wiki/` and `raw/`.
  Each result is labeled `[wiki]` or `[raw]` and gives `path:line` for the best
  matching line. `--scope wiki|raw|all` limits the search (default `all`).
  `-n N` sets the result count. `--list` lists documents in scope. `--orphans`
  lists wiki pages with no inbound links.
- **`tools/dedup.py check <slug> [--title T] [--url U] [--path P]`** — run
  before you create a page. Proposes merges with existing pages; never edits a
  file. `tools/dedup.py --all` compares every pair of pages. Exit 1 means a
  human must decide. Pairs judged distinct go in `dedup-ignore.txt`.
- **`tools/lint.py`** — the mechanical lint checks, with counts for each.
  Exit 1 if any check found a problem.
- **`tools/sync_agents.py`** — regenerates the copy of this schema that the
  sync note under Layers names. `--check` exits 1 if the copy is stale.
- **`tools/wikilib.py`** — shared loaders for the tools above; not run directly.

`search.py`, `dedup.py`, and `lint.py` exit 2 if `raw/`, `wiki/`, or
`index.md` is missing, or on a usage error such as a malformed
`dedup-ignore.txt`. So a wrong folder never reports "0 found". Line numbers
count `\n` only, so they match `sed -n Np` and the editor.

---

## Style

- Write densely and factually. This is a reference work, not an essay.
- Neutral, encyclopedic tone. Attribute claims; don't editorialize.
- When unsure whether something belongs, prefer filing it over losing it —
  the lint pass will catch redundancy later.
