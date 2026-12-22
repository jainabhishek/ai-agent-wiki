---
title: "Anthropic: Skills over MCP, Tasks, Elicitation, and File Uploads"
type: source
created: 2026-12-22
updated: 2026-12-22
author: unknown (Anthropic)
date: 2026-11-24
source_url: https://claude.com/resources/articles/skills-over-mcp-tasks-and-more
source_path: raw/anthropic-skills-over-mcp.md
tags: [mcp, skills, tasks, elicitation, file-uploads, tool-search, product-update]
---

# Anthropic: Skills over MCP, Tasks, Elicitation, and File Uploads

> Launch post for four MCP features in Claude: servers can ship skills, run long work in the background, ask the user for input, and receive files.

## Summary

[[anthropic]] published this product update on claude.com on 2026-11-24. The page has no byline. An update dated 2026-12-18 says that Skills over MCP is now generally available. The original introduction still calls it a public beta.

The post says that Claude can now work with a server more as it works with another agent. Claude learns from the server, delegates to it, and exchanges input and files. The features belong to the open MCP spec or to its extensions, so other compatible clients can support them.

## Key points

- **Skills over MCP.** Tool names and descriptions say what a server can do, but not how to handle a use case. A server can now publish skills next to its tools. Claude loads a skill only when it needs it. Skills update with the server, and users install nothing extra. A skill can be a playbook for one account or organization. (see [[agent-skills]])
- **Tasks.** A server can run slow operations, or a full agent loop, while Claude continues and picks up the result later. (see [[agent-orchestration]])
- **Elicitation.** A server can pause a call, ask the user through a form or a link, and then continue. Supabase confirms costs and destructive SQL. Railway asks before it removes a service. GitHub makes the user type a repository's name before an agent deletes it. (see [[guardrails]])
- **File Uploads.** This extension sends files such as PDFs, spreadsheets, and images to a server, and the files stay out of the context window. (see [[context-engineering]])
- **Enterprise Managed Auth.** This extension lets admins authorize a supported server once. Users then connect automatically. (see [[agent-identity-and-access]])

## Notable claims & data

- Skills over MCP is on by default for Pro, Max, and Ultra plans. It is off by default for Team and Enterprise plans.
- Tasks and Elicitation are generally available to Pro, Max, and Ultra users of Claude and [[claude-code]], and are rolling out to Team and Enterprise. File Uploads is "rolling out soon".
- MCP has over 700 million monthly SDK downloads. There are over 10,000 MCP connectors for Claude.
- Tool search can cut the context for tool definitions by over 85% in setups with several servers.
- The latest MCP spec is stateless. The Agentic AI Foundation hosts the standard.
- Users of the features include Shopify, HubSpot, and Atlassian (skills) and ZoomInfo (Tasks). Carta's skill support was "coming soon".

## Entities

[[anthropic]], [[claude]], [[claude-code]].

## Concepts

[[model-context-protocol]], [[agent-skills]], [[tool-design]], [[context-engineering]], [[guardrails]].

## Connections

- [[anthropic-agents-production-systems-mcp]] (2026-04-22) said that an MCP extension to deliver skills from servers was in progress. This post ships it. The same earlier post reported 300M+ monthly SDK downloads.
- The 85% tool-search figure comes from [[anthropic-eng-advanced-tool-use]].
- Async tools solve the same wait at the API level, where the application defers the result: [[anthropic-async-tools]].
- A skill that ships with its server is an alternative to a plugin: [[anthropic-complete-guide-building-skills]].

## Contradictions / open questions

- **Availability on one page.** The introduction says public beta, and the update and the later section say generally available. The later statement (2026-12-18) is current.
- **Trust in skills from servers.** The post does not say how Claude treats instructions in a skill from a third-party server. A server can update a skill without a new install, so an audited skill can change. (see [[prompt-injection]])
