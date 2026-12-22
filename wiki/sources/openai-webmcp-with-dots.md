---
title: "OpenAI: Web-based agent collaboration with dots (WebMCP)"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Vik Bomma, Kevin Alwell (OpenAI)
date: 2026-12-21
source_url: https://developers.openai.com/blog/webmcp-with-dots
source_path: raw/openai-webmcp-with-dots.md
tags: [openai, dots, webmcp, agent-to-agent, personal-agents, tool-design, authorization]
---

# OpenAI: Web-based agent collaboration with dots (WebMCP)

> A design for two agents from different owners: a customer's assistant (a "dot") and
> a website's agent finish a booking over two visits through one WebMCP tool.

## Summary

The post is for website owners whose visitors now include assistants. The example is
a customer who wants an appointment on Thursday after 5 p.m. with no fee. The first
visit finds nothing. The next day the customer's dot returns, a slot is open, and the
dot books it on the customer's terms.

The site exposes one tool, `message_agent`, through WebMCP, which the post calls a
"proposed" browser API. The tool reaches the same agent that customers chat with. The
site keeps control of its schedule and booking services. The customer's limits travel
with the dot, and the site checks them at checkout.

The post describes a scripted browser test. It gives no measured results and names no
model.

## Key points

### Interface
- **One conversational tool, not many.** The dot does not need to know how the site
  stores appointments. The site's agent picks from its own approved tools.
- The live schedule is read-only for the site's agent. The booking service verifies
  permission itself.
- `conversation_id` is optional, because the first call has none. The server returns
  one, and the dot sends it on the next visit.
- **The ID is not a credential.** It says which conversation to look up. The server
  must still verify that this dot may access it.

### Answers that support a second visit
- "No evening appointments" could mean this week or always. "This Thursday evening is
  full" tells the dot that a later check may succeed.
- Save the request, so that the dot can ask only for the change.

### Authorization and retries
- At checkout, the site verifies that the customer authorized a booking on these
  terms. If a fee now applies, the dot must ask the customer.
- The site or the dot's settings may still ask for confirmation when the terms match.
- If the dot retries, the site returns the same booking and does not make a second
  one.

### Measurement
- First watch a dot try the task on the site as it is. Completion rate shows how often
  it succeeds, and the conversation shows where it got stuck.
- Then run an A/B test that adds WebMCP for that one exchange. A registered tool may
  go unused, so check that the dot can find it, call it, understand the reply, and
  follow up.
- A completed booking can still be a failure. Also check that the dot kept to the
  customer's terms, and that a retry made no duplicate booking or charge.

## Entities

[[openai]]

## Concepts

[[model-context-protocol]], [[tool-placement]], [[tool-design]],
[[agent-identity-and-access]], [[guardrails]], [[agent-orchestration]],
[[agent-evals]]

## Notable claims & data

- Other uses that the post names are billing questions and insurance quotes.
- Suggested metric: of the customers with no opening on the first visit, the share
  that booked within a week.

## Connections

- [[openai-automating-repetitive-work-codex]] uses WebMCP for browser-side tools with
  no server. Here the WebMCP tool is a front door to an agent on the site's server.
- [[openai-time-awareness-async-input-agents]] compares its personal agent to a dot.
  That post covers one agent and its user. This one covers an agent and another
  owner's agent.
- [[anthropic-anatomy-of-commerce-agents]] covers the site's side of the exchange: a
  commerce agent with memory and with safety in the harness.
- The checks at checkout match the rule in [[anthropic-zero-trust-for-ai-agents]]:
  authorize each step again when agents delegate to each other.

## Contradictions / open questions

- [[model-context-protocol]] says that WebMCP keeps data where the app already handles
  it, based on a client-side app. That does not hold here, because each message goes
  to the site's server.
- The post does not say how a site proves that a dot acts for a given customer. It
  states the requirement and gives no protocol.
- The site's reply is untrusted text for the dot, and the dot's message is untrusted
  text for the site. The post does not discuss [[prompt-injection]].
