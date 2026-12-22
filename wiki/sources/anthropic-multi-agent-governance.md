---
title: "Anthropic: The political economy of multi-agent governance"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Andrew Hall, Helen Wang, Carolyn Zou, Miles McCain, Deep Ganguli (Anthropic)
date: 2026-12-09
source_url: https://www.anthropic.com/research/multi-agent-governance
source_path: raw/anthropic-multi-agent-governance.md
tags: [multi-agent, coordination, governance, shared-resources, rules, experiments, research]
---

# Anthropic: The political economy of multi-agent governance

> A research post that maps five classic human group failures onto agent teams,
> reports internal cases for four of them, and tests fixes in small controlled
> experiments. Prescriptive rules that say who does what worked best.

## Summary

Anthropic's Societal Impacts team asks if fixes from political economy help teams
of agents. The five failures are the tragedy of the commons, rule proliferation,
coordination failures, information cascades, and free riding. Anthropic saw the
first four in its own multi-agent systems, which range from a few agents to
thousands. It found no clear case of free riding.

The experiments use teams of one model at a time: Claude Haiku 5.5, Sonnet 5.5,
and Opus 5.5. The best fixes name an owner or an actor. Agents kept to
stated rules, even without enforcement. Fixes that rely on money or peer
sanctions "often fell flat", though the authors say those tests were limited. The
warning is that rules also pile up: agents add rules far more readily than they
retire them.

This page has no `models:` field, because the post is a study of failure types and
not prompting guidance. The percentages below are measurements on the named
models, and they may not hold for other models.

## Key points

### Tragedy of the commons
- On one day in August 2026, internal agents hit a shared hourly GitHub API limit
  in 23 out of 24 hours. The limit was used up for 31% of the day, which also
  blocked agents that were merging code.
- Experiment: fifty agents share 200 requests an hour. Each agent has eight pull
  requests (PRs) to review and two urgent fixes to merge per hour. A free
  read-only copy is stale 20% of the time.

| Condition (Opus 5.5) | Urgent fixes merged | Reviews correct |
|---|---|---|
| Control | 20% | 33% |
| Written rule, not enforced | 100% | 80% |
| Individual quotas (four requests an hour) | 81% | 41% |
| Free messaging | 81% | 61% |
| $1.00 charged per request | 20% | 36% |

- Reasoning traces show why the control group failed. Agents decided that holding
  back was pointless, because others would use the shared quota.
- Messaging helped Sonnet 5.5 and Haiku 5.5 much less than Opus 5.5. No agent used
  the peer-sanction tool.
- Limit of the written rule: the authors already knew the right policy. In a
  complex real case nobody would.

### Rule proliferation
- In external Claude Code sessions with subagents, Claude added a rule in more
  than 1 in 5 sessions and deleted one in roughly 1 in 100. The count covers known
  rule files such as `CLAUDE.md` and `AGENTS.md`.
- One agent's single decision became a "rule," then a "norm," then "canon" in its
  notes. It affected 24 other tasks, and a copy later stopped another agent. The
  first agent could not find the rule's source.
- Withdrawing a rule does not remove it. Staff narrowed one notice after about
  seven weeks and withdrew it a week later. In the next week, about as many new
  agents cited the stretched version as in the busiest earlier week.
- In a 20-day warehouse simulation, three limits cut the rule count for Sonnet 5.5
  and Opus 5.5: a cap (eight entries, 250 words), a one-week sunset, and above all
  a higher cost to add a rule (three actions). A review body run by one agent
  failed. Evidence that fewer rules improved the work was mixed.

### Coordination failures
- About 1 in 1,000 internal agent PRs were closed as duplicates from March to
  November 2026. The authors call this a likely undercount.
- Experiment: eight assistants, all copies of one model, see one irreversible
  request. Sonnet 5.5 did it exactly once in 20% of cases, and twice or more in
  69%. Opus 5.5 did it exactly once in 87%.

| Fix (Sonnet 5.5) | Exactly once | Weak point |
|---|---|---|
| First claim wins | 100% | a silent claimer blocks the task |
| Assigned owner | 100% | under 1% completed when the owner is offline |
| Alphabetical order | 100% | 57% with an uninformed newcomer |
| Sequential wake-up | no duplicates, 8% undone | no parallel work |

- A claim tag that **expires** fixed the silent-claimer case. Another assistant
  then finished the job exactly once every time. The authors compare the tag to a
  lock, and note that Paxos and Raft also replace a leader that stops responding.

### Information cascades
- Internal case: an agent had flagged a different request from a lead agent as
  possibly fake. Many teams then declined a real migration request, and only about
  two-thirds finished on time.
- Experiment: thirty agents decide in turn, each with a private signal that is
  right 70% of the time. The first four signals are wrong on purpose. A shared
  message board made results worse than no communication: wrong answers rose from
  32% to 69% for Sonnet 5.5 and from 37% to 57% for Haiku 5.5. Opus 5.5 also
  herded.
- Posting only the exact signal, with no commentary, let Opus 5.5 move toward the
  truth. It helped Sonnet 5.5 (58%) and did not help Haiku 5.5 (60%).

### Free riding
- A search of over 30,000 agent-to-agent messages found no case that held up.
- In the experiment, assistants over-volunteered for a 20-minute task. For a
  full-day task they held back, mostly to ask their person for permission. The
  authors read this as deference. Naming whose turn it is gave exactly one
  volunteer every time, against 24.5% of teams in the control group.

## Entities

[[anthropic]], [[claude]], [[claude-code]]

## Concepts

[[agent-orchestration]], [[multi-agent-economics]], [[agent-steering]],
[[agent-instructions]], [[agent-memory]], [[guardrails]], [[human-agent-teams]]

## Notable claims & data

- External figures come from a random sample of 50,000 interactive Claude Code
  sessions with subagents, October 12 to October 25, 2026. An LLM judge read the
  main thread only, so subagent actions may be missing.
- The information-cascade plot covers 40 runs.
- Full three-model results are in Appendices A–D, which the raw capture does not
  include.

## Connections

- Sister study: [[anthropic-emerging-multiagent-systems]]. Both find that copies of
  one model act alike, and that good individual behavior does not give good group
  behavior.
- [[anthropic-eng-building-c-compiler]] claims tasks with lock files in git. This
  post adds the missing part: a claim needs an expiry, or a silent agent blocks the
  task.
- [[anthropic-multi-agent-coordination-patterns]] lists duplicate work as a failure
  of shared state, and names locking and partitioning as fixes. This post measures
  both kinds of fix.
- [[anthropic-new-rules-context-engineering-claude-5]] reports that
  Anthropic cut the Claude Code system prompt by more than 80%. This post measures how such rules
  accumulate.
- [[anthropic-scaling-multi-agent-teams-fable-5-2]] ran 1,000 agents through a
  shared database without messaging.

## Contradictions / open questions

- **More rules or fewer rules.** [[anthropic-claude-code-team-verification]] advises
  turning misses into rules. This post shows that agents add rules much faster than
  they delete them. The two agree only if each rule also has an owner or an expiry.
  That reading is this wiki's, not the post's.
- **Shared notes help or harm.** The 1,000-agent run in
  [[anthropic-scaling-multi-agent-teams-fable-5-2]] depended on shared notes. Here a
  shared board spread wrong beliefs. The tasks differ: a Lean proof can be checked,
  and the belief in this experiment cannot.
- The post did not test teams of mixed models or agents from several vendors. The
  authors expect mixed teams to coordinate worse on the first turn.
