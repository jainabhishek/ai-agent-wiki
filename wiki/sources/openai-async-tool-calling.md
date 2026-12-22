---
title: "OpenAI: Async tool calling (API guide)"
type: source
created: 2026-12-22
updated: 2026-12-22
author: OpenAI (API documentation)
date: accessed 2026-12-22
source_url: https://developers.openai.com/api/docs/guides/async-tool-calling
source_path: raw/openai-async-tool-calling.md
tags: [openai, responses-api, async-tools, tool-design, human-in-the-loop, long-running-agents]
---

# OpenAI: Async tool calling (API guide)

> The Responses API guide to tools that do not block the model: how results come
> back, how to add a wait tool, and how to ask the user a question while work
> continues.

## Summary

A normal function call pauses the model until the result arrives. With
`async: true` on a function or custom tool definition, the model keeps working. The
application still runs the tool and manages the job. It returns the result in a
later request, tied to the original `call_id`.

The guide then adds two tools that the application defines. A **wait tool** lets the
model say when it needs a pending result. An **ask-the-user tool** treats the user's
answer as a slow tool result. Neither is built into the API.

The guide says that async tools work with GPT-6 Astra "and later models". It does
not list the later models, so this page has no `models:` field.

## Key points

### Call and result
- The call item carries `async: true`. The output item is `function_call_output` or
  `custom_tool_call_output`.
- If other turns happen before the job ends, continue from the latest response ID.
  Keep the original `call_id` for the result.
- With streaming, start the job when its complete call item arrives.
- Background mode is a different feature. It runs the whole response
  asynchronously.

### Wait tool
- The wait tool is an ordinary synchronous function. The sample names it
  `wait_for_tasks`.
- Each async tool gets a `task_handle` argument. The model picks the handle, and the
  application maps it to the `call_id` and the job. Keep the map for the whole
  conversation, so that no handle is used twice.
- **Order matters.** Return each result on its original `call_id` first. Then return
  the wait tool's status. The model then has the results when it resumes.
- The wait tool returns status only. Use it only when the next step depends on a
  missing result. The application can also deliver results without it.

### Ask the user
- The sample tool is `request_user_input_async`. The application shows the question
  and keeps reading the response.
- Do not return an acknowledgment that the question was shown. The result is the user's answer.
- An async call does not hold a response open until the user replies. Tell the model
  to wait before a step that needs the answer.
- If a question is dismissed or times out, return an explicit no-answer result.

### Limits
- Async applies to function and custom tools that the application runs, not to
  hosted built-in tools.
- Do not use it with programmatic tool calling.
- In Multi-agent mode, do not combine async tools with parallel tool calls.

## Entities

[[openai]], [[openai-agents-api]]

## Concepts

[[tool-design]], [[tool-placement]], [[agent-harness]], [[context-engineering]],
[[human-agent-teams]], [[agent-orchestration]]

## Notable claims & data

- The guide gives no latency or quality figures.
- The samples use `gpt-6-astra` and tell the model never to invent a pending result.

## Connections

- Anthropic's counterpart is [[anthropic-async-tools]]. OpenAI marks a tool as async
  in its definition. Anthropic lets the application decide call by call.
- [[openai-time-awareness-async-input-agents]] uses the same ask-the-user tool in a
  full example with a deadline. This guide adds the wait tool and the order rule.
- [[anthropic-prompting-claude-fable-5-1]] recommends the same pair for subagents: a
  start tool that does not block, and a separate wait tool.
- First listed in [[openai-prompting-gpt-6-astra]] and [[openai-agents-api-guide]].
- [[openai-persistent-reasoning]] covers the case in which a late result arrives
  after a deadline.

## Contradictions / open questions

- [[openai-time-awareness-async-input-agents]] does not say which models support async
  tools. This guide answers for the Responses API: GPT-6 Astra and later. It does not
  cover the Agents API.
- The guide does not say what happens to a call whose result never arrives.
