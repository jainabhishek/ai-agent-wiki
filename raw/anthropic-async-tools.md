# Keep agents working while they wait for tools — Anthropic (claude.com articles) (raw capture)

> Source: https://claude.com/resources/articles/async-tools
> Publisher: Anthropic (claude.com articles) · Date: 2026-12-09
> Author: none named
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed)
> Capture policy: agent-written paraphrase of a copyrighted page. It keeps the headings, numbers, and names; quotes are short.

Page labels: Category Product updates · Product Claude Platform, Claude Managed Agents · Reading time 3 min.

Launch: async tools are generally available in the Messages API. They also work in Claude Managed Agents, itself in public beta. One slow tool no longer blocks the rest of the task.

## How async tools work
- Before: Claude waits for each tool result before it goes on. Now: the application tells Claude that a result will come later, and Claude does other work.
- Example: a 20-minute test suite plus unrelated release notes. The application reports that the tests are still running; Claude writes the notes; the application later sends the results, and Claude can look into failures.
- Good uses: test runs, analysis of large datasets, search over many documents, provided that Claude has other work meanwhile.
- Existing tool definitions stay the same. The application decides per call which results come later.
- In Claude Managed Agents, async tools are switched on at session creation. Claude and its subagents then keep working while their tools run, and Claude can answer user messages in the meantime.

## Getting started
- Models: Claude Opus 4.8 and newer.
- Messages API and Claude Managed Agents: Claude Platform, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed).
- Messages API only: Amazon Bedrock, Claude Models on Google Cloud (Google managed), Microsoft Foundry.
- Details are in the async tools documentation (linked page, not captured here).

## Addendum: Claude Platform release notes, entries of December 9, 2026
> Source: https://platform.claude.com/docs/en/release-notes/overview · Captured: 2026-12-22 (condensed)

- Messages API: the application answers a slow call at once with a `tool_result` block that has `status: "running"`, and sends the result when it is ready.
- A new wait tool is declared in `tools`. Claude calls it when nothing is left to do or say before a result arrives.
- Model check in code: `capabilities.async_tools.supported` in the Models API.
- Managed Agents (beta): set `async_tools` to `{"type": "enabled"}` when the session is created. The client then answers tool calls differently.
