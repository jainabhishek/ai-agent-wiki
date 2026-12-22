# Using a "chaos loop" to harden the Claude Docs launch — Anthropic (claude.dev blog) (raw capture)

> Source: https://claude.dev/blog/chaos-loop-claude-docs-launch/
> Publisher: Anthropic (claude.dev blog) · Date: 2026-11-17
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed).
> Byline: Vivek Nair; category "Engineering"; 9 min read.
> The full headline adds: 60 server errors across billions of requests.
> Items marked "(alt text)" come from the figure descriptions in the live page's HTML.
> Policy: agent-written condensed paraphrase. Headings, numbers, and identifiers are kept;
> prose and example prompts are paraphrased; only a few short phrases are quoted.

## Introduction
- Claude Docs: a doc editor shared by people and Claude sessions. Released September 16, 2026.
- Three weeks before launch it was a single-node proof of concept with a few thousand internal
  users. The team expected millions of docs in the first days.
- By September 22: over 4.6 million docs; 60 server errors in 2 billion requests; no rollback;
  about 50 memory-optimized pods.
- Two decisions: a chaos loop at launch scale (two weeks of Claude trying to break staging and
  fixing what failed), and a service legible to Claude (accurate telemetry; no runtime whose
  memory or CPU use the code cannot control, such as one with garbage collection).
- Model: "an internal research model roughly comparable to Claude Fable 5.2".

## The chaos loop
- From September 4, about two weeks before launch, Claude loaded a staging copy of production
  with over a million synthetic docs a day and broke core components on purpose.
- One Claude Code session coordinated: pick a scenario, run the harness, read telemetry, propose a
  fix, ship to staging, repeat. Sub-agents did most of the work: about 11 at a time in the busiest
  week, 30 at the peak.
- The coordinator used the Slack MCP to talk to an internal variant of Claude Tag. Other
  infrastructure teams' agents checked the scaling plan for known pitfalls.
- Scenarios: 10M new docs in one day; 22,000 live connections that reconnect at the same time;
  a hot doc with hundreds of viewers, a server killed mid-load, and a stalled database.
- Each iteration: push one feature to saturation, read telemetry through the Datadog MCP, return a
  short menu of options with a recommendation. Easy-to-undo changes were written, deployed to
  staging, and retested. Each database query reported its name and rows scanned versus returned.
- Fig 1 (alt text): Claude reviews its change in a separate session; the person picks an option
  and approves.
- Hard-to-undo decisions (database schema, key layout, how a doc is stored and materialized)
  needed the author's approval. Claude stopped and asked, usually with a recommendation that he
  accepted.
- Two invariants: docs open almost instantly, even with long history; tests must show that an
  acknowledged edit is still there.

## Making the service legible to Claude
- Cites Felix Rieseberg: raise the "altitude" of the prompt; ask for the outcome (a crash-free
  app), not single fixes. This needs code that lets Claude pull reports and reproduce crashes.

### A diagnostic loop
- Each iteration Claude added telemetry it found missing.
- Memory example: one large doc used about 3 GB. Claude's first fix shrank a cache; the next run
  showed the memory was in a dependency's cache, so Claude dropped the change. Finer profiling
  found that each keystroke copied the doc into several structures, a few MB each time. The fix
  was copy-on-write.
- After about three days the doc peaked around 180 MB, and the launch estimate went from more
  than 500 pods to about 50.

### Legible technology choices
- Models hill climb best on a clean signal. The team expected garbage collection to add noise.
- Rust: all of a doc's memory sits in structures the team defined. No comparison with Go was run.
- Few dependencies; the needed ones were vendored so Claude could read and measure them.
- Rust is hard for people, but Claude writes it well, so that cost matters less.

## Launch week
- First million docs in about 30 hours. Production was rolled 629 times in September with no
  rollback.
- Seven of the ten rehearsed scenarios happened in production. Fixes were already behind runtime
  flags, so the response was usually to flip a flag.

## Why this works now
- Older models read telemetry well but forgot the goal ten or twenty iterations in ("goal drift").
- The newer model held all invariants across many compactions, and the author never repeated them.
- Cites Vercel: Turborepo up to 96% faster with a similar supervised loop.

## What it cost
- Inference cost roughly $125,000 (end of August to launch day), at Claude Fable 5.2's API
  list price (November 2026). The author guesses the same work once took a team about six months.
- Most spend: reading telemetry, proposals, fixes, code review.
- Causes: unusual scale, and trial and error with the setup. He thinks half would now suffice.

## Trying this out
- Estimate for a small stack (a couple of Kubernetes nodes and a Postgres instance): about a third
  of the changes would remain, or $3,000 to $10,000 for a two-week push. Not tested.
- Assumes one engineer, Claude Code, staging, and an observability provider. A single agent also
  works if sub-agents burn too many tokens.
- Steps: give Claude telemetry access through MCP; have it write a load script at ten times real
  traffic that also breaks things; prefer a stack Claude can measure; write down key invariants
  first; for anything hard to undo, make Claude stop with options and a recommendation.
