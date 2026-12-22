---
title: "Anthropic: How Anthropic's engineers turn ideas into AI agents"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Abby Sticha (Anthropic)
date: 2026-12-07
source_url: https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents
source_path: raw/anthropic-ideas-into-ai-agents.md
tags: [enterprise, methodology, agent-evals, hillclimbing, shadow-mode, human-in-the-loop, deployment]
---

# Anthropic: How Anthropic's engineers turn ideas into AI agents

> The playbook that Anthropic's forward deployed engineers (FDEs) use to take one agent from idea to production in an enterprise: five phases, 13 steps, and acceptance criteria agreed before the build.

## Summary

Abby Sticha of [[anthropic]] published this guide on claude.com on 2026-12-07. It is part of the "Notes from the Field" series. The post says that an enterprise team can build a prototype in days, but production takes much longer. Most of the time goes to work around the agent: system access, expert review time, and sign-off from risk and compliance.

The method has five phases: prioritize; discover and design; build, evaluate, and prove in production; go live; sustain. Its main idea is to move late surprises to the start. Approvers agree to written criteria before the build. The team then collects evidence against those criteria, so the go-live decision is close to mechanical. The claims come from Anthropic's customer work. The post gives no measured outcomes.

## Key points

### Phase 1: prioritize (step 1)
- **Two checkpoints.** The first asks if the use case is agent-shaped. The second asks if it is ready to build. The routes out are Build, Delay, Redirect, and Backlog.
- **Rule out simpler tools first.** Use an ML model for prediction, an OR solver for optimization, plain code for deterministic flows, and one API call for one-pass classification. Judge each step of the process, not the whole. A common failure is an agent built for work that is fully deterministic once the rules are written down. (see [[agents-vs-workflows]])
- **Technical checklist.** Orchestration, judgment, steerability (a written SOP exists or takes days to write), verifiable output, and definability (trigger, inputs, and "done" in one sentence each).
- **Commercial checklist.** Business value, volume and frequency, error tolerance, compensating controls, and durability (still worth having in a year).
- **Readiness.** Systems, process knowledge, data access, people, and security review must each be in place or have a firm date. Most schedule risk sits here. Start access requests and reviews on day one.

### Phase 2: discover and design (steps 2–5)
- **Agent Requirement Document (ARD).** Start it on day one of discovery. Its gaps set the agenda for each expert session. Record baseline metrics: volume, cycle time, error rate, and quality.
- **Redesign the process, then the agent.** The target state says what the agent does, what people do, where a person reviews, and where unhandled cases go.
- **One platform per enterprise or business unit.** A shared runtime and MCP gateway works well; a new platform per use case does not. Group MCP servers by source system, and design tools around tasks, not API endpoints. (see [[model-context-protocol]], [[tool-design]])
- **Acceptance criteria.** Accuracy targets per risk tier, a short list of critical errors, human checkpoints, entitlements, interaction, and business metrics. Agree in writing before the build. Adjust targets after experiments on real data, then lock them before production testing. (see [[guardrails]])

### Phase 3: build, evaluate, prove (steps 6–10)
- **Golden dataset from snapshots.** Snapshot all production systems that the agent reads, and take every case from one period. Serve the snapshots through mock MCP servers that match production.
- **Expert time goes to review.** Experts mark wrong steps and give plain-text feedback in a simple UI. An agent proposes prompt or skill changes, and an engineer reviews them. Each correction becomes an eval case.
- **Six dataset rules.** Freeze inputs as the agent sees them; match production proportions; keep the rationale; version and lock the set; keep a held-out set; agree on sensitive-data handling first. (see [[agent-evals]])
- **Synthetic data.** The post advises against it after the first prototypes. It prefers masked historical data that keeps its mess.
- **Weight graders by the cost of an error.** In most regulated workflows, a miss costs far more than a false alarm.
- **Hillclimb by cluster.** Run the full set, read traces, cluster failures, fix the most common mode, and rerun everything. Sometimes the label is wrong and the agent is right. Set a budget and a stop rule.
- **Production shadow mode.** The agent works live cases beside the current process, and nobody acts on its output. Experts grade both with one rubric. The post says to reach this step as early as possible.

### Phases 4 and 5: go live and sustain (steps 11–13)
- **Two sign-off failures.** No single decision owner, and operations that are not ready (no owner, rollback trigger, or trained team).
- **Rollout.** Start with the case types that did best in shadow mode. Reduce human review on agreed evidence. Write a rollback trigger that on-call staff can use without a meeting. (see [[human-agent-teams]])
- **Ownership.** Name an owner before go-live, usually the tech lead with the expert lead. Run sampled QA, regression evals on each change, and alerts on drift and cost per case. Keep the SOP and the agent's instructions in step. (see [[agent-instructions]])

## Notable claims & data

- Enterprises usually bring tens to hundreds of proposed use cases.
- The build is "rarely the long pole", in the post's words. Environment setup, access, expert time, scope, and sign-off are.
- Claude Managed Agents is described as a public beta. (see [[claude-managed-agents]])

## Entities

[[anthropic]], [[claude-managed-agents]], [[claude-code]], [[claude-agent-sdk]].

## Concepts

[[agents-vs-workflows]], [[agent-design-principles]], [[agent-evals]], [[guardrails]], [[human-agent-teams]], [[agent-instructions]], [[model-context-protocol]], [[agent-identity-and-access]].

## Connections

- Companion post on the infrastructure side, one week later: [[anthropic-agent-build-infrastructure]].
- Agent-or-workflow choice and composable patterns: [[anthropic-building-effective-agents]].
- Eval mechanics: [[anthropic-eng-demystifying-evals]]. Overfitting and hillclimbing: [[anthropic-automating-eval-design-hillclimbing]].
- Tools around tasks, not endpoints: [[anthropic-eng-writing-tools-for-agents]], [[anthropic-agents-production-systems-mcp]].
- Hosting inside the customer's network: [[anthropic-self-hosted-managed-agents]].
- Shadow mode for AI reviewers: [[anthropic-securing-ai-native-sdlc]].

## Contradictions / open questions

- **Who writes the test cases?** This post avoids asking experts to craft cases and uses production snapshots. [[anthropic-agent-build-infrastructure]] (2026-12-14) asks for 5 expert-written cases in week one, then adds frozen copies of closed cases. Both want production data as the main source. They differ on the start.
- **Synthetic data.** This post limits it to first prototypes. [[anthropic-agent-build-infrastructure]] builds the eval harness on synthetic data in parallel with the stack. The uses differ: one tests the agent, and the other tests the harness.
