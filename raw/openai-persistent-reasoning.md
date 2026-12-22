# Persistent reasoning — OpenAI (API docs guide) (raw capture)

> Source: https://developers.openai.com/api/docs/guides/persistent-reasoning
> Publisher: OpenAI (API documentation) · Date: none on the page; accessed 2026-12-22. The OpenAI API changelog dates the feature 2026-12-11 (beta, `gpt-6.3-astra`).
> Captured: 2026-12-22 via curl of the page's .md export (condensed)
> Note: agent-written capture. It keeps headings, parameters, item types, and limits, and paraphrases the prose. The page is mostly code in bash, TypeScript, Python, Go, Java, and Ruby; this capture describes the code and does not copy it. The date comes from the changelog page (https://developers.openai.com/api/docs/changelog), not from this page.

## (Intro)

- Persistent mode gives GPT-6.3 Astra more time on one task than it would normally take, even at `max` reasoning effort. The model questions its assumptions and carries lessons from one attempt into the next.
- Astra can work for up to 24 hours. Example uses: code migrations, game development, and watching long-running jobs.
- Status: beta, Responses API, subject to change.

## Using persistent reasoning

- Set `reasoning.experimental.persistent.deadline` to `"24h"`, "the only supported value". Add the hosted `clock` tool (`type` `clock`). Leave reasoning effort unset.
- Sample: `model` `gpt-6.3-astra`, `background` true, and a request for an 11-week soccer schedule for 12 teams with balanced home and away games.

## Persistent reasoning versus reasoning effort

- Use a fixed effort or persistent reasoning, never both in one request.
- High effort makes the model spend more reasoning tokens on a task. Persistent reasoning lets the model manage its time over repeated attempts and checks before the deadline.
- Best fit: tasks with progress that the model can judge itself. Examples: design refinement, schedule conflicts, and tests of a solution against each constraint.
- Sample pair: the same leap-year fix sent once with `effort` `"high"`, and once with `deadline` `"24h"` plus `clock`.
- Background mode works. Time in the queue counts toward the deadline.
- Token use and cost can go up. The page suggests comparing output quality and token usage against an effort setting before you use it at scale.

## Steer the model while it works

- Mid-turn steering works over WebSockets (`response.steer` with `previous_response_id`).
- A steering message sent mid-turn does not extend the deadline. If it arrives after the turn has finished, it starts a new turn with a fresh 24-hour window.
- Minimum SDK versions for the sample: `openai` 7.73.0 (TypeScript), openai-go v4.6.0, openai-java 5.1.0.
- The API sends `response.steer.accepted` when it queues the update. The next `response.created` event carries the new response ID.

## Read timing items

- `reasoning_deadline`: the absolute UTC cutoff plus a `reason`.
- `current_time_reminder`: the current time.
- `clock_call` and `clock_call_output`: the model checked the hosted clock. Both share a `call_id`, and the application sends no result for them.
- Sample: a turn starts at 14:00 UTC on December 7. At 14:20 the model has 23 hours and 40 minutes left.

## Manage a deadline across requests

- Each continuation repeats the original `reasoning` settings and `tools`, `clock` included. Ways to supply history:
  - **Stored response:** set `previous_response_id` and send only the new input. Repeat any top-level `instructions` that still apply.
  - **Stateless HTTP:** `store: false`, with `reasoning.encrypted_content` in `include` from the first request. Append every output item in order: timing items, encrypted reasoning, assistant `phase` values, tool calls, and results.
  - **WebSocket:** with `store: false`, the latest ID works on the active connection. After a reconnect or `previous_response_not_found`, leave out `previous_response_id` and replay the history.
- A remote MCP server that needs authentication gets a current token in the `authorization` field on every request. The API does not store it, and a deadline does not extend the token's life.
- Crash safety: an application can fail after a function changes an external system but before it saves the result. For sensitive actions, check that the approval covers the current arguments. Record the operation and its `call_id` in durable storage before the function runs, and save the result when it completes.
- Recovery: reuse the saved result with the same `call_id`. If the function may have succeeded and nothing was saved, check the external system before a retry.

| Event | Deadline | Reason |
|---|---|---|
| Persistent reasoning is enabled | Starts a 24-hour window | `activated` |
| The user starts a new turn after the final answer | Renews for 24 hours | `turn_start` |
| `configuration_update` sets persistent reasoning again | Renews for 24 hours | `updated` |
| A tool result or instructions arrive while the model works | Keeps the cutoff | no new item |
| Work resumes after compaction | Keeps the cutoff | `activated` |

- After compaction, `activated` can appear again with the same `deadline`. It does not grant another 24 hours.

### Renew a deadline before the model finishes

- Append a `configuration_update` item with the same persistent setting to `input`, after the tool result. The API answers with a `reasoning_deadline` item whose `reason` is `updated`.

## Handle an expired deadline

- Time spent waiting for tools counts. A running step may finish late. If the cutoff passes before the next step starts, `status` is `incomplete` and `incomplete_details.reason` is `reasoning_deadline_exceeded`. In a stream, the event is `response.incomplete`.
- If a tool is called at hour 23 and the result comes back at hour 25, the API returns HTTP 400. Setting `"24h"` again at the top level does not renew. Send the tool result followed by the `configuration_update` item in one `input` array.
- Clients and proxies can time out earlier. Background mode with polling avoids that.

## Limitations

- Not supported with the Conversations API, the `truncation` parameter, or multi-agent in the Responses API.
