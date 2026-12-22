---
title: Claude
type: entity
subtype: product
created: 2026-06-21
updated: 2026-12-22
tags: [anthropic, model, llm]
---

# Claude

> Anthropic's family of large language models (current as of 2026-12-22: Fable
> 5.2, Opus 5.6, Sonnet 5.6, Haiku 5.5) — the reasoning engine that the agent
> harnesses and surfaces in this wiki are built around.

## Overview

The model layer of [[agent-core-components]]. The ingested sources use Claude's
evolving capabilities as the reason to keep harnesses simple and prune scaffolding
the model has outgrown (see [[harnessing-claudes-intelligence]],
[[agent-harness]]).

## Key facts

- "Claude 3.5 Sonnet reached 49% on SWE-bench Verified with only a bash tool and a
  text editor tool." (see [[tool-design]], [[harnessing-claudes-intelligence]])
- Capability changes alter optimal harness design: Sonnet 4.5 "context anxiety"
  vs. Opus 4.5 removing it. (see [[anthropic-evolution-of-agentic-surfaces]],
  [[anthropic-eng-scaling-managed-agents]]) With Opus 4.6, a long-running app
  harness dropped its sprint structure and kept its planner. (see
  [[anthropic-eng-harness-design-long-running-apps]])
- **Model lineup (as of 2026-10-12; superseded by the 2026-11-24 entry
  below).** Models then current with Anthropic prompting pages: Claude Fable
  5.1 (`claude-fable-5-1`; the page metadata also names Claude Mythos 5.1), Claude Opus 5.5 (`claude-opus-5-5`), Claude Sonnet 5.5
  (`claude-sonnet-5-5`), and Claude Haiku 5.5 (`claude-haiku-5-5`). (see
  [[anthropic-prompting-claude-fable-5-1]],
  [[anthropic-prompting-claude-opus-5-5]],
  [[anthropic-prompting-claude-sonnet-5-5]],
  [[anthropic-prompting-claude-haiku-5-5]]) Legacy: Claude Fable 5, Opus 5,
  Sonnet 5, and older; their prompting pages are marked `status: legacy`. (see
  [[anthropic-prompting-claude-fable-5]], [[anthropic-prompting-claude-opus-5]],
  [[anthropic-prompting-claude-sonnet-5]])
- Prompting guidance is a per-model contract: each 5.x page from Oct 2026
  says prompts for its predecessor (Opus 5, Sonnet 5, Fable 5; for Haiku 5.5,
  Claude Haiku 4.5) "should perform well without changes", then lists behavioral
  differences. Per-model behaviors live on those source pages, not
  here. (see [[prompt-tuning-axes]])
- Positioning (vendor claims, Sep–Oct 2026): Sonnet 5.5 for well-scoped everyday coding and
  repeated agent tasks; an Opus model for the hardest long-horizon work. At
  the Sonnet 5.5 launch, the `default` model in Claude Code stayed Opus 5.5. (see
  [[anthropic-building-with-sonnet-5-5]],
  [[anthropic-prompting-claude-sonnet-5-5]])
- **Model lineup (as of 2026-11-24; superseded by the 2026-12-22 entry
  below).** Models then current: Claude Fable 5.2
  (`claude-fable-5-2`; the page metadata also names Claude Mythos 5.2, available
  only through verification programs), Claude Opus 5.5 (`claude-opus-5-5`),
  Claude Sonnet 5.5 (`claude-sonnet-5-5`), and Claude Haiku 5.5
  (`claude-haiku-5-5`). Claude Fable 5.1 moved to the older-models table, and
  its prompting page is marked `status: legacy`. (see
  [[anthropic-prompting-claude-fable-5-2]],
  [[anthropic-prompting-claude-fable-5-1]],
  [[anthropic-which-claude-model-to-build-with]])
- **Where to start (Nov 2026).** Anthropic now says to start most work on Opus
  5.5 at its default effort, move down to Sonnet or Haiku, and move up to Fable
  5.2 for the hardest technical work, long unattended runs, and leading many
  subagents. (see [[anthropic-which-claude-model-to-build-with]])
- **Model lineup (as of 2026-12-22).** Current models: Claude Fable 5.2
  (`claude-fable-5-2`; also Claude Mythos 5.2, limited availability), Claude
  Opus 5.6 (`claude-opus-5-6`), Claude Sonnet 5.6 (`claude-sonnet-5-6`), and
  Claude Haiku 5.5 (`claude-haiku-5-5`). Opus 5.5 and Sonnet 5.5 moved to the
  older-models table, and their pages are marked `status: legacy`. (see
  [[anthropic-prompting-claude-opus-5-6]],
  [[anthropic-prompting-claude-sonnet-5-6]])
- **Where to start (Dec 2026).** Anthropic's models overview says to start with
  Opus 5.6 for most workloads, and to move to Fable 5.2 for the hardest
  reasoning and long agentic runs. Fable 5.2 stays the suggested lead for large
  agent teams. (see [[anthropic-prompting-claude-opus-5-6]],
  [[anthropic-getting-most-out-of-opus-5-6]])
- **Reasoning does not move freely between models.** Opus 5.6 thinking blocks
  do not carry over to any other model. Sonnet 5.6 blocks carry over only to
  Opus 5.6. (see [[anthropic-prompting-claude-opus-5-6]],
  [[anthropic-prompting-claude-sonnet-5-6]])

## Relationships

- Built by [[anthropic]]; powers [[claude-code]], [[claude-agent-sdk]],
  [[claude-managed-agents]].

## Appears in

- [[harnessing-claudes-intelligence]]
- [[anthropic-evolution-of-agentic-surfaces]]
- [[anthropic-eng-context-engineering]]
- [[anthropic-eng-writing-tools-for-agents]]
- [[anthropic-eng-demystifying-evals]]
- [[anthropic-eng-multi-agent-research-system]]
- [[anthropic-eng-agent-skills]]
- [[anthropic-eng-scaling-managed-agents]]
- [[anthropic-eng-harness-design-long-running-apps]]
- [[anthropic-prompting-claude-fable-5-1]] (legacy)
- [[anthropic-prompting-claude-opus-5-5]] (legacy)
- [[anthropic-prompting-claude-sonnet-5-5]] (legacy)
- [[anthropic-prompting-claude-haiku-5-5]]
- [[anthropic-prompting-claude-fable-5]] (legacy)
- [[anthropic-prompting-claude-opus-5]] (legacy)
- [[anthropic-prompting-claude-sonnet-5]] (legacy)
- [[anthropic-building-with-sonnet-5-5]] (legacy)
- Model-scoped (Opus 5.5, Fable 5.1; legacy): [[anthropic-opus-5-5-long-coding-sessions]],
  [[anthropic-what-a-task-costs-opus-5-5]], [[anthropic-spending-your-effort]]
- Model choice and evaluation: [[anthropic-choosing-claude-model]],
  [[anthropic-advisor-strategy]], [[anthropic-fable-field-guide-unknowns]],
  [[anthropic-balyasny-evaluates-fable-5]],
  [[anthropic-jetbrains-evaluates-fable-5]],
  [[anthropic-cursor-evaluates-models]], [[anthropic-block-orchestrates-fable]]
- [[anthropic-prompting-claude-fable-5-2]]
- [[anthropic-which-claude-model-to-build-with]]
- [[anthropic-scaling-multi-agent-teams-fable-5-2]]
- [[anthropic-prompting-claude-opus-5-6]]
- [[anthropic-prompting-claude-sonnet-5-6]]
- [[anthropic-getting-most-out-of-opus-5-6]]

## Contradictions / open questions

- **Starting model (recorded 2026-11-24).** [[anthropic-choosing-claude-model]]
  (2026-07-24) says to start with the most intelligent generally available
  model. [[anthropic-which-claude-model-to-build-with]] (2026-11-09) says to
  start most work on Opus 5.5 at medium effort. The later post replaced
  the earlier advice. Since 2026-12-21 the models overview says to start with
  Opus 5.6 (see "Where to start (Dec 2026)" above).
- **Sonnet 5.5 cache-read price (recorded 2026-11-24).**
  [[anthropic-building-with-sonnet-5-5]] (Sep 2026) gives $0.20 per million
  tokens. [[anthropic-which-claude-model-to-build-with]] and Anthropic's pricing
  page, checked 2026-11-24, give $0.10 (0.05x the base input price). The price
  probably changed after launch; the earlier page is not edited.
- **Who can read Sonnet 5.5 thinking blocks (recorded 2026-11-24).**
  [[anthropic-building-with-sonnet-5-5]] says no other model can read them.
  [[anthropic-which-claude-model-to-build-with]] says Opus 5.5 and Fable 5.2
  can. Probably a later platform change; not yet checked against the API docs.
