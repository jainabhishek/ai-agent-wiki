---
title: "OpenAI: Check an agent's work with outcomes (Agents API)"
type: source
created: 2026-12-22
updated: 2026-12-22
author: OpenAI (API documentation)
date: accessed 2026-12-22 (feature dated 2026-12-14)
source_url: https://developers.openai.com/api/docs/guides/agents-api/sessions/outcomes
source_path: raw/openai-agents-api-outcomes.md
tags: [openai, agents-api, verification, evaluator, evaluator-optimizer, long-running-agents]
---

# OpenAI: Check an agent's work with outcomes (Agents API)

> The Agents API guide to a hosted evaluator loop: a separate evaluator checks each
> finished turn against your criteria and sends the agent back to revise.

## Summary

An **outcome** states what success means for a session. When the main agent finishes
a turn, a separate evaluator checks the work. If the work falls short, the evaluator
returns feedback and the agent revises without a new user message. The loop ends on
a pass or at a limit. OpenAI's changelog dates the feature 2026-12-14, in public
beta.

The guide recommends outcomes for checks that need judgment. A test can check what a
script prints. An evaluator can also look at how the script gets there. The example
rejects a script that prints π from `math.pi` and does not compute it.

The samples use `gpt-6-astra`. The guide states no model limit, so this page has no
`models:` field.

## Key points

### Setup
- Send `agent.session.input.set_outcome` when you create the session. The fields are
  `outcome.model`, `outcome.input`, and `max_iterations`.
- The evaluator can read files in the shared workspace. It **cannot see the agent's
  conversation**. Put the facts to check in `outcome.input`, or point to files.
- `max_iterations` runs from `1` to `10` and counts evaluations, the first one
  included. `1` gives feedback only. `2` allows one revision.

### Verdict
- The verdict arrives after the turn ends, in
  `agent.session.outcome.evaluation.completed`. So keep reading the stream after
  `agent.session.turn.completed`.
- `pass`: fetch the file version that belongs to the turn that passed.
- `needs_revision` with checks left: the agent revises by itself. A new message can
  interrupt the evaluation.
- `needs_revision` on the last check: the agent stops. The work has not passed, so
  read the feedback before you use it.
- A `failed` or `interrupted` evaluation gives **no verdict**. Do not read it as a
  pass.
- After a dropped stream, find the evaluation by turn ID. All attempts share one
  outcome ID. Read `verdict` only when `status` is `completed`.

### Session reuse
- A session has one active outcome. A `pass` does not remove it. Later turns use up
  `remaining_iterations`.
- Send `agent.session.input.clear_outcome` before an unrelated task. A new
  `set_outcome` changes the outcome ID and restarts the limit.
- Both actions interrupt an evaluation that is still pending, but not the agent's
  current turn.

## Entities

[[openai]], [[openai-agents-api]]

## Concepts

[[agent-verification]], [[workflow-patterns]], [[agent-harness]],
[[agent-evals]], [[guardrails]]

## Notable claims & data

- The guide reports no success-rate or cost figures.
- The guide separates outcomes, which check finished work, from Automatic review,
  which checks actions before they run.

## Connections

- [[claude-managed-agents]] also grades rubric outcomes with a separate grader agent
  (see [[anthropic-verification-loops-with-skills]]). Both vendors now host this
  loop.
- This is the evaluator-optimizer pattern in [[workflow-patterns]], and the
  generator-verifier in [[anthropic-multi-agent-coordination-patterns]], with a
  built-in iteration cap.
- An evaluator that cannot see the conversation matches the advice to
  isolate the verifier in [[anthropic-building-multi-agent-systems]].
- [[anthropic-eng-harness-design-long-running-apps]] gives the reason for a separate
  evaluator: agents praise their own work.

## Contradictions / open questions

- [[anthropic-multi-agent-coordination-patterns]] asks for a fallback when a loop
  reaches its cap. This guide only says to review the feedback, so the application
  must supply the fallback.
- [[anthropic-llms-secure-source-code]] runs its verifier with no shared filesystem.
  Here the evaluator reads the agent's own workspace, so files that the agent wrote
  can influence it. The guide does not discuss this risk.
- The guide does not say how evaluator tokens are billed.
