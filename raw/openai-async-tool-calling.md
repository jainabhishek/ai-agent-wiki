# Async tool calling — OpenAI (API docs guide) (raw capture)

> Source: https://developers.openai.com/api/docs/guides/async-tool-calling
> Publisher: OpenAI (API documentation) · Date: none on the page; accessed 2026-12-22
> Captured: 2026-12-22 via curl of the page's .md export (condensed)
> Note: agent-written capture. It keeps headings, parameter names, and limits, and paraphrases the prose. The page is mostly code in TypeScript, Python, Go, Java, and Ruby; this capture describes the code and does not copy it. The samples use the model ID `gpt-6-astra`.

## (Intro)

- The model can call a tool and keep working before the result exists. Uses: start slow lookups early, answer independent parts of a request, and hand over results when the application has them.

## How async tools work

- A normal function call pauses the turn until the tool responds. `async: true` on a function or custom tool definition removes that pause.
- The application still runs the tool. OpenAI does not take over execution and does not manage background jobs.
- This is not Background mode, which generates the whole response asynchronously.
- The output goes into a later Responses request. The original `call_id` ties it to the call.

| Tool type | Call item | Output item |
|---|---|---|
| Function | `function_call` | `function_call_output` |
| Custom | `custom_tool_call` | `custom_tool_call_output` |

## Call an async tool

- The call items in `response.output` also carry `async: true`.
- Sample: a `get_weather` function (demo data for Paris) with `async` and `strict` set to true. The request asks for the weather plus an independent packing question. The instructions tell the model to start the lookup, answer the other part without waiting, and never invent the result.
- Sample flow: read the call; if it is async, start the job in a worker; print the first answer; do other turns; then send a `function_call_output` with the original `call_id` and `previous_response_id` set to the latest response. If the call is not async, finish the tool first.
- One response can hold both the async call and an answer. If other turns happen first, continue from the latest response ID and keep the original `call_id`.
- With streaming, start the job as soon as its complete call item arrives, and keep reading the response.

## Add a wait tool

- With a wait tool, the model decides when it needs a pending result. Example: start two price lookups, do something independent, and wait only when it is time to compare.
- Add a `task_handle` argument to each async tool. The model picks the handle. The application binds it to the `call_id` and the running job. Handles stay unique for the whole conversation, completed tasks and repeated lookups included.
- The wait tool is an ordinary synchronous function: leave out `async` or set it to `false`. The application owns its schema and behavior. `wait_for_tasks` is not built into Responses.
- Sample definitions: `lookup_price` (`async: true`; parameters `sku` and `task_handle`) and `wait_for_tasks` (parameter `task_handles`, an array of strings). The wait tool's description says that results arrive on their original calls, that it returns status only, and that the model must not wait again for results it already has.

### Register each job

- Register and start each job before handling a wait that depends on it. Calls can arrive together or in different responses.
- Sample registry: `widget_price_1` → `call_widget`; `gadget_price_1` → `call_gadget`. The wait call has its own ID, `call_wait`.
- Keep the registry for the full conversation, so that a finished task's handle is not reused.

### Deliver results before wait status

- Look up the requested handles and await only those jobs. Return each new result on its original `call_id` first. Then return the status on the wait call's own `call_id`. The model then has the results when it resumes.
- Sample outputs: `price_cents` 1200 and 1500, `currency` USD, then `status` `completed` with `completed_task_handles`.
- Each continuation sets `previous_response_id` to the latest response and repeats the tools and instructions.
- The application may also deliver results as they finish, with no wait call. The wait tool is only for a next step that depends on a missing result.

## Add a tool to ask the user for input

- The model can put a question to the user through an async tool and do independent work meanwhile.
- The application displays the question, and the reply becomes the tool result. `request_user_input_async` is also not a built-in tool. Sample parameters: `question` and `task_handle`.

### Display the question

- When the complete call item arrives, register the `task_handle` and `call_id`, then show the question. Keep it in the same registry as the wait tool, and keep reading the response.
- Do not return an acknowledgment that the question was shown. The tool result is the user's answer.

### Return the user's answer

- Send the answer as a `function_call_output` on the question's original `call_id`. If the model is waiting on that handle, return the answer before the wait status.
- An async call does not hold a response open until the user replies. Tell the model to do independent work, and to wait before a step that needs the answer.
- If the application lets a question be dismissed or time out, return an explicit no-answer result, so that the model can choose what to do.

## Compatibility

- Supported by GPT-6 Astra "and later models".
- Works for function and custom tools that the application runs. It does not work for hosted built-in tools.
- Use direct tool calls. Do not set up async tools for programmatic tool calling.
- In Multi-agent mode, do not combine async tools with parallel tool calls.
