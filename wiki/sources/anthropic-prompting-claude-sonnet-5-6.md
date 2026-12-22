---
title: "Anthropic: Prompting Claude Sonnet 5.6"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Anthropic
date: accessed 2026-12-22 (model released 2026-12-21)
source_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6
source_path: raw/anthropic-prompting-claude-sonnet-5-6.md
models: [claude-sonnet-5-6]
as_of: 2026-12-22
tags: [prompting, model-specific, anthropic, sonnet-5-6, migration, memory, compaction]
---

# Anthropic: Prompting Claude Sonnet 5.6

> Anthropic's model-specific prompting page for Claude Sonnet 5.6, captured together
> with the "What's new" page. It covers the lower default effort, the end of
> thinking-off, and prompts for long agent runs: memory, compaction, and reports.

## Summary

Anthropic released `claude-sonnet-5-6` on 2026-12-21 for well-scoped coding, agent,
and enterprise work. As on the Opus 5.6 page, the method is to run existing
prompts first and add text only for a behavior that you see.

Two changes are the most likely to surprise a migration. **The default effort
drops** from `high` to `medium`. This change is silent: a request with no effort
setting behaves differently and returns no error. **Thinking cannot be turned off.**
This change is loud: a request that disables thinking returns a 400 error. Always-on
thinking can also make latency-sensitive chat slower. The
long-run sections carry the most reusable harness lessons: save to memory after
each state change, compact and do not clear, and write the summary prompt for what
must survive. See [[agent-memory]] and [[context-engineering]].

## Key points

### Model facts
- $2 input / $10 output per million tokens. Cache reads cost 5% of the input price.
- 1M context, 128K maximum output, adaptive thinking that is always on. Knowledge
  cutoff October 2026.

### Effort and thinking
- Start at `medium`. Try `max` last: it can use the whole `max_tokens` limit on
  thinking and leave an empty answer.
- In Claude Code at default levels it cost around 10 percent more than Sonnet 5.5,
  because it works more thoroughly. `low` costs less and often still beats Sonnet 5.5.
- To cut thinking, use `low` plus a "minimal thinking" paragraph that exempts
  multi-step arithmetic. Thinking tokens fell by more than half. Accuracy can drop
  on long logic problems and strict formatting.
- For latency-critical chat that ran with thinking off, the page says that Sonnet
  5.5 or Haiku 5.5 might fit better.

### Initiative and scope: two paragraphs that work as a pair
- **Paragraph A** (finish the task, choose sensible defaults, stop only before risky
  steps) cut needless stops. Alone, it caused more guessing and more unrequested
  edits.
- **Paragraph B** (smallest change that does the request; suggest anything else)
  corrects that. The pair worked well on office tasks and less well on coding. It
  sometimes skipped small fixes that the user wanted.

### Research, computer use, and web edits
- A "few searches at a time, answer once each part has a good source" prompt
  stopped context overflow errors, and web calls and input tokens fell by at least 30
  percent. For hard-to-find answers, raise effort, because the model can also stop
  too early.
- Computer use: put every predictable action in one call, if the application
  responds at once.
- Web edits: publish first, then one check under 15 seconds. The median wait fell
  about 40 percent at `medium` and 50 percent at `high`. About 1 in 10 edits had to
  be published again. Similar wording caused more errors on spreadsheets and
  contracts.

### Long agent runs
- **Memory:** save after each action that changes something, with the exact result
  and any ID, before the next tool call. More interrupted tasks finished correctly,
  with about 8 percent more requests, and the notes were more likely to be out of
  date.
- **Compaction, not clearing:** a harness that clears old thinking and tool results
  can cost several times as much, and long tasks occasionally might not finish.
- **Summary prompt for code:** keep every file path verbatim. The model remembered
  nearly every path, against just under 80 percent with the default prompt.
- **Summary prompt for long chats:** keep every user fact, preference, and decision,
  under 1,000 words. It can drop file paths, so do not use it for coding.
- **Summaries can leak** confidential system prompt text. Do not show them to end
  users.
- **Final reports:** ask for every change and anything that failed, was assumed, or
  was not tested. Reports grew about 20 to 25 percent.
- **Removed tools:** use a `tool_removal` block (beta), plus a standing line that
  forbids calls to tools that are no longer available.

### Instruction hold
- A paragraph that says the rules hold when a user argues, claims an exception, or
  keeps asking kept format and persona in about 90 percent of conversations,
  against about 60 percent with a short system prompt alone.
- "Use no tags, footnotes or markup" can suppress citations. "Plain text only" did
  not.

### Nine breaking changes from Sonnet 5.5
1. `thinking: {"type": "between_tools"}` returns 400.
2. Responses can start with `thinking` blocks.
3. Editing earlier turns returns 400 by default.
4. Structured outputs can stop with `schema_enforcement_failed`.
5. Most nonstandard schema keywords, such as `nullable`, return 400.
6. Computer use needs `computer_toolset_20260801`.
7. The advisor tool rejects Sonnet 5.5 as the advisor.
8. Some MCP server names, such as `localhost:8080`, return 400.
9. The extended batch output header has no effect.

Sonnet 5.6 thinking blocks carry over only to Opus 5.6. Sonnet 5.6 reads blocks from
Opus 5.5, Opus 5, and Sonnet 5.5, but not from Opus 5.6.

## Changes from the previous generation

Compared with [[anthropic-prompting-claude-sonnet-5-5]] (Claude Sonnet 5.5, now legacy).

**Added:** minimal-thinking text, memory-save rule, two compaction prompts,
summary leak warning, removed-tool calls, instruction hold, citations, web edit
speed, computer-use batching, and the `cryptanalysis` refusal category.

**Not mentioned on the new page:** JSON answers to reasoning tasks, mid-turn user
messages read as injection, tolerant tool-call matching, crop and zoom tools for
charts, and the check-your-work paragraph for `low` effort. Unlike the Opus 5.6
page, this page does not send readers to its predecessor.

**Changed**
- Default effort `high` → `medium`.
- Thinking off (`between_tools`) → not accepted.
- "Think less" by prompt: Sonnet 5.5 said that it was not reliable. Sonnet 5.6
  supplies a prompt that cut thinking tokens by more than half.
- Search: Sonnet 5.5 needed a push to search. Sonnet 5.6 can search too much.

## Entities

[[anthropic]], [[claude]]

## Concepts

[[prompt-tuning-axes]], [[agent-memory]], [[context-engineering]],
[[agent-harness]], [[agent-instructions]], [[tool-design]], [[guardrails]]

## Connections

- Predecessor: [[anthropic-prompting-claude-sonnet-5-5]]. Same launch:
  [[anthropic-prompting-claude-opus-5-6]].
- The memory rule is a concrete form of the write discipline in
  [[anthropic-eng-components-of-agent-memory]].
- The exact-path summary prompt matches the older advice to keep state in files that
  survive summarization ([[agent-harness]]).

## Contradictions / open questions

- **Prompting for less thinking.** The Sonnet 5.5 and Opus 5.5 pages said that effort
  is more reliable than prompt text for less thinking. This page gives a prompt
  with a large measured effect. It is used **with** `low` effort, so the
  two claims can both hold.
- **Clearing tool results.** This page warns against harnesses that clear old
  thinking and tool results on long tasks. Older pages list tool-result clearing as a
  light form of compaction ([[anthropic-eng-context-engineering]]). The warning is
  scoped to this model.
