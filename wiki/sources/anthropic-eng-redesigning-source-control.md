---
title: "Anthropic (Eng): Redesigning Source Control at Anthropic"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Nick G. and the source control team (Anthropic)
date: 2026-10-13
source_url: https://www.anthropic.com/research/redesigning-source-control
source_path: raw/anthropic-eng-redesigning-source-control.md
tags: [source-control, monorepo, infrastructure, agent-scale, ci, monitoring-agents, case-study]
---

# Anthropic (Eng): Redesigning Source Control at Anthropic

> Case study: agent-written code outgrew git at Anthropic, so a team of seven built Scion, a
> server-centered version control system, and moved the monorepo to it in five months.

## Summary

Published 2026-10-13 by [[anthropic]] Engineering and updated October 15 to credit earlier
projects. The thesis is that the bottleneck has moved from writing code to source control, builds,
and CI, which were built for human scale. Merged changes rose from around 2,500 per day in May
2026 to over 30,000 per day as of September. Git assumes offline clients with a full copy. Agents
and CI jobs are always online and need only part of the repo. Scion moves history, blame, merges,
and commits to the server and exposes them as an API.

The authors say Scion is not a general replacement for git. It fits only enormous monorepos. They
expect other organizations to meet the same pressure within six to 12 months.

## Key points

### Design principles for agent-scale source control
- Clients are always online and fetch data when needed.
- The server does the heavy work; the client keeps a bounded cache.
- Every query is an API, so many jobs need no checkout.
- Every part scales horizontally. No full copy of the repo exists.
- Commits are cheap and lock-free. Branches and tags are discouraged.
- The working copy is optional and sparse.

### Mechanism
- A changeset lists changed files relative to its first parent and points to content-addressed blobs.
  Blame, path history, and graph indexes are derived data, computed eagerly or on demand.
- Immutable objects make each server a cache. Requests go from client to node daemon, to regional
  cache, to server. The tiers are strict so that one regional failure cannot overwhelm the servers.

### Lessons on working with agents
- **Engineers supply design judgment.** They often tell Claude "no." Agents break core constraints to
  satisfy a bad pattern. Example: several systems read the commit log linearly to learn when a change
  merged, instead of asking the review tool.
- **Adversarial review can over-engineer.** One review distrusted another internal service, and Claude
  added excessive validation. Engineers had to steer it.
- **Humans review intent.** Team members still review every change request, but not every line.
- **"Superfan" agents.** One Claude Tag session per component watches its telemetry and logs in its own
  Slack channel. These agents find subtle issues that alerts miss. The alerts stay in place.
- **Heavy simulation.** Claude's writing speed paid for hermetic simulations of every non-trivial
  infrastructure interaction the team had met, plus fuzzing.
- **Merge queue and CI are open problems.** Thousands of changes can merge while tests run. The team
  could not reproduce a global lock on the merge queue. It invested in post-merge and pre-deploy tests,
  and Claude usually fixes the conflicts.

## Entities

[[anthropic]], [[claude]], [[claude-code]]

## Concepts

[[agent-harness]], [[human-agent-teams]], [[agent-verification]], [[guardrails]],
[[agent-design-principles]], [[agent-orchestration]]

## Notable claims & data

- Load: about 25 million CI checkouts per day; main history almost 100 GB; compressed working copy over
  25 GB.
- Results: each cache tier hits over 99%; footprint 200x smaller than the git mirrors in CPU and memory;
  checkouts two orders of magnitude faster; 25% CPU capacity gain in CI.
- An early internal snapshot of Claude Mythos Preview rewrote a largely handwritten ingestion pipeline
  with no further instructions: 20x less memory and 4x faster.
- The team's own code review tool, Antique, separates comment-only changes from sensitive logic changes.
- All figures are self-reported.

## Connections

- The 2,500 and 30,000 figures also appear in [[anthropic-solving-code-review]].
- CI test selection failed under the same growth: [[anthropic-agentic-coding-ci-test-impact]].
- A Claude Tag session that watches one service also appears there and in [[anthropic-ai-ci-cd-on-call]].
- Git as the coordination layer for agents: [[anthropic-eng-building-c-compiler]],
  [[anthropic-scaling-multi-agent-teams-fable-5-2]], [[cursor-agent-swarm-model-economics]].
- Approval by kind of change: [[anthropic-prs-doubled-every-45-days]].

## Contradictions / open questions

- **Merge queues.** This post says a proper merge queue "doesn't make much sense at agent scale."
  [[anthropic-solving-code-review]], published two days later, lists a merge queue that reruns checks on
  the latest main as a core layer. The repos differ: this post covers the monorepo, and that post covers
  Claude Code's own repo. This post also mentions an "Antique merge queue," so the monorepo has some
  queue. It does not describe its guarantees.
- **Adversarial review.** [[anthropic-securing-ai-native-sdlc]] and [[agent-verification]] present
  adversarial reviewers as a gain. This post agrees but adds a cost: over-engineering for hypothetical
  concerns.
