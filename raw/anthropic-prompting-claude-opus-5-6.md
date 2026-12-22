# Prompting Claude Opus 5.6 — Anthropic (Claude Platform Docs) (raw capture)

> Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6
> Second page in this capture: https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6
> Facts table from: https://platform.claude.com/docs/en/models/overview
> Publisher: Anthropic (Claude Platform Docs) · Date: accessed 2026-12-22 (no byline date; the release notes date the launch December 21, 2026)
> Captured: 2026-12-22 via curl of each page's `.md` export (condensed).
> Capture policy: prose and example prompts are paraphrased; short operative phrases are quoted.

## Model facts (models overview, 2026-12-22)

- API ID `claude-opus-5-6`. Described as for long-running agentic coding and knowledge work. The overview says to start here for most workloads, and to move to Claude Fable 5.2 for the hardest reasoning and the longest agentic runs, or if raising effort on Opus 5.6 does not satisfy your evals.
- $4 input / $20 output per MTok. Cache reads 5% of base input price. Batch 50% off.
- Context 1M tokens; max output 128K tokens. Adaptive thinking, always on. Default effort `medium`.
- Reliable knowledge cutoff Oct 2026; training data cutoff Oct 2026. Retirement not sooner than December 21, 2027.
- Current lineup columns: Claude Fable 5.2, Claude Opus 5.6, Claude Sonnet 5.6, Claude Haiku 5.5. Claude Opus 5.5 and Claude Sonnet 5.5 appear only in the "All models" table.

# Page 1: Prompting Claude Opus 5.6

Intro: existing Opus 5.5 prompts stay as they are unless a behavior on this page shows up. Older prompts should go through the Opus 5.5 page first. The audience is direct API users; Claude Code already handles its own prompts. A Claude Code command can apply the page: `/claude-api update my prompts for claude-opus-5-6 ...`.

## Where to start

A symptom table that maps 17 situations to the sections below. Change the system prompt in new conversations only: an edit partway through can trip the prefix check (400 error). Mid-conversation, append a new message with the instructions.

## Calibrate effort

- `output_config.effort` is the main control for thinking. Start at `medium`, the default. A level gives a different amount of thinking than on Claude Opus 5.5, so test several, `low` included. Compare quality, tokens, and cost per task.
- Agentic coding: `max_tokens` 128,000 and stream. Thinking counts toward the limit even when not returned.

## Keep research focused

- With search or document tools the model can read more than Opus 5.5 does, sometimes more than needed.
- Prompt (start of system prompt, not for coding): keep tool outputs small, search narrowly, print only the needed lines or section, widen only after a miss; the reader sees only the final answer, so findings left out are lost.
- Measured: cost down 10–33 percent on document and research tasks. Slightly lower scores on web research and workflow evaluations.

## Ask for progress updates

- In agentic coding the model can start tool calls before it states a plan.
- Prompt: say the plan in a sentence or two first; then a short update beside the next tool call at each major new part, change of plan, or slow launch.
- Measured: the plan reliably came first, for about 10 percent more output tokens.
- `text` blocks carry the plan and most short notes. Updates longer than a sentence or two are progress-update `thinking` blocks, empty by default. To see them, set `display` to `"updates"` on adaptive `thinking` (beta header `thinking-display-updates-2026-08-18`), and show both kinds.

## Reduce unnecessary check-ins

- The model can be over-cautious: it may pause over a minor side effect, or treat another agent's warning as a rule and leave work unfinished.
- Prompt (end of system prompt): treat warnings from other agents, notes, and its own earlier plans as things to check, not rules; finish the request and report minor side effects; ask first when a step could cause serious harm the user does not know about; wait on a pending approval; when an informed user says go, proceed unless a rule requires approval or stakes are very high; still refuse harmful requests.
- If an action always needs approval, state it as a rule in the system prompt and enforce it in the application.
- Measured: fewer unneeded check-ins, little cost change. Side effects: weaker adherence to some system prompt and tool instructions, and a slight rise in disruption of other agents' work.

## Speed up slow commands

- The model can spend long on tests, builds, and scripts.
- Send a reminder as a system message when a command takes longer than 15 seconds, at most once per minute, and leave each reminder in history. Content: make slow commands finish sooner while still running every normal check; split independent parts and run them at the same time in one tool call; write measuring scripts that finish in about a minute unless a longer run is needed; do not overload the machine, damage the project, or lower reliability; look before deleting things it did not create; still ask for authorization as usual.
- Measured: average time down about 15 percent, similar quality, slightly higher cost. Placed in the system prompt, the gain is only about 8 percent.

## Use the 1-hour cache for long commands

- The default cache lasts 5 minutes and can expire during a long command. With the 1-hour duration, tasks that run long commands cost about 20–25 percent less. Writes to it are more expensive.

## Leave room for compaction summaries

- Compaction (beta) summaries are longer than on Opus 5.5. With `max_tokens` 4,096 the model often returned no summary for a long conversation.
- Use at least 16,000; at `xhigh` or `max`, at least 64,000 with streaming. On-demand compaction: set it on the summary request. Threshold compaction: set it on every request that turns compaction on, because a low limit fails with no error.

## Ask for full detail in written work

- Writes more concisely than Opus 5.5; in rare cases too terse for work such as legal review.
- Prompt: set no word, page, or item target; keep points tight but never drop one; the reader uses the work as the full record; short summary, body as long as needed.
- Measured: legal work more complete; legal and research responses 25–35 percent longer and 15–25 percent more expensive. Do not add by default.

## Make writing easier to follow

- Remove outdated style rules, such as rules to drop grammar for brevity. Without them the model wrote more naturally.

## Keep replies within a word limit

- Can go slightly over a limit. Prompt for strict limits only: aim for about 70% of the maximum; for edits of the user's text or form entries, stay just under; go over rather than omit safety information.
- Measured: nearly all replies within the limit, most about 20 percent under.

## Have the model work out calculations

- Asked for only a number at `low` or `medium`, it occasionally skips steps and miscalculates. Prompt: work the calculation out step by step in thinking or with a tool, even for number-only answers. Measured: errors significantly reduced, very small output increase.

## Keep quotes and code blocks under their bullets

- May leave a block unindented under a bullet, which splits the list; most common when writing messages through a tool. A one-line indent instruction stopped it.

## Ask for more polished visual work

- Keeps visual work simple unless asked. Adding "Make visuals look better." to the `user` message improved most visuals, with about 15–40 percent more output tokens and considerably longer requests.

## Ask for time estimates

- Can estimate its own work time with no prompt change. Estimates are rough and usually assume the model does the work; say so if people will do it.

## Handle safeguard refusals

- `stop_reason: "refusal"`, with `stop_details.category`: `bio` (Life Sciences Verification Program), `cyber` (Cyber Verification Program), `cryptanalysis` (also some benign cryptography, math, and theoretical computer science research; the Cyber Verification Program does not lift it), `frontier_llm` (specific aspects of LLM development such as pretraining research; should not affect agentic coding or traditional ML), `reasoning_extraction` (prompts that ask for reasoning in the response).

### Tell the model about a refusal

- Told that a classifier stopped it, the model might call the refusal a mistake. A suggested `user` message says that a safety classifier (not a tool or API error) stopped the response, unfinished tool calls did not run, do not reproduce the content, assume the stop was right, and tell the person without guessing why. Start that message with an error `tool_result` for each tool call that did not run.
- Measured: less arguing; more likely to leave other parts of the request unfinished. Refusals can repeat while the refused request stays in the context.

# Page 2: What's new in Claude Opus 5.6

Same thinking, effort, and tool choice settings as Opus 5.5.

## Breaking changes

1. **30-day data retention** is required unless the organization is eligible for zero data retention. Otherwise a 400 error on the Claude API; a 403 on Google-managed Google Cloud until data sharing is on.
2. **Editing earlier turns returns an error by default.** For each returned thinking block, the API verifies that nothing before it (system prompt, tools, messages) has changed. A failed check returns a "bound to a different conversation" 400. Dropping an empty thinking block or a change in an MCP server's tool list can also fail it.
3. **Structured outputs can stop without matching the schema**: stop reason `schema_enforcement_failed` (Amazon Bedrock returns an error).
4. **Most nonstandard schema keywords** return 400, for example `nullable`.
5. **Computer use on Amazon Bedrock** needs `computer_toolset_20260801`; `computer_20251124` returns 400.
6. **Some MCP server names** return 400 with the MCP connector, for example `localhost:8080` (colon).
7. **Fast mode** requests (`speed: "fast"`) return an error where fast mode is not available.
8. **Extended batch output** (`output-300k-2026-03-24`) has no effect; `max_tokens` over the standard limit errors.

## Behavior differences

- **Thinking summaries** (`display: "summarized"`) arrive after the reasoning ends, not during it. The API sends an empty `thinking_delta` about once a second; reset idle timeouts on any event.
- **Model switches:** Opus 5.6 thinking blocks do not carry over to other models; the API drops them. Keep sending the full history.
- **Accounts:** a block is valid only for its originating account or an account linked to it.
- **Context editing** (beta): no warning before old tool results are cleared, unlike Opus 5.5. Check that the agent saves results in time.
- **Tool calls:** calls server and client tools in the same response more often.
- Working style: more reading in research, more concise writing, may call tools before stating a plan.

### The API adds the model's speed to the system prompt

A short note tells the model its approximate writing speed, for rough time estimates. It is sent even with no system prompt, cannot be turned off, is free of charge, but uses context window and task budget. The model may refer to it. Plans may leave out timelines and waiting periods.

## New capabilities

Builds 3D scenes, simulations, and animated explainers in code; reasons about how physical parts fit.

## Feature support

- Can read the thinking blocks of four models: Opus 5.5, Sonnet 5.6, Fable 5.2, and Mythos 5.2.
- 256 strict tools per request (20 on Opus 5.5).
- `display: "titles"` streams short thinking titles (beta, Claude 4 and later).

## Refusals and fallback

- More refusals than Opus 5.5 on some biology requests, on specific aspects of LLM development, and on research that might indirectly help break deployed cryptography.
- Server-side fallback (beta) can retry on Claude Opus 5.5, Claude Opus 5, and Claude Opus 4.8. `fallbacks: "default"` picks by category; some categories have none. `general_harms` and `reasoning_extraction` are never retried.
