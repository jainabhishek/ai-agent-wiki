---
title: "Anthropic: Getting the Most Out of Opus 5.6"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Addy Osmani (Anthropic, claude.dev blog)
date: 2026-12-21
source_url: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/
source_path: raw/anthropic-getting-most-out-of-opus-5-6.md
models: [claude-opus-5-6]
as_of: 2026-12-22
tags: [model-specific, anthropic, opus-5-6, claude-code, verification, vision, computer-use]
---

# Anthropic: Getting the Most Out of Opus 5.6

> A user-facing playbook for Claude Opus 5.6, published on launch day. It compares
> Opus 5.6 with Opus 5.5 and Fable 5.2 on the same prompts, and shows how to cap the
> model's extra checking.

## Summary

The post gives no API model ID; the `claude-opus-5-6` scope comes from the docs page
[[anthropic-prompting-claude-opus-5-6]]. Its main advice is to **give the whole
problem with a way to score the result, and leave the method open**. The claimed
gains are in vision, mouse control, open problems with a score, and changed
requirements. The cost is time: Opus 5.6 checks its work more than Opus 5.5, so the
post spends a full section on how to limit checking.

All comparisons are Anthropic's own demos, often with five runs or fewer. The post
discloses some limits: the model had some chess-engine practice in training, and
checks in the circuit board test were corrected after the runs started.

## Key points

### Give the problem and the score
- Give a score, a failing test, or a number to beat. Do not write out the steps.
- State what you will judge, the time limit, and that nobody will answer questions.
- For performance work: say what is slow, how you measure it, and what must stay the
  same. Keep a change only if it is clearly faster and all tests pass.
- With several sources, ask **what does not match up**. The answer also shows
  whether the model read them.
- For a changed requirement: mark the change, say that anything unmarked stays, and
  reuse the same pass list.

### Control the checking
- For small work, cap it in `CLAUDE.md`: run the tests for the change once, the full
  suite once at the end, and no benchmarks or re-runs unless asked. Allow more
  checks for risky changes such as migrations. See [[agent-verification]].
- For work that people will see, ask for a second round with specific instructions,
  and have a **fresh subagent** critique it. Set a limit such as two rounds.
- "Aim for about 60 minutes" sped up long tasks, but a few stopped unfinished.

### Work with other agents
- Opus 5.6 sometimes stops when another agent objects, even if the objection is not
  valid. The post suggests a `CLAUDE.md` line that asks for independent thinking.
- In one case, a team of agents sent another agent **61,435 permission requests in
  one day**.
- Put key rules in `CLAUDE.md`. Do not rely on another agent to relay them. See
  [[agent-orchestration]].

### Which model to start with

| Task | Start with |
|---|---|
| Drawings, screenshots, 3D, or a mouse | Opus 5.6 |
| Open problems with a score to beat | Opus 5.6 |
| Common features and bug fixes | Opus 5.6 at medium |
| Fast back-and-forth | Opus 5.6 or Sonnet 5.6, low effort |
| Leading many agents, or multi-day unattended runs | Fable 5.2 |
| A prompt that already works on Opus 5.5 | Run both; compare time and cost |

### API setup
- The settings match the docs page: 128,000 `max_tokens`, at least 16,000 tokens for
  compaction (64,000 at xhigh or max), and the 1-hour cache for long commands.
- `thinking-token-count-2026-05-13` (beta header) gives a running count of thinking
  tokens, because thinking summaries no longer stream.

## Notable claims & data

- Repair drawings: all 31 checked quantities right in five of five runs.
- Chess engines: 98 wins of 100 against Opus 5.5's engines.
- Circuit board change at max effort: all 70 checks passed in three of five runs, then
  four of five after one feedback round. Opus 5.5 passed in none, either time.
  The authors corrected some checks after the runs started. By the original checks,
  Opus 5.6 passed in two of five after that round, and Opus 5.5 in none.
- 144-piece puzzle by mouse: five of five runs; Opus 5.5 finished none.
- Library slowdown: Opus 5.6 found the biggest cause in 5 of 5 runs, Opus 5.5 in 2 of 5.
- Simulated robot soccer: 126 of 144 games won against Opus 5.5, and 112 of 144
  against Fable 5.2.

## Entities

[[anthropic]], [[claude]], [[claude-code]]

## Concepts

[[agent-verification]], [[agent-orchestration]], [[prompt-tuning-axes]],
[[agent-steering]], [[agent-instructions]], [[tool-placement]]

## Connections

- Replaces [[anthropic-getting-most-out-of-opus-5-5]] for the current model. Same
  author. Both say to define "done" and to delete old prompt rules.
- API companion: [[anthropic-prompting-claude-opus-5-6]].
- Updates the starting points in [[anthropic-which-claude-model-to-build-with]]:
  Opus stays the default, and Fable 5.2 stays the lead for large agent teams.
- `/doctor prompt-audit` also appears in
  [[anthropic-rethinking-claude-code-best-practices]].

## Contradictions / open questions

- **How much to verify.** The post asks for less testing on small changes, and for
  fresh reviewers on visible work. [[anthropic-prompting-claude-sonnet-5-5]] told
  users to stop self-started reviewer subagents. The common rule is that the user
  sets the review level for the risk, not the model.
- **Permission requests.** The 61,435 figure comes from a different post, "Evidence
  from scaling agents at Anthropic", which is not in the wiki. The context (team
  size, model) is not given here.
