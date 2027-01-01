# Log

Append-only, chronological record of activity. Newest at the bottom. Each entry
starts with `## [YYYY-MM-DD] <type> | <title>` so the log is greppable:

```
grep "^## \[" log.md | tail -5
```

Event types: `ingest`, `query`, `lint`, `schema`.

---

## [2026-06-21] schema | wiki initialized
- Scaffolded the research-wiki structure per the LLM Wiki pattern.
- Created: CLAUDE.md (schema), index.md, log.md, templates/, tools/search.py.
- Ready to ingest the first source.

## [2026-06-21] ingest | Anthropic — Building Effective Agents
- source: wiki/sources/anthropic-building-effective-agents.md (raw/anthropic-building-effective-agents.md)
- touched: [[anthropic]], [[agents-vs-workflows]], [[workflow-patterns]], [[tool-design]], [[agent-design-principles]], [[agent-orchestration]], overview, index

## [2026-06-21] ingest | OpenAI — A Practical Guide to Building Agents
- source: wiki/sources/openai-practical-guide-to-building-agents.md (raw/openai-practical-guide-to-building-agents.txt)
- touched: [[openai]], [[openai-agents-sdk]], [[agent-core-components]], [[agent-instructions]], [[guardrails]], [[agent-orchestration]], [[tool-design]], overview, index

## [2026-06-21] query | best practices shared by Anthropic and OpenAI
- filed synthesis: wiki/synthesis/agent-building-best-practices-anthropic-vs-openai.md
- comparison table + distilled checklist across both guides

## [2026-06-21] ingest | Anthropic blog — Steering Claude Code
- source: wiki/sources/anthropic-steering-claude-code.md
- touched: [[claude-code]], [[agent-steering]], [[agent-skills]], [[context-engineering]], [[agent-orchestration]], [[guardrails]], [[anthropic]], index

## [2026-06-21] ingest | Anthropic blog — Lessons from Building Claude Code (skills)
- source: wiki/sources/anthropic-lessons-building-claude-code-skills.md
- touched: [[agent-skills]], [[claude-code]], [[agent-steering]], [[anthropic]], index

## [2026-06-21] ingest | Anthropic blog — Harnessing Claude's Intelligence
- source: wiki/sources/harnessing-claudes-intelligence.md
- touched: [[agent-harness]], [[context-engineering]], [[tool-design]], [[agent-design-principles]], [[claude]], [[anthropic]], index

## [2026-06-21] ingest | Anthropic blog — The Evolution of Agentic Surfaces
- source: wiki/sources/anthropic-evolution-of-agentic-surfaces.md
- touched: [[agent-harness]], [[agent-orchestration]], [[context-engineering]], [[guardrails]], [[claude-managed-agents]], [[claude-agent-sdk]], [[anthropic]], index

## [2026-06-21] ingest | new entities/concepts + cross-link sweep
- new entities: [[claude]], [[claude-code]], [[claude-agent-sdk]], [[claude-managed-agents]]
- new concepts: [[agent-skills]], [[agent-steering]], [[context-engineering]], [[agent-harness]]
- updated synthesis with Anthropic operational depth; updated overview + index
- scope note: ingested only the engineering/best-practice posts from claude.com/blog;
  skipped pure product announcements (managed-agents launches, hackathons, connectors auth, etc.)

## [2026-06-21] ingest | Anthropic Eng — Effective Context Engineering for AI Agents
- source: wiki/sources/anthropic-eng-context-engineering.md (primary source)
- touched: [[context-engineering]], [[tool-design]], [[agent-harness]], [[agent-orchestration]], [[agent-design-principles]], [[claude]], [[claude-code]], [[anthropic]], index

## [2026-06-21] ingest | Anthropic Eng — Writing Effective Tools for Agents
- source: wiki/sources/anthropic-eng-writing-tools-for-agents.md (primary source)
- touched: [[tool-design]], [[agent-evals]] (new), [[context-engineering]], [[claude]], [[anthropic]], index

## [2026-06-21] ingest | Anthropic Eng — Effective Harnesses for Long-Running Agents
- source: wiki/sources/anthropic-eng-effective-harnesses-long-running-agents.md (primary source)
- touched: [[agent-harness]], [[agent-evals]], [[agent-orchestration]], [[claude-agent-sdk]], [[anthropic]], index
- new concept: [[agent-evals]]

## [2026-06-21] ingest | Anthropic Eng — Demystifying Evals for AI Agents
- source: wiki/sources/anthropic-eng-demystifying-evals.md (primary source)
- touched: [[agent-evals]] (major expansion), [[anthropic]], [[claude]], index

## [2026-06-21] lint | partial ingest — 2 of 6 engineering posts pending
- fetched + ingested: context-engineering, writing-tools, harnesses, demystifying-evals
- PENDING (transient WebFetch limit): multi-agent-research-system → enrich [[agent-orchestration]];
  agent-skills (eng) → enrich [[agent-skills]]
- skipped tangential eng posts: postmortems, SWE-bench, infra-noise, eval-awareness,
  contain-claude, C-compiler, contextual-retrieval, desktop-extensions, auto-mode, sandboxing

## [2026-06-21] ingest | Anthropic Eng — How We Built Our Multi-Agent Research System
- source: wiki/sources/anthropic-eng-multi-agent-research-system.md (primary source)
- touched: [[agent-orchestration]] (multi-agent evidence), [[anthropic]], [[claude]], index

## [2026-06-21] ingest | Anthropic Eng — Equipping Agents with Agent Skills
- source: wiki/sources/anthropic-eng-agent-skills.md (primary source)
- touched: [[agent-skills]] (SKILL.md + 3-level disclosure), [[claude-code]], [[claude-agent-sdk]], [[anthropic]], [[claude]], index

## [2026-06-21] lint | all 6 core engineering posts ingested
- complete: building-effective-agents, context-engineering, writing-tools, harnesses,
  demystifying-evals, multi-agent-research-system, agent-skills
- wiki now ~21 sources/concepts/entities pages added across this thread; next gaps:
  MCP concept page; OpenAI-side harness/context depth; non-lab perspectives

## [2026-06-22] query | Obsidian graph analysis
- filed synthesis: wiki/synthesis/obsidian-graph-analysis.md
- summary: wiki-only graph has 35 pages, one connected component, 407 directed
  wikilinks, 130 reciprocal link pairs, no unresolved internal links, and no
  wiki-only inbound orphans
- touched: [[obsidian-graph-analysis]], [[overview]], index

## [2026-06-22] query | bottom-right Obsidian graph component
- updated synthesis: wiki/synthesis/obsidian-graph-analysis.md
- summary: identified the bottom-right full-vault component as template/schema
  placeholder links plus a nearby isolated raw source capture
- touched: [[obsidian-graph-analysis]]

## [2026-06-22] schema | remove placeholder wikilinks from templates
- updated: CLAUDE.md, templates/source.md, templates/entity.md,
  templates/concept.md, templates/synthesis.md
- summary: converted fake placeholder wikilinks to plain placeholders so
  Obsidian no longer creates unresolved graph nodes for template examples
- touched: [[obsidian-graph-analysis]]

## [2026-07-21] ingest | Cursor — Agent Swarms and the New Model Economics
- summary: wiki/sources/cursor-agent-swarm-model-economics.md
- touched: [[cursor]], [[multi-agent-economics]], [[agent-orchestration]],
  [[agent-harness]], [[context-engineering]], [[agent-evals]],
  [[workflow-patterns]], [[agent-design-principles]], [[agent-instructions]],
  [[overview]], index, README
- source note: live web source; `raw/` remains unchanged per repository policy

## [2026-08-06] schema | model-scoped pages: `models:` + `as_of:` frontmatter
- updated: CLAUDE.md, templates/source.md
- summary: prompting guidance is a per-model contract, not shared theory —
  cross-vendor/cross-generation synthesis of prompting advice is not filed.
  Model-specific claims must declare exact API model IDs and a verification
  date; scope follows the vendor's own current/legacy split; values live in
  sources, never in concepts.
- touched: [[overview]], index

## [2026-08-06] ingest | Model-scoped prompting guidance (Claude 5 series, GPT-5.6)
- summaries: wiki/sources/anthropic-prompting-claude-opus-5.md,
  wiki/sources/anthropic-prompting-claude-sonnet-5.md,
  wiki/sources/anthropic-prompting-claude-fable-5.md,
  wiki/sources/openai-prompt-guidance-gpt-5-6.md
- new concept: wiki/concepts/prompt-tuning-axes.md — the durable re-tuning axes,
  deliberately holding no values
- touched: [[prompt-tuning-axes]], [[agent-instructions]],
  [[agent-design-principles]], [[overview]], index, CLAUDE.md
- contradiction flagged: `reasoning_extraction` refusals on Claude Fable 5 put
  the older implementation of the Transparency principle (prompt the model to
  narrate its reasoning) in tension with current model behavior; recorded on
  [[agent-design-principles]]
- scope: excludes Anthropic 4.x (incl. Haiku 4.5), GPT-4.1, GPT-5 — per the
  per-model-contract rule, superseded generations are not carried forward
- source note: live web sources; `raw/` remains unchanged per repository policy

## [2026-08-06] ingest | raw captures added for model-scoped prompting sources
- corrects the "source note" on the model-scoped prompting ingest above, which
  claimed `raw/` should stay unchanged. That generalized a one-off note from the
  Cursor ingest into a policy; the dominant precedent is the opposite — every
  other `raw/` file is an agent-written WebFetch capture, added across four
  ingest commits (37691df, 307ccd8, b804204).
- added: raw/anthropic-prompting-claude-opus-5.md,
  raw/anthropic-prompting-claude-sonnet-5.md,
  raw/anthropic-prompting-claude-fable-5.md,
  raw/openai-prompt-guidance-gpt-5-6.md
- `source_path:` added to all four source pages.
- rationale: every cited URL moved host during capture (`docs.claude.com` →
  `platform.claude.com` 302; `cookbook.openai.com` → `developers.openai.com`
  308; one OpenAI help-center URL returned 403). Without a capture there is
  nothing to re-check a page against when a link rots.
- also: the fuller OpenAI capture surfaced sections the first condensed fetch
  missed — contradiction review, PTC handoff design and `program_output` testing,
  long-running workflow state and prompt caching, check-work-before-finishing,
  and effort-as-second-resort. [[openai-prompt-guidance-gpt-5-6]] expanded
  accordingly.
- touched: [[openai-prompt-guidance-gpt-5-6]],
  [[anthropic-prompting-claude-opus-5]],
  [[anthropic-prompting-claude-sonnet-5]],
  [[anthropic-prompting-claude-fable-5]]

## [2026-10-12] lint | new Anthropic and OpenAI agent guidance since 2026-08-06
- stale by construction: all four model-scoped source pages. Anthropic's models
  overview lists `claude-opus-5`, `claude-sonnet-5`, and `claude-fable-5` under
  "Legacy models"; current is `claude-fable-5-1`, `claude-opus-5-5`,
  `claude-sonnet-5-5`, `claude-haiku-5-5`. OpenAI's models page lists
  `gpt-6-astra`, `gpt-6.1-sol`, `gpt-6-luna`; plain `gpt-5.6` is gone (only the
  `gpt-5.6-cyber` specialist remains). Pages: [[anthropic-prompting-claude-opus-5]],
  [[anthropic-prompting-claude-sonnet-5]], [[anthropic-prompting-claude-fable-5]],
  [[openai-prompt-guidance-gpt-5-6]]. Not yet re-verified or retired — awaiting
  the human's decision.
- replacements confirmed to exist (HTTP 200): `prompting-claude-opus-5-5`,
  `prompting-claude-sonnet-5-5`, `prompting-claude-haiku-5-5`,
  `prompting-claude-fable-5-1` under platform.claude.com/docs/en/build-with-claude/
  prompt-engineering/. OpenAI publishes a prompting section only for GPT-6 Astra
  (developers.openai.com/api/docs/guides/latest-model/gpt-6-astra); none for
  GPT-6.1 Sol or GPT-6 Luna.
- new since 2026-08-06, not ingested (Anthropic, claude.dev/blog): building
  effective agent automations (2026-10-08); Claude Code in the cloud
  (2026-10-06); automating eval design and hillclimbing (2026-09-28); building
  with Claude Sonnet 5.5 (2026-09-28); getting the most out of Opus 5.5
  (2026-09-22).
- new since 2026-08-06, not ingested (OpenAI, developers.openai.com/blog):
  rethinking skills and prompts for GPT-6 Astra (Sep 2026); automating
  repetitive work at OpenAI with Codex (2026-08-25); Codex as a platform (page
  metadata says 2026-07-07, page text says 2026-08-19 — date unresolved).
- OpenAI platform changes, from the official API changelog: Assistants API shut
  down 2026-08-26; GPT-6 Astra released 2026-09-03; Agents API (managed Codex
  harness) public beta 2026-09-10; GPT-6 Sol and Luna 2026-09-22; GPT-6.1 Sol
  2026-09-29; computer use in the Agents API 2026-09-29.
- older candidates, never ingested (previously out of scope, not misses):
  Anthropic engineering — how we contain Claude (2026-05-25), scaling Managed
  Agents (2026-04-08), Claude Code auto mode (2026-03-25), harness design for
  long-running apps (2026-03-24), infrastructure noise in agentic evals
  (2026-02-05), advanced tool use (2025-11-24), code execution with MCP
  (2025-11-04). claude.dev — new rules of context engineering for Claude 5
  (2026-07-24), a harness for every task (2026-06-02), prompt caching is
  everything (2026-04-30), seeing like an agent (2026-04-10). OpenAI — shell +
  skills + compaction (2026-02-11), testing agent skills with evals
  (2026-01-22), skills for OSS maintenance (2026-03-09), one year of Responses
  (2026-03-11), private MCP servers (2026-06-26).
- touched: log.md only

## [2026-10-12] schema | legacy status for model-scoped pages
- added to CLAUDE.md: a third option beside re-verify and retire. A page whose
  model the vendor no longer lists as current keeps its claims and gets
  `status: legacy`, `superseded_by: [...]`, a dated banner, and a place in the
  "Legacy" subsection of `index.md`.
- added `status:` and `superseded_by:` to `templates/source.md`.
- applied to [[anthropic-prompting-claude-opus-5]],
  [[anthropic-prompting-claude-sonnet-5]], [[anthropic-prompting-claude-fable-5]],
  [[openai-prompt-guidance-gpt-5-6]] (see the 2026-10-12 lint entry above).

## [2026-10-12] ingest | Anthropic and OpenAI agent guidance, Nov 2025 – Oct 2026 (30 sources)
- trigger: the 2026-10-12 lint above. The human asked to keep the legacy
  prompting pages and add everything the lint listed as missing.
- model-scoped (current models): [[anthropic-prompting-claude-fable-5-1]],
  [[anthropic-prompting-claude-opus-5-5]], [[anthropic-prompting-claude-sonnet-5-5]],
  [[anthropic-prompting-claude-haiku-5-5]], [[anthropic-building-with-sonnet-5-5]],
  [[anthropic-getting-most-out-of-opus-5-5]], [[openai-prompting-gpt-6-astra]],
  [[openai-rethinking-skills-prompts-gpt-6-astra]]
- new since 2026-08-06: [[anthropic-building-effective-agent-automations]],
  [[anthropic-claude-code-in-the-cloud]],
  [[anthropic-automating-eval-design-hillclimbing]],
  [[openai-automating-repetitive-work-codex]], [[openai-codex-as-a-platform]],
  [[openai-agents-api-guide]]
- older, never ingested: [[anthropic-eng-how-we-contain-claude]],
  [[anthropic-eng-scaling-managed-agents]], [[anthropic-eng-claude-code-auto-mode]],
  [[anthropic-eng-harness-design-long-running-apps]],
  [[anthropic-eng-infrastructure-noise-evals]], [[anthropic-eng-advanced-tool-use]],
  [[anthropic-eng-code-execution-with-mcp]],
  [[anthropic-new-rules-context-engineering-claude-5]],
  [[anthropic-harness-for-every-task]], [[anthropic-prompt-caching-is-everything]],
  [[anthropic-seeing-like-an-agent]], [[openai-shell-skills-compaction]],
  [[openai-testing-agent-skills-with-evals]], [[openai-skills-for-oss-maintenance]],
  [[openai-one-year-of-responses]], [[openai-private-mcp-servers]]
- new pages: [[model-context-protocol]] (concept), [[openai-agents-api]],
  [[openai-codex]] (entities)
- corrections to the lint entry: "Codex as a platform" is dated 2026-08-19 by
  its byline; the 2026-07-07 was a linked changelog URL. "Rethinking skills and
  prompts for GPT-6 Astra" is dated 2026-09-11 by its byline.
- scoping decisions: [[openai-prompting-gpt-6-astra]] is scoped to all three
  GPT-6 model IDs, because OpenAI calls its practices a starting point for the
  whole family. [[anthropic-prompting-claude-fable-5-1]] includes
  `claude-mythos-5-1` from the page metadata only.
  [[anthropic-new-rules-context-engineering-claude-5]] has no `models:` field,
  because it names models only as examples of a generation.
- method: six helpers wrote the source pages in parallel; six more merged their
  notes into shared pages, each checking every claim against its source page.
  `raw/` captures are condensed paraphrase (the repo is public).
- touched: index, overview, [[agent-building-best-practices-anthropic-vs-openai]],
  [[anthropic]], [[openai]], [[openai-agents-sdk]], [[claude]], [[claude-code]],
  [[claude-managed-agents]], [[claude-agent-sdk]], and the concept pages
  [[agent-harness]], [[guardrails]], [[agent-steering]], [[context-engineering]],
  [[agent-instructions]], [[agent-evals]], [[workflow-patterns]],
  [[multi-agent-economics]], [[agents-vs-workflows]], [[tool-design]],
  [[agent-core-components]], [[agent-skills]], [[agent-orchestration]],
  [[prompt-tuning-axes]], [[agent-design-principles]]
- contradictions recorded (both claims kept, with sources and dates):
  [[claude-managed-agents]] — where the latency win came from (sandbox spins up
  in parallel, Jun 2026, vs. containers created only on first tool call, Apr
  2026); [[tool-design]] — worked examples in tool descriptions (Dec 2024 and
  Nov 2025 for, Jul 2026 against); [[agent-evals]] — "target weaknesses" vs.
  the failure-fingerprint warning (Sep 2026); [[agent-instructions]] —
  step-level instructions (2025) vs. judgement over blanket rules (2026);
  [[agent-steering]] — auto-memory narrows `CLAUDE.md` (Jul 2026);
  [[guardrails]] — cloud sessions and scheduled agents have no per-command
  approval; [[prompt-tuning-axes]] — three settings reversed between the 5 and
  5.x generations; [[agent-orchestration]] — separate verifier subagents vs.
  "no reviewer subagents unless asked"; [[openai]] — no Terra tier in GPT-6;
  [[anthropic-getting-most-out-of-opus-5-5]] — blog and docs disagree in four
  places.
- checks: `tools/search.py --orphans` reports no orphans; every `[[link]]` in
  wiki/, index.md, and log.md resolves to a page.

## [2026-10-12] query | refresh Obsidian graph analysis
- updated synthesis: [[obsidian-graph-analysis]]
- summary: the wiki-only graph grew from 35 pages and 408 links (June) and 44
  pages and 516 links (`main`, August) to 77 pages and 1,255 links, with 419
  reciprocal pairs, one connected component, no unresolved links, and no pages
  without a `wiki/` inbound link. Concept hubs grew most:
  [[context-engineering]] and [[agent-harness]] 18–19 → 51 inbound links,
  [[guardrails]] 14 → 45. OpenAI coverage roughly doubled; Anthropic sources
  still outnumber OpenAI about 3 to 1.
- method: a script collects wikilinks from every page under `wiki/`, drops
  self-links and duplicates, and computes components on the undirected graph.
  The August column reruns it on `main`.
- touched: [[obsidian-graph-analysis]], index

## [2026-10-12] schema | agent-written raw captures are paraphrase
- added to CLAUDE.md (Ingest): web pages the agent captures into `raw/` are
  condensed paraphrase. Headings, numbers, parameter names, and identifiers
  stay exact; prose and example prompts are paraphrased; quotes stay under 15
  words. The header records the fetch method actually used.
- why: the repo is public and the sources are copyrighted. The human asked
  whether to keep paraphrase or copy prompts verbatim; paraphrase stays.
- the three Aug 2026 Anthropic prompting captures that quote prompt blocks
  verbatim are left unchanged, because `raw/` is immutable.

## [2026-10-12] ingest | six Anthropic Engineering backlog posts
- summaries: [[anthropic-eng-claude-code-sandboxing]] (Oct 2025),
  [[anthropic-eng-claude-code-best-practices]] (Apr 2025),
  [[anthropic-eng-think-tool]] (Mar 2025), [[anthropic-eng-building-c-compiler]]
  (Feb 2026), [[anthropic-eng-ai-resistant-evaluations]] (Jan 2026),
  [[anthropic-eng-eval-awareness-browsecomp]] (Mar 2026)
- trigger: the human asked to add the six posts that the earlier 2026-10-12
  ingest named as not yet ingested.
- superseded content: the best-practices URL now redirects to a maintained docs
  page (modified 2026-10-06); the raw capture holds the 2025 text from the
  Wayback Machine plus a labeled second capture of the successor page. A Dec
  2025 banner on the think-tool post recommends extended thinking instead.
- no `models:` field on any of the six; each names the model and date its
  findings were measured on.
- contradictions recorded: [[guardrails]] — "an injection inside the sandbox
  cannot impact user security" (Oct 2025) vs. exfiltration through an
  allowlisted domain (May 2026); [[agent-evals]] — starting a test where the
  current model struggles vs. the failure-fingerprint warning;
  [[tool-design]] — long tool guidance in the system prompt (Mar 2025) vs. in
  the tool description only (Jul 2026); [[agent-orchestration]] — multi-agent
  BrowseComp gains vs. 3.7x unintended solutions; [[multi-agent-economics]] —
  no-planner design vs. planner-plus-workers advice.
- resolved: the open question in [[agent-orchestration]] about replication on
  ordinary git repositories now has one data point ([[anthropic-eng-building-c-compiler]]).
- touched: index, overview, [[anthropic]], [[claude-code]], [[guardrails]],
  [[agent-evals]], [[agent-orchestration]], [[agent-harness]], [[tool-design]],
  [[multi-agent-economics]], [[context-engineering]], [[model-context-protocol]]

## [2026-10-12] query | refresh Obsidian graph analysis (after backlog ingest)
- updated synthesis: [[obsidian-graph-analysis]]
- summary: 83 pages, 53 of them sources; 1,364 unique directed links; 445
  reciprocal pairs; one connected component; no unresolved links; no pages
  without a `wiki/` inbound link. Same script as the earlier refresh today.
- touched: [[obsidian-graph-analysis]], index

## [2026-10-12] ingest | full sweep of remaining Anthropic and OpenAI guidance (94 sources)
- trigger: the human asked whether the wiki covered everything from both
  vendors. A coverage check found gaps; the human said to add them and deploy.
- swept: all 257 claude.com articles and 284 customer stories (sorted by two
  helpers; 53 articles and 15 stories kept); OpenAI's openai.com Engineering
  and Security categories and learning-hub guides; 5 developer-blog posts that
  the first ingest had classified but skipped; 2 claude.dev posts cited by a
  new page; Anthropic's browser prompt-injection research.
- not ingested, with reasons: OpenAI "Agent security in the enterprise" (lead
  form asks for a work email); the GPT-5.6 and GPT-5 builder's guides (legacy
  models); 4 duplicates of pages already in the wiki; 47 announcements; 11
  beginner explainers; 269 testimonial customer stories; the OpenAI cookbook
  and both vendors' research papers (out of scope).
- corrected: OpenAI's practical guide to building agents is not revised; its
  page was re-dated 2026-01-15 with the 2025 content. The source page's date
  field now says so.
- new concept pages: [[prompt-injection]] (moved out of [[guardrails]]) and
  [[agent-memory]].
- model-scoped: [[anthropic-opus-5-5-long-coding-sessions]],
  [[anthropic-what-a-task-costs-opus-5-5]], [[anthropic-spending-your-effort]],
  [[openai-practical-guide-building-with-gpt-6]].
- case studies: claude.com customer stories carry no date, so their date is the
  access date. Every case-study claim on a concept page is phrased as a report.
- contradictions recorded (both claims kept, with dates):
  [[prompt-injection]] — classifiers detect injections (2025) vs. usually miss
  social engineering (Mar 2026), plus five tensions between vendors;
  [[guardrails]] — auto-mode approval rate 97% vs. 93%; agent as its own
  principal vs. bounded by the triggering user; [[agent-evals]] — trust in
  LLM judges; skill-creator tests (superseded); [[prompt-tuning-axes]] —
  whether effort shapes only thinking or all output; [[context-engineering]] —
  effort changes and the prompt cache (superseded, with a cloud-provider
  exception); stateless requests vs. server-side state; [[agent-orchestration]]
  — parallelism speed figures with different baselines (compatible);
  [[openai-codex]] — six tensions with Anthropic's containment findings;
  [[openai]] — Chat Completions future; [[claude-managed-agents]] — scheduled
  tasks vs. Managed Agents; [[multi-agent-economics]] — code edits on smaller
  models; [[model-context-protocol]] — whether MCP fits interactive agent UIs.
- pages now long enough to consider splitting: [[agent-evals]] (~600 lines),
  [[guardrails]] (identity and access could stand alone), [[agent-orchestration]]
  (multi-agent architecture vs. human-agent team operations), [[tool-design]]
  (interface craft vs. tool placement), [[agent-harness]].
- method: 17 ingest batches, then 9 merge helpers, each owning distinct shared
  pages and checking every claim against its source page before adding it.
- checks: `tools/search.py --orphans` reports no orphans; a link script finds no
  unresolved wikilinks across 179 pages and 3,184 links; every model-scoped
  page has `as_of:`; no model settings were added to concept pages.
- touched: index, overview, [[obsidian-graph-analysis]],
  [[agent-building-best-practices-anthropic-vs-openai]], 17 concept pages, 10
  entity pages.

## [2026-10-13] ingest | OpenAI — Agent security in the enterprise (white paper)
- summary: [[openai-agent-security-enterprise]]
- source: a PDF the human downloaded from OpenAI's learning hub and supplied
  (30 pages, cover dated August 2026, listed 2026-09-02). The 2026-10-12 sweep
  had skipped it because it sits behind a lead form. Captured as condensed
  paraphrase per the raw-capture rule.
- touched: [[agent-identity-and-access]] (new "Task-scoped authority" section:
  task tokens exchanged for narrow credentials, four access-request questions,
  stopping vs. revoking), [[guardrails]] (reach and blast radius, advisory vs.
  enforced controls, expansion gate, incident response), [[prompt-injection]],
  [[model-context-protocol]] (tools as a supply chain), [[agent-memory]],
  [[openai]], overview, index; links restored on
  [[openai-running-codex-safely]], [[anthropic-ciso-guide-agentic-ai]],
  [[anthropic-zero-trust-for-ai-agents]].
- open question extended on [[agent-identity-and-access]]: the paper binds each
  task token to the initiating user while treating the agent as a distinct
  principal, a third design beside Claude Tag's and Asana's.

## [2026-10-13] lint | split four concept pages that held two topics
- trigger: the 2026-10-12 merge left four pages covering two topics each, which
  the schema's atomic-pages rule forbids. The human said to split them.
- splits (old slug keeps its main topic, so existing links stay valid):
  [[agent-orchestration]] → [[human-agent-teams]]; [[tool-design]] →
  [[tool-placement]]; [[guardrails]] → [[agent-identity-and-access]];
  [[agent-evals]] → [[agent-verification]].
- [[human-agent-teams]] was thin after the move, so it was filled from 20
  source pages; it records four tensions, including whether planning or review
  is the new bottleneck, and whether each PR needs human review.
- back-reference sweep: 40 source pages re-pointed where the linking sentence
  concerns a moved topic; 15 more gained a link to [[human-agent-teams]].
- also fixed: 9 sources cited on concept pages but missing from their "Appears
  in" lists (5 pages). Sources listed but not cited inline were kept.
- checks: `tools/search.py --orphans` reports no orphans; a link script finds no
  unresolved wikilinks across 184 pages and 3,367 links; each new page's
  "Appears in" equals the sources it cites.

## [2026-10-13] schema | sync AGENTS.md with CLAUDE.md; refresh README
- found: `AGENTS.md`, the copy of the schema for agents that read that file
  name, last changed in June. It lacked the model-scoped/legacy rules
  (2026-08-06, 2026-10-12) and the raw-capture paraphrase rule (2026-10-12), so
  non-Claude agents followed an older contract.
- fix: `tools/sync_agents.py` regenerates `AGENTS.md` from `CLAUDE.md` (name
  swap plus a "generated, do not edit" note); `--check` exits 1 when stale.
  `CLAUDE.md` now says to run it after any schema change.
- README: page counts (13/8/14/2 → 148/10/23/2), source coverage, the nine-point
  thesis, the raw-capture and model-scoped conventions, and the `AGENTS.md`
  file.

## [2026-11-24] lint | new Anthropic and OpenAI agent guidance since 2026-10-13
- checked: Anthropic Engineering index, `claude.dev/sitemap.xml`, the Claude
  models overview, the OpenAI developer blog, and openai.com Engineering and
  Security pages.
- found: 13 agent-relevant posts not in the wiki; Claude Fable 5.1 no longer in
  Anthropic's current lineup; GPT-6.2 Astra and Sol now current at OpenAI.
- the human approved ingesting the 13 posts. GPT-6.2 is recorded as open on
  [[overview]], not ingested.

## [2026-11-24] ingest | Anthropic and OpenAI guidance, Oct–Nov 2026 (13 sources)
- summaries: wiki/sources/anthropic-eng-components-of-agent-memory.md,
  anthropic-eng-building-strong-safety-evaluations.md,
  anthropic-claude-code-team-verification.md, anthropic-solving-code-review.md,
  anthropic-prompting-claude-fable-5-2.md,
  anthropic-which-claude-model-to-build-with.md,
  anthropic-scaling-multi-agent-teams-fable-5-2.md,
  openai-inside-the-codex-sandbox.md,
  openai-securing-persistent-agents-openclaw.md,
  openai-codex-security-review-sdlc.md,
  openai-time-awareness-async-input-agents.md,
  openai-maintaining-software-gpt-6-family.md,
  openai-failover-across-model-providers.md
- touched: agent-evals, agent-memory (new "Offline consolidation (dreaming)"
  subsection), agent-verification (new "Running the verification layer as a
  system" subsection), guardrails, agent-harness, agent-orchestration,
  human-agent-teams, agent-instructions, agent-steering, agent-identity-and-access,
  multi-agent-economics, context-engineering, prompt-tuning-axes, tool-design,
  boundary-contracts, workflow-patterns; entities claude, anthropic,
  claude-code, claude-managed-agents, openai, openai-codex, openai-agents-api;
  overview; index.
- legacy: [[anthropic-prompting-claude-fable-5-1]] marked `status: legacy`,
  superseded by [[anthropic-prompting-claude-fable-5-2]]. The
  `[claude-opus-5-5, claude-fable-5-1]` page
  [[anthropic-spending-your-effort]] is not marked legacy, because Opus 5.5 is
  still current; it got a note instead.
- contradictions recorded: Sonnet 5.5 cache-read price ($0.20 in Sep, $0.10 on
  the pricing page 2026-11-24); starting model ("start smart" vs. Opus 5.5 at
  medium); Code Review research preview vs. GA; Explore subagent model; cause
  of the 16% → 54% review-comment rise; simulated users; Auto-review scope.
- method: five subagents wrote raw captures and source pages, one file pair
  each; the coordinator wrote the Codex sandbox pair (browser capture, because
  openai.com blocks curl) and made every concept, entity, index, and log edit.

## [2026-11-24] ingest | OpenAI — Using GPT-6.2 (prompting and migration)
- summary: wiki/sources/openai-prompting-gpt-6-2.md (`models: [gpt-6.2-astra,
  gpt-6.2-sol]`; fetched via the `.md` export).
- trigger: OpenAI's models overview, checked 2026-11-24, lists GPT-6.2 Astra,
  GPT-6.2 Sol, GPT-6.1 Terra, and GPT-6 Luna as current; GPT-6 Astra and
  GPT-6.1 Sol moved to "More models". The human approved this follow-up.
- legacy: [[openai-prompting-gpt-6-astra]],
  [[openai-rethinking-skills-prompts-gpt-6-astra]], and
  [[openai-maintaining-software-gpt-6-family]] marked `status: legacy`,
  superseded by [[openai-prompting-gpt-6-2]]. The GPT-6 prompting page also
  lists GPT-6 Luna (still current); its banner says so.
  [[openai-practical-guide-building-with-gpt-6]] kept live with a note, because
  one of its three models (Luna) is current.
- touched: context-engineering, agent-instructions, prompt-tuning-axes; entity
  openai; overview; index.

## [2026-11-24] ingest | six claude.com articles, Oct–Nov 2026
- trigger: a recount of the claude.com sitemap (it has no dates) found 40
  articles dated 2026-10-10 or later that the wiki lacked; the earlier claim
  that nothing was new was wrong. Sorted by title, 6 were agent-design
  guidance; the other 34 are announcements and were skipped. Customer stories
  were not triaged: their pages carry no date and the Internet Archive was
  offline.
- summaries: wiki/sources/anthropic-fold-subagents-into-main-loop.md,
  anthropic-building-always-on-agents.md, anthropic-self-hosted-managed-agents.md,
  anthropic-securing-coding-agents-enterprise.md,
  anthropic-agent-observability-claude-platform.md,
  anthropic-uber-ciso-insider-threat-ai.md
- touched: agent-orchestration, multi-agent-economics, tool-design,
  agent-harness, agent-memory, agent-identity-and-access, guardrails,
  prompt-injection, agent-evals; entities claude-code, claude-managed-agents,
  anthropic, claude (stale lineup summary fixed); index.
- contradictions recorded: tool overload by count vs. overlap; review scope
  for always-on agents (every action vs. higher-risk actions); Claude Code auto
  mode default (August plan list vs. every plan in November).

## [2026-11-24] query | refresh Obsidian graph analysis (after the Oct–Nov ingest)
- updated synthesis: [[obsidian-graph-analysis]]
- summary: 204 pages, 168 of them sources; 3,830 unique directed links; 1,192
  reciprocal pairs; one connected component; no unresolved links; no pages
  without a `wiki/` inbound link; 8 legacy source pages. Same script as the
  2026-10-12 refreshes; the 2026-10-13 column was rerun from commit `33759f8`.
- found: [[agent-building-best-practices-anthropic-vs-openai]] has not changed
  since 2026-10-12 and has 8 inbound links; [[guardrails]] (131 inbound) is the
  largest concept page.
- touched: [[obsidian-graph-analysis]], index

## [2026-11-24] query | refresh the Anthropic vs. OpenAI comparison
- updated synthesis: [[agent-building-best-practices-anthropic-vs-openai]]
- trigger: [[obsidian-graph-analysis]] found the page unchanged since
  2026-10-12; the human asked to refresh it.
- added: a 2026-11-24 section with seven architecture points both vendors now
  share (OS sandbox for local coding agents, a filtering network proxy, limits
  of domain allowlists, a trusted control plane, per-agent identity, full
  tracing, agent review as an extra reviewer), the stronger prefix rule, and
  one new difference (scope of automatic action review). Prompting advice
  stays on model-scoped pages.
- open questions: no OpenAI counterpart to Anthropic's eval-noise and
  safety-eval posts; no Anthropic counterpart to OpenAI's time-aware async
  agent loop.

## [2026-12-16] schema | hybrid search over raw/, duplicate check, counted lint
- updated: CLAUDE.md (and generated AGENTS.md), README.md, tools/search.py
- added: tools/wikilib.py, tools/dedup.py, tools/lint.py, dedup-ignore.txt
- why: the wiki has 204 pages and 167 raw files, past the size where the index
  alone is enough. `tools/search.py` searched `wiki/` only, so details that the
  summaries dropped were not searchable. Outside evidence, not yet ingested
  into `raw/`: a commenter on Karpathy's LLM Wiki gist
  (https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) compiled
  1,914 source pages into a 403-page wiki and asked 77 questions. The wiki
  alone scored 0.64, hybrid chunk RAG 0.72, the wiki plus its five most cited
  source pages 0.79, and the best retrieval pipeline 0.89.
  arXiv 2605.18490 (v3) found that a wiki connects findings across papers
  better, at about 21 times the tokens per query. A decomposition-retrieval
  variant of RAG closed most of that gap at lower cost, and the paper did not
  establish a citation-support advantage for the wiki.
- summary: `tools/search.py` now searches `wiki/` and `raw/`, labels each
  result `[wiki]` or `[raw]` with `path:line`, and takes `--scope
  wiki|raw|all`. Query now confirms exact numbers, quotes, and specific claims
  in the cited raw file before answering; raw wins on disagreement. Ingest
  runs `tools/dedup.py check` before creating any page; the tool proposes
  merges and the human approves them. `tools/lint.py` runs 11 mechanical
  checks and prints a count for each. `source_path: external` is now a
  documented value.
- lint result: 10 checks found 0 problems. `duplicates` found 3 pairs that wait
  for the human's decision; `dedup-ignore.txt` is empty:
  [[anthropic-prompting-claude-opus-5-5]] / [[anthropic-prompting-claude-haiku-5-5]],
  [[openai-prompting-gpt-6-2]] / [[openai-prompting-gpt-6-astra]] (different
  models), and [[anthropic-building-effective-agent-automations]] /
  [[anthropic-building-effective-agents]] (different posts).
- open question: the gist test and arXiv 2605.18490 are cited from outside the
  wiki. Ingest them so these numbers can be confirmed in `raw/`.

## [2026-12-22] lint | three duplicate pairs judged distinct
- the human decided that both pages in each of the 3 pairs stay.
- updated: dedup-ignore.txt
- result: `tools/lint.py` runs 11 checks, and each one finds 0 problems.

## [2026-12-22] ingest | Claude Opus 5.6, Claude Sonnet 5.6, GPT-6.3 Astra, and Nov–Dec 2026 vendor guidance
- trigger: the human asked for new pages, with the Claude 5.6 and new GPT models.
- model pages: [[anthropic-prompting-claude-opus-5-6]],
  [[anthropic-prompting-claude-sonnet-5-6]],
  [[anthropic-getting-most-out-of-opus-5-6]],
  [[openai-prompting-gpt-6-3-astra]], [[openai-persistent-reasoning]]
- other new sources (21): [[anthropic-rethinking-claude-code-best-practices]],
  [[anthropic-unhobbling-agent-harnesses]],
  [[anthropic-prs-doubled-every-45-days]],
  [[anthropic-work-after-you-open-a-pr]], [[anthropic-chaos-loop-claude-docs]],
  [[anthropic-eng-migrating-api-to-rust]],
  [[anthropic-eng-redesigning-source-control]],
  [[anthropic-path-to-ai-native-sdlc]], [[anthropic-ideas-into-ai-agents]],
  [[anthropic-agent-build-infrastructure]],
  [[anthropic-how-teams-evaluate-new-models]], [[anthropic-async-tools]],
  [[anthropic-skills-over-mcp]], [[anthropic-workload-authorization-grant]],
  [[anthropic-honeytokens]], [[anthropic-multi-agent-governance]],
  [[anthropic-emerging-multiagent-systems]], [[openai-async-tool-calling]],
  [[openai-agents-api-outcomes]], [[openai-production-monitoring-codex]],
  [[openai-webmcp-with-dots]]
- marked legacy (11 pages; every model in their `models:` field left
  the vendor's current lineup):
  [[anthropic-prompting-claude-opus-5-5]],
  [[anthropic-prompting-claude-sonnet-5-5]],
  [[anthropic-building-with-sonnet-5-5]],
  [[anthropic-getting-most-out-of-opus-5-5]],
  [[anthropic-opus-5-5-long-coding-sessions]],
  [[anthropic-what-a-task-costs-opus-5-5]], [[anthropic-spending-your-effort]],
  [[anthropic-fold-subagents-into-main-loop]],
  [[anthropic-building-always-on-agents]],
  [[anthropic-unhobbling-agent-harnesses]],
  [[openai-codex-security-review-sdlc]]
- noted, not legacy: [[openai-prompting-gpt-6-2]] (GPT-6.2 Sol is still
  featured), [[anthropic-which-claude-model-to-build-with]],
  [[anthropic-how-teams-evaluate-new-models]]. Each one still names a current
  model.
- refreshed: eight older banners now also point to the December model pages.
- contradiction recorded: whether local `/code-review` reads `REVIEW.md`
  ([[anthropic-work-after-you-open-a-pr]],
  [[anthropic-rethinking-claude-code-best-practices]]).
- touched: 20 concept pages, 8 entity pages, overview, index, and
  [[agent-building-best-practices-anthropic-vs-openai]].
- dedup: two candidate pairs; the human kept both as separate pages (recorded in
  `dedup-ignore.txt`).
- checked: a script compared every raw capture and source page with the
  downloaded text for runs of 12 matching words and for numbers with no source.
- skipped as product news: the model router, the Claude Ship launch post, Codex
  Ultrafast, the artifacts post, the Salesforce interview, and the
  security-projects list for defenders.
- open: "Evidence from scaling agents at Anthropic" is cited but not ingested.

## [2027-01-01] schema | agent-written raw captures are verbatim
- changed in CLAUDE.md (Ingest): a web page that the agent captures into `raw/`
  is a verbatim copy of the page text. The capture keeps every heading,
  paragraph, list, table, number, example prompt, and code block. It leaves out
  only navigation, cookie banners, and footers. The header still records the
  URL, publisher, byline date, capture date, and the fetch method actually
  used.
- why: the human decided it on 2027-01-01 ("revert to verbatim"). This replaces
  the decision of 2026-10-12, which made captures condensed paraphrases.
- condition: the repo is public and the captured pages are copyrighted. From
  now on, full copies of those pages go into `raw/`. The human decides whether
  to make the repo private or to keep `raw/` out of the public remote.
- unchanged: 191 of the 193 files in `raw/` have a header that says "condensed"
  or "paraphrase" (141 added from 2026-10-12 on, 50 added before). They stay as
  they are, because `raw/` is immutable. The human decides whether to capture
  them again.
- touched: CLAUDE.md, AGENTS.md (regenerated), README.md
