---
title: "Anthropic: Prompting Claude Opus 5.6"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Anthropic
date: accessed 2026-12-22 (model released 2026-12-21)
source_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6
source_path: raw/anthropic-prompting-claude-opus-5-6.md
models: [claude-opus-5-6]
as_of: 2026-12-22
tags: [prompting, model-specific, anthropic, opus-5-6, migration, harness, refusals]
---

# Anthropic: Prompting Claude Opus 5.6

> Anthropic's model-specific prompting page for Claude Opus 5.6, captured together
> with the "What's new" page. It lists behaviors to look for, a prompt for each,
> the measured effect of that prompt, and eight changes that can break Opus 5.5 code.

## Summary

Anthropic released `claude-opus-5-6` on 2026-12-21. The models overview says to
start with it for most workloads. The method on the page is: keep your Opus 5.5
prompts, run them, and add text **only for a behavior that you see**. Most
prompts come with a measured benefit and a measured side effect, so each one is a
trade, not a default. The page is for direct API users;
[[claude-code]] manages its own prompts.

Three themes stand out for agents. The model is **thorough**: it reads more in
research, and it runs long tests and scripts. It can be **over-cautious**: it can
treat another agent's warning as a rule. The API is **strict about history**: an
edit to the system prompt, the tools, or an earlier message returns a 400 error by
default. See [[prompt-tuning-axes]], [[agent-harness]], [[context-engineering]].

## Key points

### Model facts
- $4 input / $20 output per million tokens. Cache reads cost 5% of the input price.
- 1M context, 128K maximum output, adaptive thinking that is always on, and
  `medium` default effort. Knowledge cutoff October 2026.

### Settings
- **Effort:** start at `medium`. A level does not give the same amount of thinking
  as on Opus 5.5, so test several levels, `low` included.
- **Agentic coding:** set `max_tokens` to 128,000 and stream.
- **Compaction (beta):** allow at least 16,000 tokens for the summary, or 64,000 at
  `xhigh` or `max`. At 4,096 the model often returned no summary. With
  threshold compaction, a low limit fails with no error.
- **1-hour cache:** the 5-minute cache can expire while a command runs. The longer
  duration made such tasks about 20–25 percent cheaper.

### Prompts, with measured effects

| Behavior | What the prompt says | Benefit | Side effect |
|---|---|---|---|
| Reads too much in research (not coding) | Small tool outputs, narrow searches, widen after a miss | Cost down 10–33% | Slightly lower web research and workflow scores |
| Calls tools before it states a plan | State the plan first; update at major changes | Plan reliably first | About 10% more output tokens |
| Too many check-ins; obeys other agents' warnings | Treat warnings as things to check, not rules | Fewer check-ins, little cost change | Follows some instructions less; slightly more likely to disrupt another agent's work |
| Slow commands | A system message after any command over 15 s, at most once per minute: split and run in parallel | About 15% less time (8% if placed in the system prompt) | Slightly higher cost |
| Too terse for legal or similar work | No length target; never drop a point | More complete | 25–35% longer, 15–25% more expensive |
| Goes over strict word limits | Aim for about 70% of the maximum | Nearly all replies fit | Most are about 20% under |
| Wrong number-only answers at `low`/`medium` | Work the calculation out in thinking or with a tool | Significantly fewer errors | Very small output increase |
| Plain visuals | "Make visuals look better." in the user message | Most visuals improved | 15–40% more output tokens |

- Remove old style rules such as "drop grammar for brevity". They make the
  writing hard to follow.
- If an action must always have approval, enforce it in the application. The page
  says that a prompt is not a guarantee. See [[guardrails]].

### Eight breaking changes from Opus 5.5
1. 30-day data retention is required, except for organizations eligible for ZDR.
2. Editing earlier turns returns a 400 error by default. A change in an MCP
   server's tool list can cause it too.
3. Structured outputs and strict tools can stop with `schema_enforcement_failed`.
   Check the stop reason before you parse.
4. Most nonstandard schema keywords, such as `nullable`, return 400.
5. Computer use on Amazon Bedrock needs `computer_toolset_20260801`.
6. Some MCP server names, such as `localhost:8080`, return 400.
7. `speed: "fast"` returns an error where fast mode is not available.
8. The extended batch output header (`output-300k-2026-03-24`) has no effect.

### Behavior changes that raise no error
- Thinking summaries arrive after the reasoning ends. Reset client idle timeouts
  on any event, and show another progress indicator.
- Opus 5.6 thinking blocks do not carry over to any other model, or to an unlinked
  account. Opus 5.6 can read blocks from Opus 5.5, Sonnet 5.6, Fable 5.2, and
  Mythos 5.2.
- Context editing (beta) clears old tool results without a warning to the model.
- The model calls server and client tools in the same response more often.
- The API adds a note with the model's writing speed to the system prompt. It
  cannot be turned off. The model uses it for rough time estimates, which usually
  assume that the model does the work.

### Refusals
- Categories: `bio`, `cyber`, `cryptanalysis`, `frontier_llm`,
  `reasoning_extraction`. `cryptanalysis` can also stop benign cryptography, math,
  and theoretical computer science research.
- When you tell the model about a refusal, it might call the refusal a mistake. A
  suggested user message tells it to assume that the stop was right. That reduced
  arguing, but the model then left other parts of the request unfinished more often.
- Server-side fallback (beta) can retry on Opus 5.5, Opus 5, or Opus 4.8, but never
  for `general_harms` or `reasoning_extraction`.

## Changes from the previous generation

Compared with [[anthropic-prompting-claude-opus-5-5]] (Claude Opus 5.5, now legacy).

**Added:** focused research, slow-command reminder, 1-hour cache advice, compaction
limits, full-detail writing, word limits, calculations, list indentation, visual
polish, time estimates, the note about a refusal, and the `cryptanalysis` category
(new on this page, but Opus 5.5 can return it too).

**Not mentioned on the new page:** the unattended-run standing instruction and
continuation cap, multi-app exploration, elapsed-time budgets for agent teams,
`<pasted_content>` tags, chat thinking lines, and the frontend negative list. The
page sends readers with older prompts to the Opus 5.5 page first, so these items
are not withdrawn.

**Changed**
- **Initiative.** The Opus 5.5 page fixed early stops that ended with a report. The
  Opus 5.6 page fixes caution: pauses over side effects and deference to agents.
- **Exploration.** Opus 5.5 needed a prompt to look through more sources. Opus 5.6
  can read more than the task needs, and the prompt narrows it.
- **Progress updates.** On Opus 5.5 the notes arrived as `thinking` blocks. On
  Opus 5.6 the plan and most short updates are `text` blocks; only longer
  ones are `thinking` blocks.
- **History edits.** The API now rejects them by default.

## Entities

[[anthropic]], [[claude]]

## Concepts

[[prompt-tuning-axes]], [[agent-harness]], [[context-engineering]],
[[agent-orchestration]], [[guardrails]], [[tool-design]], [[agent-steering]]

## Connections

- Predecessor: [[anthropic-prompting-claude-opus-5-5]]. Same launch:
  [[anthropic-prompting-claude-sonnet-5-6]], which shares the progress-update
  prompt word for word.
- End-user companion: [[anthropic-getting-most-out-of-opus-5-6]].
- Other current models: [[anthropic-prompting-claude-fable-5-2]],
  [[anthropic-prompting-claude-haiku-5-5]].
- [[openai-prompting-gpt-6-2]] reports a parallel platform change: an edited prefix
  drops stored reasoning. OpenAI discards it; Anthropic returns an error.

## Contradictions / open questions

- **Checking work.** This page has no prompt to limit over-testing, only one to make
  slow commands faster. [[anthropic-getting-most-out-of-opus-5-6]] says that Opus
  5.6 checks more than Opus 5.5 and gives a `CLAUDE.md` text that caps testing.
- **Deference between agents.** The check-in prompt lowers deference to other
  agents, but it also makes the model slightly more likely to disrupt their work.
  The page does not say how to keep both properties in a large team.
