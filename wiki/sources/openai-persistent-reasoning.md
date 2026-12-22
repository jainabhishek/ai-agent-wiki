---
title: "OpenAI: Persistent reasoning (GPT-6.3 Astra)"
type: source
created: 2026-12-22
updated: 2026-12-22
author: OpenAI (API documentation)
date: accessed 2026-12-22 (feature dated 2026-12-11)
source_url: https://developers.openai.com/api/docs/guides/persistent-reasoning
source_path: raw/openai-persistent-reasoning.md
models: [gpt-6.3-astra]
as_of: 2026-12-22
tags: [openai, responses-api, reasoning, deadlines, long-running-agents, model-specific]
---

# OpenAI: Persistent reasoning (GPT-6.3 Astra)

> The Responses API guide to a mode that gives GPT-6.3 Astra up to 24 hours on one
> task, with a deadline that the API tracks and the model can check.

## Summary

Persistent reasoning replaces a fixed effort level with a deadline. The model manages
its own time over repeated attempts and checks. It can work for up to 24 hours. The
guide recommends the mode for tasks where the model can evaluate its own progress:
refining a design, resolving schedule conflicts, or testing a solution against each
constraint.

The mode is in beta, and the API may change. OpenAI's changelog dates it 2026-12-11.
The guide names only GPT-6.3 Astra.

## Key points

### Request
- Set `reasoning.experimental.persistent.deadline` to `"24h"`, "the only supported
  value". Add the hosted `clock` tool. Leave reasoning effort unset, because one
  request cannot use both.
- Example uses are code migrations, game development, and watching long-running jobs.
- Token use and cost can rise. Compare the mode with an effort setting before you
  use it at scale.

### What the deadline counts
- Queue time in background mode counts. Time spent waiting for tools also counts.
- The API returns the UTC cutoff in a `reasoning_deadline` item, and the current time
  in `current_time_reminder` items. The application does not answer `clock_call`
  items.

| Event | Effect on the deadline |
|---|---|
| New user turn after the final answer | renews for 24 hours |
| `configuration_update` with the persistent setting | renews for 24 hours |
| Tool result or instructions during the turn | no change |
| Resume after compaction | no change, although `reason` shows `activated` again |

- A mid-turn steering message does not extend the deadline.
- If time runs out before the next step, `status` is `incomplete`, and the reason is
  `reasoning_deadline_exceeded`.
- A tool result returned after the cutoff gets HTTP 400. To continue, send the result
  and then a `configuration_update` item in the same `input`.

### State and recovery
- Each continuation repeats the original `reasoning` settings and tools.
- With `store: false`, replay every output item in order, including timing items and
  encrypted reasoning.
- Access tokens for remote MCP servers go in every request. A deadline does not
  extend a token's life.
- Before a function changes an external system, check that the approval covers the
  current arguments. Record the operation and its `call_id` in durable storage first.
  Save the result after.
- After a crash, reuse the saved result. If the function may have succeeded and
  nothing was saved, check the external system before a retry.

### Not supported
- The Conversations API, the `truncation` parameter, and multi-agent in the Responses
  API.

## Entities

[[openai]]

## Concepts

[[prompt-tuning-axes]], [[agent-harness]], [[context-engineering]],
[[agent-steering]], [[agent-verification]], [[guardrails]],
[[model-context-protocol]]

## Notable claims & data

- The guide says that the mode goes beyond what the model would typically spend at
  `max` effort. It gives no benchmark or cost figures.

## Connections

- [[openai-time-awareness-async-input-agents]] built the same idea by hand: the
  application added the time before each Responses request and enforced the deadline.
  Here the API supplies the clock and the cutoff. The cutoff is fixed at 24 hours, so
  a 12-minute deadline still needs the manual design.
- [[anthropic-prompting-claude-opus-5-5]] uses an advisory elapsed-time line in the
  prompt. OpenAI's version is a limit that the API enforces.
- [[anthropic-building-effective-agent-automations]] records an action only after it
  confirms the effect. This guide also records the intent before the function runs, so
  that a crash between the two leaves a trace.
- [[openai-async-tool-calling]] covers late tool results without a deadline.

## Contradictions / open questions

- [[openai-prompting-gpt-6-2]] covers GPT-6.2 Astra and Sol, and describes depth control
  through effort levels. On GPT-6.3 Astra, a deadline is a second option that excludes
  a fixed effort.
- [[openai-run-long-horizon-tasks-codex]] reports a run of about 25 hours, which is
  longer than one 24-hour window. A run of that length needs a renewal here.
- The guide does not say how the model decides to stop before the deadline.
