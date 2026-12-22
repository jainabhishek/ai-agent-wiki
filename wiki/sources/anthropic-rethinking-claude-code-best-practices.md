---
title: "Anthropic: Rethinking Claude Code Best Practices"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Lydia Hallie (Anthropic, claude.dev blog)
date: 2026-12-16
source_url: https://claude.dev/blog/rethinking-claude-code-best-practices/
source_path: raw/anthropic-rethinking-claude-code-best-practices.md
tags: [claude-code, anthropic, permissions, sandbox, hooks, ci, code-review, orchestration, long-running-agents]
---

# Anthropic: Rethinking Claude Code Best Practices

> Anthropic's December 2026 setup guide for long, unattended [[claude-code]]
> sessions. Best practice moved from the prompt to the setup: permissions, sandbox,
> hooks, CI, and review.

## Summary

The argument is one sentence: **wherever a person leaves the loop, something else
must take over** — the model, the harness, or the environment. The post walks through
four jobs that a person used to do and names the replacement for each.

| Old human job | What does it now |
|---|---|
| Steering | The model |
| Approving | Auto mode |
| Saying no | Deny rules and the environment |
| Checking | Tests, hooks, CI, and a fresh reviewer |
| Starting sessions | You, or a coordinator session |

The second theme is **where each control stops working**. Every layer has a stated
gap, and the next layer covers it. See [[guardrails]] and [[agent-steering]].

## Key points

### Steering: delete, then enforce
- Remove folder tours, "think hard", all-caps emphasis, step lists, old bug
  workarounds, and anything a linter can check. Emphatic rules can make newer models
  over-apply the rule.
- Keep only what Claude cannot see in the code, and give the reason for each rule.
- `/doctor prompt-audit` finds outdated lines. Run it again at each model change.
- A "never" in `CLAUDE.md` is still up to the model. If the rule must hold, make it a
  deny rule, a hook, or a CI check.

### Approving and refusing: four layers and their gaps

| Layer | What it does | Stated gap |
|---|---|---|
| Auto mode | A classifier reviews most actions. It asks the user after 3 blocks in a row or 20 in total | It is a model. Specific old allow rules skip it: `Bash(git push *)` also allows `--force` |
| Deny rules | Run before the classifier | A Bash rule matches command text only. `git checkout .` passes a rule for `git checkout -- *` |
| Sandbox | The operating system limits files and hosts for everything a command starts | Not a security boundary. It does not cover file tools, MCP servers, or hooks |
| Cloud session | A separate machine and a fresh clone. Secrets are added after the request leaves | Pushed commits and sent messages still leave the machine |

- **Test for a deny rule:** if Claude gets this wrong once, can you take it back?
- A boundary stated in chat can be lost after a compaction.
- A cloned repo's settings file can loosen or turn off your sandbox. Read it first.

### Checking: make the check unavoidable and uneditable
- Write acceptance tests before the code changes. A person reviews them. Then deny
  edits to that folder. Prefer end-to-end, property, and differential tests.
- Use a **Stop hook** for checks that must run. Exit code 2 sends Claude back. Exit
  code 1 counts as a broken hook, so a plain failing test lets Claude finish.
- The full hook script at the end of the post gives up after three tries. The
  shorter examples in the text have no limit, so a check that can never pass keeps
  the session busy. With the limit, failing code can get past the hook, so CI must
  run the same checks.
- Protect the checks with CODEOWNERS, and require the review for admins too. A
  skipped CI job counts as passed.

### Review: three separate jobs
- A **fresh agent** finds problems. The **working agent** fixes them. **Rules written
  before the PR** decide the merge.
- `REVIEW.md` says what failure means, asks for a file and line as evidence, and caps
  nits at five. One uncapped PR went through more than fifty rounds overnight.
- Code Review and `/code-review` read the merged `REVIEW.md` by themselves. The
  GitHub Action does not.
- Human reviewers by risk: none for docs, one for ordinary changes, two for the
  riskiest. The author does not choose the tier. See [[human-agent-teams]].

### Orchestrating
- In Claude Code Projects (beta), a coordinator starts one thread per task and sees
  reports, not steps.
- **Cloud Project threads do not load the repo's deny rules or hooks.** CI and
  review must catch the problems. Project instructions are only a prompt.
- Suggested limit: three threads at a time, and never two that touch the same files.

## Entities

[[anthropic]], [[claude-code]]

## Concepts

[[guardrails]], [[agent-steering]], [[agent-verification]], [[agent-instructions]],
[[agent-orchestration]], [[agent-harness]], [[human-agent-teams]]

## Notable claims & data

- Auto mode study (August 2026, 1,053 testers): about 14% of people caught a planted
  dangerous command. Auto mode blocked 89% of the same commands. The post says that
  this does not show how often such commands occur in normal work.

## Connections

- Successor to [[anthropic-eng-claude-code-best-practices]] (April 2025), which
  centered on prompting and a person in the loop.
- The auto mode study is reported in full in [[anthropic-auto-mode-default]].
- The deletion advice continues [[anthropic-new-rules-context-engineering-claude-5]].
- Review tiers and capped rounds match [[anthropic-solving-code-review]]. The `verify`
  skill matches [[anthropic-claude-code-team-verification]].
- After the PR opens: [[anthropic-work-after-you-open-a-pr]].
- Cloud isolation: [[anthropic-claude-code-in-the-cloud]]. Enterprise settings:
  [[anthropic-securing-coding-agents-enterprise]].

## Contradictions / open questions

- **Is the sandbox a boundary?** This post says that the local sandbox is not a
  security boundary. [[anthropic-eng-claude-code-sandboxing]] presents it as enforced
  filesystem and network isolation. Both can hold: the operating system enforces the
  limits, but the default read access is wide and escapes are possible.
- **Enforcement gap in Projects.** The post recommends more orchestration, but the
  most autonomous surface is the one that skips repo deny rules and hooks. It gives
  no date for a fix.
- **Does `/code-review` read `REVIEW.md`?** This post (2026-12-16) says yes.
  [[anthropic-work-after-you-open-a-pr]] (2026-11-24) says that the local command
  does not. The later post may describe a newer version, but neither post says that
  the behavior changed. Test it in your version.
