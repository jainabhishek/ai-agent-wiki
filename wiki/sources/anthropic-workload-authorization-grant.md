---
title: "Anthropic: Workload Authorization Grant (WAG)"
type: source
created: 2026-12-22
updated: 2026-12-22
author: unknown (Anthropic)
date: 2026-12-08
source_url: https://claude.com/resources/articles/workload-authorization-grant
source_path: raw/anthropic-workload-authorization-grant.md
tags: [identity, oauth, credentials, mcp, open-standard, managed-agents, claude-tag, product-update]
---

# Anthropic: Workload Authorization Grant (WAG)

> Launch post for Workload Authorization Grant, an OAuth-based open standard that gives each agent its own short-lived, scoped credential in place of a shared key.

## Summary

[[anthropic]] published this product update on claude.com on 2026-12-08. The page has no byline. Workload Authorization Grant (WAG) is a proposed IETF draft that builds on OAuth. Its co-authors come from Anthropic, Defakto, Okta, OpenAI, and Ping Identity.

The post says that authorization today often assumes a person behind each request. That works when an agent acts for one person. It fails when an agent works for a team, because the agent then often uses a shared API key or a service account.

## Key points

- **Problems of shared credentials.** Systems cannot tell which agent calls. Agents often get more access than they need. To cut off one agent, the team must replace the key for all of them. (see [[agent-identity-and-access]])
- **The flow.** (1) The agent platform gives the agent a short-lived credential. (2) The agent presents it to the target system's authorization server. (3) The server checks that a trusted platform issued it. (4) The server returns an access token, scoped to the agent's permissions.
- **Agent platforms issue WAGs.** [[claude-managed-agents]] issues them from a credential vault, so long-running agents reach MCP servers without stored API keys. Claude Tag has federated agent access, where admins pick the Slack channels that may reach a system.
- **MCP servers accept WAGs.** Each request is tied to a specific agent. (see [[model-context-protocol]])
- **Identity providers can sit between.** A server then trusts one company identity provider, not every agent platform.

## Notable claims & data

- Status at publication: public beta in Claude Tag; private beta in Claude Managed Agents, both hosted and self-hosted.
- Datadog and PostHog support WAG in their MCP servers. Defakto supports it as an identity provider. Okta is building support.
- CVS Health uses WAG between agents on Managed Agents and its internal MCP servers. Teams there build agents without an administrator who sets up each one by hand.
- The post gives no credential lifetime and no security measurements.

## Entities

[[anthropic]], [[openai]], [[claude-managed-agents]].

## Concepts

[[agent-identity-and-access]], [[model-context-protocol]], [[guardrails]].

## Connections

- [[openai-securing-persistent-agents-openclaw]] cited WAG as an emerging IETF draft in November 2026. This post is the first vendor implementation recorded in this wiki.
- Claude Tag's identity per channel: [[anthropic-agent-identity-access-model]]. WAG adds a standard way for the target system to check that identity.
- One identity per agent and short-lived tokens: [[anthropic-zero-trust-for-ai-agents]], [[openai-agent-security-enterprise]].
- Vaults and OAuth for MCP servers: [[anthropic-agents-production-systems-mcp]], [[anthropic-self-hosted-managed-agents]].

## Contradictions / open questions

- **Service accounts.** [[anthropic-agent-identity-access-model]] (2026-06-24) gives Claude Tag its own service accounts and says that revoking the identity cuts access at once. This post lists service accounts among the shared credentials that cause problems. The difference is sharing: the June design scopes accounts per channel. The post does not say whether WAG replaces those accounts.
- **Task scope.** WAG scopes access to the agent. OpenAI's white paper binds each token to a task and an initiating user ([[openai-agent-security-enterprise]]). The post does not say whether a WAG can carry a task or a user.
