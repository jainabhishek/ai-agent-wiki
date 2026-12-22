---
title: "Anthropic: Unhobbling Agent Harnesses"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Lance Martin (Anthropic)
date: 2026-12-08
source_url: https://claude.dev/blog/unhobbling-agent-harnesses/
source_path: raw/anthropic-unhobbling-agent-harnesses.md
models: [claude-opus-5-5]
as_of: 2026-12-22
status: legacy
superseded_by: [anthropic-prompting-claude-opus-5-6, anthropic-getting-most-out-of-opus-5-6]
tags: [harness, anti-patterns, verification, subagents, tool-design, token-budget, effort, audit]
---

# Anthropic: Unhobbling Agent Harnesses

> **Legacy (checked 2026-12-22).** Anthropic's models overview lists Claude Fable 5.2, Opus 5.6, Sonnet 5.6, and Haiku 5.5 as current; Claude Opus 5.5, the model in `models:`, appears only in the "All models" table. The measured figures stay true of the legacy models. The design advice is not tied to one model version, and no newer post replaces it. For the current models, see [[anthropic-prompting-claude-opus-5-6]] and [[anthropic-getting-most-out-of-opus-5-6]].

> A catalog of harness structures that once helped Claude and now add cost or block
> better solutions, each with a small benchmark result, plus two audit commands.

## Summary

Published 2026-12-08 on the claude.dev blog ("Playbooks") by Lance Martin of
[[anthropic]]. The post argues that structure added to cover a model weakness must
come out when the weakness is gone. The right amount of structure (the "goldilocks"
zone) changes with each model. It groups the anti-patterns into three families:
patches for gaps that no longer exist, instructions on how to solve a problem, and
hidden or distorted resource signals. It ends with a checklist and with audit
commands in the `claude-api` skill.

**Scope.** The benchmark is a toy support desk. The post names Claude Opus 5.5 for the
verification-ritual test and does not name the model for the other tests. `models:`
uses the ID `claude-opus-5-5`; the post itself gives no API model IDs. The general
argument is not specific to one model.

## Key points

### Measured anti-patterns (support-desk benchmark)

| Structure added | Effect |
|---|---|
| Instruction to look an order up again after each refund or escalation | cost ~23% higher per ticket, no gain (44 tickets, Opus 5.5) |
| Reviewer model on every tool call | cost ~89% higher per ticket, accuracy not better |
| Mandatory delegation of fact-finding to a specialist | cost ~55% higher than with the specialist offered but optional |
| Instruction to be extra careful on every ticket | cost 11% higher (an added refund-history check) |
| 6,000-token budget with a countdown, 12 tickets per shift | 41% of late-shift tickets resolved (37 of 90); with 40,000 tokens, 90 of 90 |

### Gaps that closed
- **Verification rituals.** From Opus 5 on, models check their own work unprompted.
  Anthropic's docs now advise removing such instructions.
- **Redundant review.** The game-maker evaluator ran after each build stage with Opus
  4.5 and once at the end with Opus 4.6. The final check can use
  [[claude-code]]'s `/goal` or, in [[claude-managed-agents]], dynamic workflows (beta).
- **Reasoning scaffolds.** Interleaved thinking (from Claude 4) replaced most uses of
  a think tool. On Opus 5.5, a request to write out reasoning may be declined.

### Telling Claude how
- **Fixed process.** Claude Code dropped over 80% of its system prompt for models like
  Opus 5 and Fable 5 with no measurable loss on coding evaluations. A fixed "no
  comments" default became an instruction to match the surrounding code.
- **Narrow tools can be a ceiling.** In the Fermat's Last Theorem (FLT) work, agents
  got a shared SQL database and no messaging tool. The lead agent designed its own
  tables for a 1,000-agent team.
- **Predefined subagents.** In several enterprise deployments, one agent with skills
  often beat a predefined team of specialists.

### Resource signals
- Nothing enforced the 6,000-token limit. Claude stopped anyway as the countdown ran
  low and wrote hand-off notes that nothing used.
- With a timeout and no clock, Claude may start work it cannot finish or stop too
  early. Opus 5.5 responds strongly to displayed elapsed time.
- Boosters (IMPORTANT, MUST, CRITICAL) are a second, uncalibrated effort signal. Use the
  effort parameter.

### The checklist
- Check finished work against clear completion criteria. Return specific failures and
  cap retries.
- If work looks shallow, raise effort before adding instructions.
- Give the goal, the reasons, and completion criteria. Prescribe steps only when order
  or completeness matters.
- Prefer general tools (shell, SQL). Keep narrow tools that enforce a boundary or that
  tests show useful.
- Say when delegation is worthwhile; do not mandate it. Divide work by the context each
  part needs.
- Show the real time and token limits. Keep hard limits as backstops.

### Audits and problem reports
- `/doctor prompt-audit` checks Claude Code instructions. `/claude-api prompt-audit`
  checks prompts, tool descriptions, and skills. `/claude-api harness-audit` checks
  harness code.
- Give unattended agents a tool to report problems with the task or environment, such as
  a dead credential or a tool that fails silently.

## Entities

[[anthropic]], [[claude]], [[claude-code]], [[claude-managed-agents]]

## Concepts

[[agent-harness]], [[agent-verification]], [[tool-design]], [[agent-orchestration]],
[[multi-agent-economics]], [[prompt-tuning-axes]], [[agent-instructions]],
[[agent-design-principles]]

## Notable claims & data

- Eight anti-patterns were planted one at a time (five prompt, three harness). After
  the audits, cost per ticket was about 23% lower and accuracy around 0.8 points higher. The
  authors planted the patterns and call the result illustrative.
- The figures' alt text gives the base cost: 1.59¢ to 1.95¢ (ritual), 1.81¢ to 3.42¢
  (reviewer), 1.63¢ to 2.52¢ (mandate), 1.59¢ to 1.77¢ (booster). The baselines differ
  between tests, so compare the percentages within a test only.
- The FLT rerun used one-third of the output tokens. It started from parts of the
  earlier proof and used a different model. This matches
  [[anthropic-scaling-multi-agent-teams-fable-5-2]].

## Connections

- Continues [[anthropic-eng-harness-design-long-running-apps]] (the game maker and the
  "every component encodes an assumption" rule), [[harnessing-claudes-intelligence]],
  and [[anthropic-evolution-of-agentic-surfaces]].
- The system-prompt cut is from [[anthropic-new-rules-context-engineering-claude-5]].
  The single-agent result is from [[anthropic-fold-subagents-into-main-loop]].
- The think tool's history is in [[anthropic-eng-think-tool]].
- The time signal and the refusal for written-out reasoning match
  [[anthropic-prompting-claude-opus-5-5]].
- The problem-report tool matches the missing-tool reports in
  [[anthropic-outtake-cyber-investigator]].

## Contradictions / open questions

- **Token countdowns.** [[anthropic-prompting-claude-fable-5]] and
  [[anthropic-prompting-claude-sonnet-5-5]] warn against token countdowns. This post
  advises showing real token limits, and the same countdown did no harm from 40,000
  tokens. Its evidence points to budget size as the cause of early stops. The post does
  not test a run with no countdown.
- **Verification instructions.** [[anthropic-prompting-claude-opus-5]] says to remove
  them; [[anthropic-prompting-claude-opus-5-5]] has no counterpart. This post measures
  the cost on Opus 5.5. But [[anthropic-path-to-ai-native-sdlc]] (2026-12-17) still tells
  teams to have `CLAUDE.md` require build, tests, and lint before Claude reports done.
  The likely reading: keep runnable checks on finished work, drop repeated re-checks.
- **Domain platforms.** This post presents Prove2Me as structure that was no longer
  needed. [[anthropic-scaling-multi-agent-teams-fable-5-2]] says such platforms still add
  efficiency, and that its comparison mixes model and harness changes.
