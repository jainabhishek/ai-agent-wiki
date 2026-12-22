---
title: "Anthropic: Async tools — keep agents working while they wait"
type: source
created: 2026-12-22
updated: 2026-12-22
author: unknown (Anthropic)
date: 2026-12-09
source_url: https://claude.com/resources/articles/async-tools
source_path: raw/anthropic-async-tools.md
tags: [tools, async, messages-api, managed-agents, latency, product-update]
---

# Anthropic: Async tools — keep agents working while they wait

> Launch post for async tools on the Claude Platform: the application can say that a tool result will come later, and Claude continues with other work.

## Summary

[[anthropic]] published this product update on claude.com on 2026-12-09. The page heading is "Keep agents working while they wait for tools". The page has no byline. Async tools are generally available in the Messages API. They also work in [[claude-managed-agents]], which is in public beta.

Before this release, Claude waited for every tool result before it continued. With async tools, the application tells Claude that a result is still pending. Claude moves to other work, and the application sends the result when it is ready.

## Key points

- **The application decides, call by call.** Tool definitions do not change. The application chooses which results to send later. (see [[tool-design]])
- **How it works in the API.** The application answers the slow call at once with a `tool_result` block that has `status: "running"`. It sends the real result later. This detail comes from the platform release notes of the same day, not from the launch post.
- **Wait tool.** The release notes also announce a wait tool that the developer declares in `tools`. Claude calls it when it has nothing else to do before a result arrives.
- **Example.** Claude starts a 20-minute test suite and writes unrelated release notes during the run. When the results arrive, Claude can look into failures.
- **Good fit.** Test runs, analysis of large datasets, and search over many documents. The feature helps only when Claude has other work to do.
- **Managed Agents.** Async tools are turned on at session creation. Claude and its subagents continue while their tools run. Claude can also answer user messages in the meantime. (see [[agent-harness]], [[agent-orchestration]])

## Notable claims & data

- Minimum model: Claude Opus 4.8. Newer models also support async tools. The page gives no list of model IDs.
- Messages API and Managed Agents: Claude Models on Google Cloud (Anthropic managed), Claude Platform on AWS, and the Claude Platform itself.
- Messages API only: Microsoft Foundry, Amazon Bedrock, and Claude Models on Google Cloud (Google managed).
- The post gives no latency or cost measurements.

## Entities

[[anthropic]], [[claude]], [[claude-managed-agents]].

## Concepts

[[tool-design]], [[agent-harness]], [[agent-orchestration]].

## Connections

- The OpenAI counterpart: [[openai-async-tool-calling]]. An application pattern built on it: [[openai-time-awareness-async-input-agents]].
- The same idea at the MCP protocol level is Tasks, where the server runs long work: [[anthropic-skills-over-mcp]]. Here the application defers the result.
- Always-on agents use a different design for long waits. A deferred tool call ends the run, and the answer starts a new run: [[anthropic-building-always-on-agents]].

## Contradictions / open questions

- The post does not say how a pending result affects the prompt cache, or what happens if the result never arrives. The async tools documentation is not ingested.
