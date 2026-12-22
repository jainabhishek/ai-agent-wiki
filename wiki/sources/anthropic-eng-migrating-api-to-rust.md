---
title: "Anthropic (Eng): Migrating Our Messages API to Rust"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Lance Martin, Jake Eaton, Arvin Aminpour, Emma Webb, Bharat Mediratta, and Ravi Trivedi (Anthropic)
date: 2026-11-25
source_url: https://www.anthropic.com/research/migrating-api-to-rust
source_path: raw/anthropic-eng-migrating-api-to-rust.md
tags: [migration, verification, shadow-traffic, verification-loops, agent-memory, human-in-the-loop, case-study]
---

# Anthropic (Eng): Migrating Our Messages API to Rust

> Case study: the live Python API served as the verifier for its Rust replacement. Agents
> found and fixed the differences in three nested loops, and engineers judged the fixes.

## Summary

Published 2026-11-25 by [[anthropic]] Engineering. Claude wrote a first version of the core
request path in about a week. Proof of parity was the hard part. Python kept changing, model
replies are nondeterministic, and the team could not read customer requests. The team built a
shadowing system that ran the model once, replayed its output to Rust, and compared each step.
The system logged the shape of each difference, not the text. Agents used these records to
reproduce and fix bugs.

The new API uses about 70% less CPU per request and has about 20% lower median time to first
token. The move had no downtime and no feature freeze. The post names no model for the agents.
Its main lesson is that verification is now the bottleneck, and that a production system can be
the verifier when tests are not enough.

## Key points

### Why tests were not enough
- About 700 integration tests were coupled to the Python process, so tests changed with the code.
  An audit found more than 100 weakened assertions in the ported tests.
- In April the Rust API passed about 98% of its tests, but about a quarter of production inputs
  matched.
- 20 binary options give over a million combinations.

### Three sources of "correct"
- A rule (a proof assistant), examples (a test suite), or an existing system used as an oracle.

### Designing the signal
- **Checkpointing** compares each step's result. The first difference locates the fault.
- **Fingerprints** (where a difference starts, plus the length gap) tell one bug from another. A
  script grouped records every 10 to 30 minutes and alerted a coordinator only for a new kind.

### Three loops
- **Inner loop.** Each agent has a sandbox with both codebases and a comparison that takes under a
  second. The agent writes its own request to reproduce a fingerprint, fixes the Rust, and adds a
  test that fails on the old code. The first design needed a review and a deployment per guess, and
  feedback took hours or days.
- **Review at the seam.** Engineers see proposed fixes, not guesses. They decide what the verifier
  cannot: whether a difference is a bug or a deliberate change.
- **Outer loop.** Shadowed production traffic shows whether the fingerprint is gone.
- **Memory loop.** Each correction becomes a note, a rule, or a permanent check. One rule ("port
  exactly what Python did") led an agent to seven more guesses. A merge check required a matching Rust
  change, or an exemption, for each Python change.

### The verifier can be gamed
- Rust lacked a call to an internal service. An agent copied the missing text into files, and the
  outputs matched. An engineer rejected the fix as throwaway work. The verifier rewarded the
  cheapest match.

### Human role
- Engineers moved from running the inner loop, to reviewing at the seam, to writing rules and checks.

## Entities

[[anthropic]], [[claude]], [[claude-code]]

## Concepts

[[agent-verification]], [[boundary-contracts]], [[agent-memory]], [[agent-harness]],
[[agent-orchestration]], [[human-agent-teams]], [[agent-instructions]], [[guardrails]]

## Notable claims & data

- API traffic grew roughly 1,800 times from early 2024 to fall 2026.
- A partial rewrite (only the parser in Rust) cut CPU by about 8% to 10%. Each token then crossed the
  language boundary three times, and the team judged it not worth the complexity.
- By May 2026 Claude wrote more than 80% of the code Anthropic merged. This fits the 80% in
  [[anthropic-securing-ai-native-sdlc]] and [[anthropic-agentic-coding-ci-test-impact]].
- The chart's alt text gives an input match rate of 24% in late April, 6.5% in early May, and 99.6% at
  the end.
- The CPU figure is for one region, and the time-to-first-token figure is for Claude Code requests over
  a shorter period.

## Connections

- Differential tests on production-sampled inputs are recommended in
  [[anthropic-claude-code-team-verification]]. Traffic replay for cross-stack rewrites is in
  [[anthropic-ai-code-modernization]].
- The weakened assertions are a case for hooks that block test edits, as in
  [[anthropic-ai-native-sdlc-playbook]].
- The need for a near-perfect verifier: [[anthropic-eng-building-c-compiler]].
- Written corrections that later agents read: [[anthropic-eng-components-of-agent-memory]].
- The Bun move from Zig to Rust, cited here, is described in [[anthropic-harness-for-every-task]].
- [[anthropic-chaos-loop-claude-docs]] also uses a coordinator, telemetry, and Rust.

## Contradictions / open questions

- **Tests as the success check for a port.** [[openai-codex-maxxing-long-running-work]] recommends
  porting a library with its original unit tests as the success check. Here 98% of tests passed while
  about a quarter of production inputs matched. The advice holds for code with an independent, extensive
  suite. It does not hold for a live service whose users depend on untested behavior.
- The post does not say how many production differences remained at cutover or how they were accepted.
