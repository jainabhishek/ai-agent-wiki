---
title: "Anthropic: A Practical Guide to Shipping with Claude Code"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Addy Osmani (Anthropic)
date: 2026-11-24
source_url: https://claude.dev/blog/the-work-after-you-open-a-pr/
source_path: raw/anthropic-work-after-you-open-a-pr.md
tags: [claude-code, code-review, approvals, pull-requests, guardrails, skills, observe-mode, sdlc]
---

# Anthropic: A Practical Guide to Shipping with Claude Code

> The setup guide for Claude Ship: local commands that look after your own pull requests,
> repo files that carry team rules, and an approval policy that starts in observe mode.

## Summary

Published 2026-11-24 on the claude.dev blog ("Playbooks") by Addy Osmani of
[[anthropic]]. The URL slug is `the-work-after-you-open-a-pr`. The post names no model.
It is for a developer or tech lead on GitHub without admin rights. **Claude Ship** is
three agents: Code Review (generally available), PR Steward (beta), and Claude Approvals
(beta). The guide moves from one person's PRs, to rules in the repo, to a team policy.

## Key points

### Local commands

| Command | What it does |
|---|---|
| `/code-review` | Reviews branch commits and uncommitted changes for correctness bugs. Effort runs from low to max; `ultra` runs in the cloud and can be billed separately. |
| `/ship` | Commits, pushes, opens the PR, reviews it, fixes findings it judges valid, and watches the PR for up to seven days. |
| `/steward` | Runs only the watch on a PR that you opened. |

- `/ship` commits as `git add -A` would. It does not commit files that look like secrets or
  rule files (`CLAUDE.md`, `REVIEW.md`, `.claude/`, `.github/`).
- The watch runs as you, on your machine and quota. It pushes at most 3 times per issue and
  then reports. Redesigns and unresolved security issues go to the author.

### Limits and gaps of the watch
- The watch merges the base branch and runs tests. Anyone who can land on the base branch can
  run commands on your machine. Use it only where you trust all of them.
- Claude Code blocks direct merges and force-pushes in unattended turns. A message typed during
  a turn lifts the limits for that turn. With auto-merge on, a watch fix can let GitHub merge.
- Git hooks do not apply to the watch's commits and pushes. Put required checks in CI and
  branch rules.
- A `PreToolUse` or `PermissionRequest` hook on Bash in the repo's `.claude/settings.json`
  prevents the watch.

### Where a repeated correction goes

| What repeats | File | Read by |
|---|---|---|
| Code convention | `CLAUDE.md` | Claude Code, local `/code-review`, Code Review, PR Steward |
| Review rule | `REVIEW.md` | Code Review, PR Steward; not local `/code-review` |
| Start and test the app | `.claude/skills/verify/SKILL.md` | Claude Code |
| PR upkeep | `.claude/skills/steward/SKILL.md` | `/ship`, `/steward`, PR Steward |

- A pattern must repeat on at least 2 PRs before it becomes a rule, and a person approves the
  rule. Delete old rules.

### Approval policy
- The policy file is `.claude/approvals.yml` on the default branch. A rule has paths, a
  verdict, and `seats` (the number of approving people; the author can take one). The
  strictest matching rule wins.
- Start with `mode: observe`. After a week or two, compare its decisions with the reviewers'.
  First fix the cases where it would approve and reviewers asked for changes.
- An override can lower the requirement when Code Review passes. Text in a PR can sway that
  review. Paths such as auth, billing, and CI need a rule without an override.
- Claude's approvals count as real GitHub approvals. Read the policy and the branch rules
  together. With auto-merge, a PR can merge with no human action.
- Policies that name Code Review can start billed reviews, even in observe mode.
- Then remove observe mode, and have an admin make the check required.

## Entities

[[anthropic]], [[claude-code]], [[claude]]

## Concepts

[[guardrails]], [[agent-steering]], [[agent-skills]], [[agent-verification]],
[[human-agent-teams]], [[prompt-injection]], [[agent-instructions]]

## Notable claims & data

- Product limits are dated to 2026-11-24: a seven-day watch, 3 pushes per issue, one watch per
  session, and no watch on Windows.
- PR Steward acts on comments, so comments can fool it. The post limits it to repositories with
  trusted collaborators.
- On the Claude Code team, responsibility for a change stays with whoever called the agent.

## Connections

- Practical companion to [[anthropic-solving-code-review]] and
  [[anthropic-claude-code-team-verification]]: the same `verify` skill, three-round cap,
  two-PR rule bar, and observe mode.
- [[anthropic-prs-doubled-every-45-days]] explains how Anthropic built and tuned Claude
  Approvals. [[anthropic-path-to-ai-native-sdlc]] places these tools in a maturity model.
- Hook mechanics: [[anthropic-configure-hooks]]. Verification skills:
  [[anthropic-verification-loops-with-skills]].

## Contradictions / open questions

- **Agent approval in a human slot.** [[anthropic-solving-code-review]] says an agent's approval
  never counts as a person's and advises against a bot approval in a human slot. This guide
  warns that Claude's approval can satisfy a GitHub ruleset that needs one approval. The team
  norm does not hold by default; the branch rules must enforce it.
- **Bash hooks block the watch.** [[anthropic-path-to-ai-native-sdlc]] recommends `/ship` and a
  hook that blocks Claude's Bash deploy commands in the same maturity stage. If that hook is a
  Bash `PreToolUse` hook in the repo's `.claude/settings.json`, the `/ship` watch does not
  start. Neither post mentions this.
- **Does local `/code-review` read `REVIEW.md`?** This guide (2026-11-24) says no, so a clean
  local review does not show that a PR meets the repo's review-only rules.
  [[anthropic-rethinking-claude-code-best-practices]] (2026-12-16) says that `/code-review`
  reads the merged `REVIEW.md` by itself. Neither post says that the behavior changed. Test it
  in your version.
