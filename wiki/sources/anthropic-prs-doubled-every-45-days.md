---
title: "Anthropic: Our PRs Doubled Every 45 Days"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Mohamed Hegazy (Anthropic)
date: 2026-12-08
source_url: https://claude.dev/blog/our-prs-doubled-every-45-days/
source_path: raw/anthropic-prs-doubled-every-45-days.md
tags: [code-review, approvals, risk-classifier, agent-evals, human-in-the-loop, metrics, claude-code, sdlc]
---

# Anthropic: Our PRs Doubled Every 45 Days

> How Anthropic decides which pull requests need a human: a policy layer, classifiers
> tuned on past outcomes, and a daily loop that checks reverts and incidents.

## Summary

Published 2026-12-08 on the claude.dev blog ("Engineering") by Mohamed Hegazy of
[[anthropic]]. It is the sequel to [[anthropic-solving-code-review]]. It covers the
Claude Code CLI and the web, desktop, and mobile apps for Claude. PRs there doubled roughly
every 45 days, so a process with a human on every change could not keep up. The post
names no model. The author's claim is that an AI reviewer alone does not help while a
person must still approve each change. The approval policy must also change, and
outcomes must show that the change is safe.

By early November, 96% of changes went in with one human or fewer (the author counts as
one), and about a third had no human review. From June to October, reverts per 1,000
changes fell from 4.9 to 1.6, while landed changes rose more than sevenfold.

## Key points

### The approval layer
- **Claude Approvals** (beta) is a deterministic system. It runs a set of checks on each
  change and defines who must approve: a person, code review, or another signal.
- Policies apply to the kind of change, not only to the file. Classifiers detect the kind.
- Approval survives later pushes unless the PR's intent or shape changes enough. A
  reviewer can approve with comments and trust the follow-up to land.

### The eval set: outcomes, not review comments
- Review comments were subjective, inconsistent, and not exhaustive. The team used 12
  months of incidents, public issues, reverts, fix-forwards, and failed canary
  promotions.
- By the end of September, Code Review caught close to 80% of the real incidents in this
  eval.

### Deciding what needs a human
- The first design, a multi-vector decision tree, had fine recall and poor precision. It
  flagged too many safe changes.
- The simpler design worked best: describe the product, its risks, and where a fix is
  costly, then have a classifier ask the model whether a change needs more human input.
- The classifier was tuned on past PRs with a held-out set, then replayed on the past
  year's PRs before production.
- Billing, user data, security, login, credentials, and some compliance paths keep human
  approval.
- A change that is riskier than expected often points to a design problem. The team is
  shrinking the CLI startup path, because a crash there happens before auto-update runs.
- People kept asking for reviews after the policy allowed zero. Trust took time.

### The outer loop
- The team reviews reliability, incidents, bugs, and reverts daily and updates the
  classifiers. Eval baselines signal problems.

### Policies per team
- One risk classification for all products was either too strict or too loose. A default
  policy now covers most code, and teams override parts with nested policy files.
- Teams built custom classifiers for risk, architecture invariants, decisions that need a
  human, and incident "break glass" changes.

### From approval to merge
- **PR Steward** (beta) fixes conflicts and failed tests. It is designed not to approve or
  merge. If main is broken, it waits for the fix and then updates the other branches.

## Entities

[[anthropic]], [[claude-code]], [[claude]]

## Concepts

[[guardrails]], [[agent-evals]], [[agent-verification]], [[human-agent-teams]],
[[agent-steering]]

## Notable claims & data

- Merged changes per week grew more than 12x in 23 weeks (June 1 to November 15, 2026).
- claude.ai web medians, about three months ago to early November: waiting for approval 5
  to 2 hours; landing to production 11 to 4 hours; first push to production 21 to 8 hours.
- Availability over three months: chat API 99.76% to 99.988%; Claude Code API 99.82% to
  99.985%. The author credits many teams.
- Cited: a Harvard study of 655 firms found more PRs and longer time to approval; 79% of
  the firms already used AI code review.
- **Limits of the data.** Fix-forwards are not counted as reverts. The human-count chart
  stops before a move of changes to another code host, which Approvals does not cover. All
  figures are self-reported.
- **Different revert figures.** [[anthropic-solving-code-review]] reports that, for Claude
  Code, merged PRs more than doubled and the reverted share fell by more than 40% from
  June to September. This post covers more repos. Its chart label shows 13,362 changes at
  4.9 in June and 58,235 at 1.6 in September.

## Connections

- [[anthropic-work-after-you-open-a-pr]] is the setup guide for the same three products.
  [[anthropic-path-to-ai-native-sdlc]] cites this post for its risk step.
- Observe mode and reviewer grading are in [[anthropic-claude-code-team-verification]].
- The security paths and human sampling are in [[anthropic-securing-ai-native-sdlc]].
- Monorepo-wide growth and the review tool Antique are in
  [[anthropic-eng-redesigning-source-control]].
- CI load from the same growth is in [[anthropic-agentic-coding-ci-test-impact]].

## Contradictions / open questions

- **How long an approval lasts.** [[anthropic-solving-code-review]] (2026-10-15) says an
  approval covers one commit and advises dismissing approvals on new commits. This post
  says Claude Approvals keeps an approval until intent or shape changes. The later post
  describes a newer policy; it does not mention the earlier rule.
- **Zero-human merges and circuit breakers.** The October post says no circuit breaker yet
  tightens approval when reverts rise, and that engineers want one before more zero-human
  merges. Here about a third of changes have no human review. The post describes a monitor
  and daily review, but not an automatic breaker.
- **Review comments as eval data.** This post rejects them. [[anthropic-path-to-ai-native-sdlc]]
  still lists review comments that found real problems as a source. The difference may be
  the word "real": confirmed comments, not all comments.
- **Share of incidents caught.** [[anthropic-securing-ai-native-sdlc]] (July) says about a
  third of the bugs behind past claude.ai incidents would have been caught. This post says
  close to 80% on its own eval by the end of September. The sets differ, so this is not a
  measured improvement.
