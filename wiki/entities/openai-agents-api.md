---
title: OpenAI Agents API
type: entity
subtype: product
created: 2026-10-12
updated: 2026-12-22
tags: [openai, api, agents, managed-agents, harness]
---

# OpenAI Agents API

> OpenAI's hosted agent runtime: OpenAI runs the [[openai-codex]] harness loop,
> the session state, and optionally the sandbox. Public beta since 2026-09-10.

## Overview

The Agents API is the managed option in OpenAI's three-way runtime choice. With
the Agents API, OpenAI runs the agent loop and stores state. With the
[[openai-agents-sdk]], your application runs the loop. With the Responses API,
you build the loop yourself. OpenAI rates the integration effort of the three as
low, medium, and high. (see [[openai-agents-api-guide]])

It is OpenAI's counterpart to [[claude-managed-agents]]. Both products host the
harness for the developer, keep the session outside the model's context window,
and let the developer choose where the sandbox runs. (see
[[openai-agents-api-guide]], [[anthropic-eng-scaling-managed-agents]])

## Key facts

- Entered public beta on 2026-09-10. It runs the managed Codex harness, with
  durable sessions, MCP server connections, and OpenAI-hosted or self-connected
  sandboxes. (see [[openai-agents-api-guide]])
- Four core concepts: Agent, Environment, Session, and Events/items. (see
  [[openai-agents-api-guide]])
- `environment.type` is `none`, `openai_hosted`, or `self_hosted`. With
  `self_hosted`, your own executor runs the commands. (see
  [[openai-agents-api-guide]])
- Agent configuration includes `multi_agent` (`enabled`,
  `max_concurrent_subagents`) and `capability_directories` for skills. (see
  [[openai-agents-api-guide]])
- Sessions start with `POST /v1/agents/sessions` and the header
  `OpenAI-Beta: agents=v1`. Progress arrives by streaming or webhooks. (see
  [[openai-agents-api-guide]])
- Data residency is US only. Zero Data Retention is not available, even with a
  self-hosted sandbox. (see [[openai-agents-api-guide]])
- Computer use was added on 2026-09-29. It runs in an OpenAI-hosted browser.
  Approval of a website origin does not confirm each action, and only the main
  agent can request browser sign-in. (see [[openai-agents-api-guide]])
- AWS Bedrock Managed Agents is built on the Agents API. (see
  [[openai-agents-api-guide]])
- **Outcomes (public beta, 2026-12-14)** add a hosted evaluator loop.
  `max_iterations` runs from 1 to 10 and counts the first check. The evaluator
  reads the workspace but not the conversation. (see
  [[openai-agents-api-outcomes]])
- To move a saved agent off the `ultrafast` tier, change the tier in the same
  request as the model, or the update fails. (see
  [[openai-prompting-gpt-6-3-astra]])

### Responses API runtime features (the layer below)

The sources below describe the Responses API, which the Agents API guide names
as the "build the loop yourself" option. None of them says whether the Agents
API reuses these mechanisms.

- **Design basis.** Responses keeps encrypted reasoning state across turns
  (`previous_response_id` or passed-back reasoning items), returns typed output
  items, and runs hosted tools server-side. (see
  [[openai-why-we-built-responses-api]])
- **Hosted computer environment (2026-03-11).** With hosted tools, the
  Responses API runs the loop itself: shell commands in a container, native
  compaction, an egress proxy that injects secrets per domain as placeholders,
  and deterministic skill loading. The source compares this loop–container
  split to [[anthropic-eng-scaling-managed-agents]]. (see
  [[openai-responses-api-computer-environment]])
- **WebSocket mode (2026-04-22).** The client keeps `response.create` and
  `previous_response_id`; the server caches the previous response, tool
  definitions, and rendered tokens in memory per connection. OpenAI reports
  about 40% faster agent loops, and [[openai-codex]] moved most of its traffic
  to this mode. (see [[openai-websockets-agentic-workflows]])
- Mid-turn steering over the Responses WebSocket API queues updates; it does
  not cancel running tools. (see [[openai-practical-guide-building-with-gpt-6]])
- Time awareness (experimental, `experimental.time_awareness`, Nov 2026) gives
  the model periodic reminders of the current time. Function tools can be
  asynchronous (`async: true`); async questions arrive as
  `agent.session.turn.item.done` events, not in `required_actions`, and answers
  go back as `agent.session.input.tool_result` events. (see
  [[openai-time-awareness-async-input-agents]])

## Relationships

- Built by [[openai]]; runs the [[openai-codex]] harness.
- Managed alternative to the [[openai-agents-sdk]]. (see
  [[openai-agents-api-guide]])
- Architectural counterpart to [[claude-managed-agents]]; compared in
  [[agent-building-best-practices-anthropic-vs-openai]].

## Appears in

- [[openai-agents-api-guide]]
- [[openai-codex-as-a-platform]]
- [[openai-why-we-built-responses-api]]
- [[openai-responses-api-computer-environment]]
- [[openai-websockets-agentic-workflows]]
- [[openai-practical-guide-building-with-gpt-6]]
- [[openai-time-awareness-async-input-agents]]
- [[openai-failover-across-model-providers]]
- [[openai-agents-api-outcomes]]
- [[openai-prompting-gpt-6-3-astra]]

## Contradictions / open questions

- _None recorded._
- **Failover for stateful sessions (open, 2026-11-24).**
  [[openai-failover-across-model-providers]] says switching provider does not
  resume an Agents API session or reconcile its earlier actions, and leaves that
  recovery out of scope. No source yet gives a recovery design for stateful
  sessions.
