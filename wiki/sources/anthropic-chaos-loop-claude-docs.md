---
title: "Anthropic: Using a Chaos Loop to Harden the Claude Docs Launch"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Vivek Nair (Anthropic)
date: 2026-11-17
source_url: https://claude.dev/blog/chaos-loop-claude-docs-launch/
source_path: raw/anthropic-chaos-loop-claude-docs.md
tags: [long-running-agents, reliability, load-testing, observability, subagents, human-in-the-loop, cost, case-study]
---

# Anthropic: Using a Chaos Loop to Harden the Claude Docs Launch

> Case study: for about two weeks, Claude load-tested and broke a staging service on
> purpose, read the telemetry, and shipped fixes. A person approved only the changes that
> were hard to undo.

## Summary

Published 2026-11-17 on the claude.dev blog ("Engineering") by Vivek Nair of
[[anthropic]]. Claude Docs launched on September 16, 2026. Three weeks earlier it was a
single-node proof of concept. By September 22 it held over 4.6 million docs. The
service returned 60 server errors in 2 billion requests on about 50 pods, with no rollback.

The author credits two decisions. The first is the chaos loop. The second is a service that is
legible to Claude, so that each measured number traces to code the team wrote. The model was
an internal research model that the post calls roughly comparable to Claude Fable 5.2. This
page has no `models:` field, because the results are not for a released model.

## Key points

### The loop
- One [[claude-code]] session coordinated: pick a scenario, run the harness, read telemetry,
  propose a fix, ship to staging, repeat. Sub-agents did most of the work: about 11 at a time
  in the busiest week, 30 at the peak.
- Load was over a million synthetic docs a day. Scenarios included 10M new docs in one day,
  22,000 connections reconnecting at once, a server killed mid-load, and a stalled database.
- **Approval by reversibility.** Claude shipped easy-to-undo changes to staging. For schema, key
  layout, and storage changes it stopped, gave options and a recommendation, and waited.
- **Two invariants:** docs open almost instantly, and an acknowledged edit is never lost.
- The coordinator asked other teams' agents, through Slack, about known scaling pitfalls.

### Legibility
- **Claude adds its own telemetry.** Each iteration it added the signals it found missing.
- **A wrong fix was dropped on evidence.** One doc used about 3 GB. The first fix shrank a cache;
  the next run showed the memory was elsewhere. After about three days the doc peaked around 180
  MB, and the launch estimate fell from more than 500 pods to about 50.
- **Choose a stack that Claude can measure.** The team used Rust, few dependencies, and vendored
  code, to avoid noise from garbage collection. They did not test this choice against Go.

### Launch week
- Seven of the ten rehearsed scenarios happened in production. The fixes were already behind
  runtime flags.

### Advice for smaller teams
- Give Claude telemetry access, a load script at ten times real traffic that also breaks things,
  written invariants, and a stop rule for anything hard to undo. A single agent also works.

## Entities

[[anthropic]], [[claude-code]], [[claude]]

## Concepts

[[agent-harness]], [[agent-verification]], [[agent-orchestration]], [[guardrails]],
[[human-agent-teams]], [[multi-agent-economics]], [[boundary-contracts]]

## Notable claims & data

- **Cost:** inference cost roughly $125,000 (end of August to launch day), at Claude Fable
  5.2's list price. The author guesses the work once took a team about six months, and thinks half
  the spend would now suffice.
- **Small-stack estimate:** $3,000 to $10,000 for a two-week push. The author has not run it.
- Production was rolled 629 times in September with no rollback.
- The loop started on September 4 and launch was September 16. The post calls this about two weeks.

## Connections

- Instrumenting services so that Claude can hill-climb: [[anthropic-agentic-coding-ci-test-impact]].
  Making the application legible to agents: [[openai-harness-engineering]].
- A coordinator with workers and a person at the hard decisions also appears in
  [[anthropic-eng-migrating-api-to-rust]], which moved another Anthropic service to Rust.
- Self-written telemetry extends the runnable check in [[agent-verification]].

## Contradictions / open questions

- **Do prompt-level invariants survive long runs?** This post says the model held all invariants
  across many compactions with no repeats. [[anthropic-outtake-cyber-investigator]] (2026-07-22) says
  prompt rules are eventually ignored in long runs, so invariants belong in the harness.
  [[anthropic-harness-for-every-task]] names goal drift after compaction as a failure mode. The post
  attributes the change to newer models. It also had a second layer: tests checked the edit invariant.
- **Cost basis.** The price is for Fable 5.2, but the model was an internal one. The token count is
  not given.
