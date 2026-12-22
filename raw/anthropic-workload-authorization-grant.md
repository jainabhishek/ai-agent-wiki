# Workload Authorization Grant: an open standard for secure agent access — Anthropic (claude.com articles) (raw capture)

> Source: https://claude.com/resources/articles/workload-authorization-grant
> Publisher: Anthropic (claude.com articles) · Date: 2026-12-08
> Author: none named
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed)
> Capture policy: agent-written paraphrase of a copyrighted page. It keeps the headings, numbers, and names; quotes are short.

Page labels: Category Product updates · Product Claude Managed Agents, Claude Tag · Reading time 5 min.

Launch: support for Workload Authorization Grant (WAG), an open standard on top of OAuth. Agents reach tools and systems with a traceable identity and scoped access. Anthropic co-authored it. Claude Tag and Claude Managed Agents support it in beta.

## Agents need their own credentials (for scalable, secure access to systems)
- Authorization often assumes a person behind each request. That fits an agent acting for one person. It fails for team and organization agents, which often share an API key or service account.
- Problems of shared credentials: systems cannot identify the calling agent; agents often hold more access than needed; cutting off one agent means a new key for all.
- With WAG: the platform (such as Claude Tag or Claude Managed Agents) gives each agent its own short-lived credential. The agent presents it to the system's authorization server. The server checks that a trusted platform issued it and returns an access token. No shared keys; access follows the agent's permissions.
- Result: each agent is traceable across systems, and revoking one does not affect other deployments.

## Agent platforms, MCP servers, and identity providers add support
- Agent platforms issue WAGs. Claude Managed Agents issues them from a credential vault, so long-running agents reach MCP servers without stored API keys. Claude Tag calls its version "federated agent access": admins pick the Slack channels that may reach a system.
- MCP servers accept WAGs and tie every request to a specific agent. The MCP servers of Datadog and PostHog support WAG. Datadog's own agents, built on Claude Managed Agents, sign in to its MCP server with WAG.
- Identity providers sit in between, so a server trusts one company identity provider instead of each agent platform. Defakto, an agentic IdP, supports WAG today; Okta is building support.
- CVS Health connects agents on Claude Managed Agents to internal MCP servers with WAG. It is part of the company's supported reference architecture, so teams build agents without an administrator configuring each one by hand.

## Built as an open standard
WAG is a proposed IETF draft. Co-authors come from Anthropic, Defakto, Okta, OpenAI, and Ping Identity.

## Getting started
- Claude Tag: public beta. Claude Managed Agents: private beta, on request, for hosted and self-hosted deployments.
- MCP server builders can accept WAGs from Claude Managed Agents, or support any platform through the MCP protocol extension.
- The specification is developed on GitHub.
