---
title: "Anthropic: The Path to an AI-Native SDLC — Where and How to Start"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Louis Claxton, Reshmi Krishna, and Bernard Park (Anthropic)
date: 2026-12-17
source_url: https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start
source_path: raw/anthropic-path-to-ai-native-sdlc.md
tags: [sdlc, adoption, bottleneck, maturity-model, risk-tiers, agent-evals, shadow-mode, enterprise, claude-code]
---

# Anthropic: The Path to an AI-Native SDLC — Where and How to Start

> An adoption guide: meet six prerequisites, agree on one speed and one quality target, find the
> stage where work waits longest, and fix it with one team.

## Summary

Published 2026-12-17 on claude.com by Louis Claxton, Reshmi Krishna, and Bernard Park of
[[anthropic]]. It is the companion to [[anthropic-ai-native-sdlc-playbook]]. The playbook describes
the end state; this article describes how to begin. The post names no model. Its rule is to change one
stage at a time. Faster coding alone moves the queue to code review and release evidence. After one
bottleneck is fixed, a new one appears.

## Key points

### Prerequisites
- One team uses [[claude-code]] on real work weekly.
- Agents can read the code and ticket systems. The repo has a corrected map and a short `CLAUDE.md`.
- Sessions export telemetry.
- Limits on agent reach come before more autonomy.
- Tests and build run with one command. If tests take more than about two minutes, find a faster subset.
- A directly responsible individual owns the rollout, and a senior leader sponsors it.

### Step 1: targets
- Pick one speed number and one quality number. Example: median ticket-to-deploy from 20 to 15 days in
  30 days, with no rise in the regression rate.
- Sort recent changes into exploration, routine, and critical. Add guardrails and AI review before you
  reduce approvals.
- Build a small eval set from incidents, reverts, fix-forwards, missed bugs, and useful review
  comments. Corrections in saved transcripts make good cases. `/eval-builder` (beta) helps.

### Step 2: the bottleneck
- Measure one to three months of waiting time per stage. Pick the longest wait that has a willing owner.
- Place the stage on a maturity scale: at **Crawl**, people prompt; at **Walk**, they
  approve; at **Run**, they set limits or policies.

| Stage | Walk | Run |
|---|---|---|
| Plan | Claude drafts `intent.md` with a governed skill | the intent definition ships as a plugin |
| Design | an accepted `intent.md` triggers `spec.md` | for Claude Code: more prototypes, fewer design docs |
| Build | auto mode from `spec.md` | several isolated sessions, clear definition of done |
| Test | `CLAUDE.md` requires build, tests, and lint | `/code-review` and `/verify` before the PR; evals for setup changes |
| Deploy | Claude reviews every PR; `/ship` opens the PR; a code owner approves; a hook blocks deploy commands until a release manager approves | test impact analysis, PR Steward (beta), Claude Approvals (beta) |
| Maintain | a metric breach starts Claude read-only | Claude opens a PR or a pre-approved runbook |

### Step 3: the fix
- Prompt each step by hand, then automate what works. Write a policy as a skill first. Use a hook for a
  rule with no exceptions.
- Run a new agent in shadow mode. Compare it with the team's decisions. Rerun the evals when a rule, a
  skill, or the model changes.
- Expand when the speed target is met and reverts stay flat. Keep one standard for intent format, review
  policy, and approval gates.

## Entities

[[anthropic]], [[claude-code]], [[claude]]

## Concepts

[[human-agent-teams]], [[guardrails]], [[agent-evals]], [[agent-verification]], [[agent-steering]],
[[agent-skills]], [[workflow-patterns]], [[agent-instructions]]

## Notable claims & data

- Stripe gave 1,370 engineers Claude Code with a zero-configuration setup.
- The sandbox cut permission prompts by 84% internally, as in
  [[anthropic-eng-claude-code-sandboxing]].
- Claude Ship needs GitHub and a Claude Team or Enterprise plan. It is not available with
  customer-managed encryption keys, the HIPAA configuration, or Zero Data Retention (as of 2026-12-17).
- Claude Code, June to September: merged PRs more than doubled, and the reverted share fell by more than
  40%. The figure repeats [[anthropic-solving-code-review]].
- Anthropic's Deputy CISO finds test and CI the most painful next bottleneck.
- PR counts are an imperfect metric. Salesforce and Stanford built an "effective output" metric from each
  commit's quality, complexity, and effort.

## Connections

- The risk step cites [[anthropic-prs-doubled-every-45-days]]. The deploy tools are explained in
  [[anthropic-work-after-you-open-a-pr]].
- Shadow mode and self-approved low-risk security reviews also appear in
  [[anthropic-securing-ai-native-sdlc]]. Prototypes over design docs also appear in
  [[anthropic-running-ai-native-engineering-org]].
- Test impact analysis: [[anthropic-agentic-coding-ci-test-impact]]. Large repos:
  [[anthropic-claude-code-large-codebases]]. Old codebases: [[anthropic-ai-code-modernization]].
- Block keeps merges to main and production deploys with people; see
  [[anthropic-block-orchestrates-fable]].

## Contradictions / open questions

- **Where reviews hurt most.** This article says faster coding backs up at code review and release
  evidence, but its Deputy CISO names test and CI. The article's answer is to measure your own waits.
- **Human approval at the Run stage.** The Walk stage keeps a code owner on every PR.
  [[anthropic-prs-doubled-every-45-days]] reports about a third of changes with no human review. The
  article allows both and says fewer approvals should be the stated goal.
- **Hook against `/ship`.** The Walk row pairs `/ship` with a hook on Claude's Bash deploy commands.
  [[anthropic-work-after-you-open-a-pr]] says a repo-level Bash `PreToolUse` hook stops the `/ship`
  watch.
- **Standing verification instructions.** The Test row puts them in `CLAUDE.md`.
  [[anthropic-unhobbling-agent-harnesses]] advises against redundant ones.
