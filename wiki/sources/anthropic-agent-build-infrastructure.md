---
title: "Anthropic: Don't let infrastructure slow down your agent build"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Alexander Bricken (Anthropic)
date: 2026-12-14
source_url: https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build
source_path: raw/anthropic-agent-build-infrastructure.md
tags: [enterprise, infrastructure, mcp-gateway, observability, agent-evals, runtime, deployment]
---

# Anthropic: Don't let infrastructure slow down your agent build

> Anthropic's forward deployed engineers (FDEs) list the infrastructure that a custom enterprise agent needs, who usually owns each part, and what to request in week one.

## Summary

Alexander Bricken of [[anthropic]] published this guide on claude.com on 2026-12-14, in the "Notes from the Field" series. Its thesis is that the agent rarely delays a project. The infrastructure around the agent does, because several teams own it.

The post calls an agent production-ready when three things hold. The agent reaches systems through one governed route. Every run leaves a transcript. Evals on realistic business data give good results. The guide follows a hypothetical accounts-payable agent that investigates invoice exceptions. It is written for custom builds. [[claude-managed-agents]] runs the loop and several components, but backend access, test cases, and expert review stay with the customer.

## Key points

- **Backend access and capacity.** Without an API, the agent has no tool to call. Internal systems are sized for people, not for concurrent agent calls. Ask owners for rate limits, estimate peak load, and run a load test ahead of production.
- **Test case schema and data intake.** Agree on one schema first. Experts struggle to write down their judgment, but they can correct a specific case. Closed cases in the business system already hold an input and a human decision. Hide each case's resolution, and anything recorded later, from the agent. (see [[agent-evals]])
- **MCP gateway.** One authenticated endpoint sits in front of all MCP servers. The agent has one URL and a separate credential per environment. The gateway checks identity, authorizes each tool, logs each call, and routes to the frozen copy or to production based on the credential. Moving from eval to production then needs no agent change. (see [[model-context-protocol]], [[agent-identity-and-access]])
- **Agent runtime.** Evals and production use the same container, pinned harness, network policy, and resource limits. 100 cases with five trials each is already 500 runs. (see [[agent-harness]])
- **Observability platform.** It stores each transcript with the test case and the versions that produced it. Experts review one page with the case, the agent's answer, the expected answer, and the transcript. Transcripts hold whatever the agent read, so storage, access, and retention need compliance approval.
- **Evaluation harness.** One command loads cases, starts trials, runs graders, and stores results. During an eval, the agent's changes go to a log, and graders check that log. Build the harness on synthetic data while the other parts are in progress.
- **Release pipeline.** New tagged agent versions run against regression evals. Only versions that pass the thresholds are promoted.
- **Self-improving loop.** A second agent finds common failures in transcripts, turns them into evals, and hillclimbs the first agent. A holdout set shows whether the agent improves or overfits.
- **Ownership split.** The agent team owns the eval harness and observability. System owners own MCP servers and capacity. Access and retention belong to security and data governance. The test set and expert time belong to the business. (see [[human-agent-teams]])
- **When to skip it.** A prototype on mock data, a single model call without tools, an agent over static documents, and low-risk quick wins do not need the full stack. (see [[agent-design-principles]])

## Notable claims & data

- 14 of 15 FDEs said that needed infrastructure was missing when work began on their recent deployments.
- One project waited about five months for data access. Another waited about two months for production MCP servers.
- Anthropic analyzed nearly a million tool calls on its public API earlier in 2026. Software engineering made up almost half. Finance, sales, and customer service each made up a few percent.
- One agent said only that some data was unavailable. Traces showed that a tool failed on every call because an input key needed trimming. The fix was one line of code. (see [[boundary-contracts]])
- The week-one list has eight requests. One of them is 5 expert-written test cases.

## Entities

[[anthropic]], [[claude-managed-agents]], [[claude-code]].

## Concepts

[[agent-evals]], [[model-context-protocol]], [[agent-harness]], [[agent-identity-and-access]], [[guardrails]], [[boundary-contracts]], [[human-agent-teams]], [[agent-design-principles]].

## Connections

- The process side of the same work: [[anthropic-ideas-into-ai-agents]].
- The 20 to 50 task starting point comes from [[anthropic-eng-demystifying-evals]]. This post keeps it and adds that complex agents need complex cases built on realistic data.
- Hillclimbing with a holdout set: [[anthropic-automating-eval-design-hillclimbing]].
- MCP server patterns: [[anthropic-agents-production-systems-mcp]]. Runtime internals: [[anthropic-eng-scaling-managed-agents]].
- Trace export to monitoring tools: [[anthropic-agent-observability-claude-platform]].
- Per-agent credentials for MCP servers, a possible identity layer for a gateway: [[anthropic-workload-authorization-grant]].

## Contradictions / open questions

- **Expert-written cases.** This post asks experts for first cases. [[anthropic-ideas-into-ai-agents]] (2026-12-07) avoids that and starts from snapshots. See that page for the record of both claims.
- **Transcript retention.** The post stores every transcript, but it leaves the retention period and the storage location to compliance teams.
