---
title: "OpenAI: Production monitoring with Codex"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Anke Hao, Tony Loehr, Tony Alaniz (OpenAI)
date: 2026-11-24
source_url: https://developers.openai.com/blog/production-monitoring-with-codex
source_path: raw/openai-production-monitoring-codex.md
tags: [openai, codex, incident-response, monitoring, human-in-the-loop, skills]
---

# OpenAI: Production monitoring with Codex

> A workflow from OpenAI deployment engineers for incident response: Codex gathers
> evidence and proposes a reversible fix, and a named person approves it.

## Summary

The post describes how to connect [[openai-codex]] to an existing monitoring stack,
so that it starts when an alert fires. Codex collects telemetry, correlates it with
code and deployments, forms hypotheses, and proposes a bounded action. A person
approves the action. Codex then helps to check recovery and to write the outcome.

The post is a process guide. It mentions a demo with Grafana, Kubernetes, and Codex
Security, but the text has no code and no measured results. It names no model.

## Key points

### The eight steps
1. Trigger: an alert, an incident, or an operator request.
2. Collect evidence: logs, traces, metrics, runtime state.
3. Correlate context: code, deployments, configuration, incident history.
4. Form hypotheses, with tests that tell them apart.
5. Propose a bounded action: specific, reversible, and tied to evidence.
6. A named approver authorizes it, and the change is applied.
7. Verify recovery against signals that the team agreed on.
8. Document findings, decision, result, and follow-ups.

A denied proposal goes back for revision. If service has not recovered, the
investigation starts again.

### Access
- Start with read-only access and a small scope. Widen it when Codex needs more
  information. Use a service account in each system.
- Tell Codex what each source is and where it lives, as for an engineer who is new to
  the system.

### Proposal
- Require evidence and citations for every judgment, so that the reviewer can follow
  the reasoning.
- Add a rollback plan. Deliver the proposal as a report or a pull request.
- Optional: one agent does the root cause analysis (RCA), and a reviewer agent
  challenges its hypotheses.

### Make it repeatable
- Rehearse on representative scenarios, such as past incidents.
- **Ablate the context.** Run the same incident with fewer sources and note where the
  evidence runs short.
- **Fix the step that a person had to correct**, then rerun the rehearsal.
- **Compare one agent with agent plus reviewer** on time to root cause, time to
  mitigation, and number of human corrections.
- When the process is mostly stable, package the runbook as a skill or plugin.

## Entities

[[openai]], [[openai-codex]]

## Concepts

[[guardrails]], [[human-agent-teams]], [[agent-skills]], [[agent-verification]],
[[agent-identity-and-access]], [[agent-evals]], [[agent-orchestration]]

## Notable claims & data

- No metrics. The authors say that they see slow investigations at engineering
  teams, which is an observation and not a measurement.

## Connections

- Anthropic's version is [[anthropic-ai-ci-cd-on-call]]. Both use agents to gather
  evidence, keep people in charge of fixes, and turn incidents into skills. The
  Anthropic post reports times: a median of 14 minutes to a first analysis based on
  evidence.
- [[anthropic-outtake-cyber-investigator]] and
  [[anthropic-cybersecurity-triage-agents]] apply agent investigation to security
  alerts.
- Rehearsal on past incidents is an eval set built from real failures. See
  [[agent-evals]].

## Contradictions / open questions

- **One agent or many.** [[anthropic-ai-ci-cd-on-call]] starts one executor subagent
  per evidence source. This post treats a second agent as optional and tells
  teams to compare the two setups. Neither post gives a measured comparison.
- The post does not discuss prompt injection through logs or traces, although Codex
  reads both. See [[prompt-injection]].
