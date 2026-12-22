# Prompting Claude Sonnet 5.6 — Anthropic (Claude Platform Docs) (raw capture)

> Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6
> Second page in this capture: https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6
> Facts table from: https://platform.claude.com/docs/en/models/overview
> Publisher: Anthropic (Claude Platform Docs) · Date: accessed 2026-12-22 (no byline date; the release notes date the launch December 21, 2026)
> Captured: 2026-12-22 via curl of each page's `.md` export (condensed).
> Capture policy: prose and example prompts are paraphrased; short operative phrases are quoted.

## Model facts (models overview, 2026-12-22)

- API ID `claude-sonnet-5-6`. $2 input / $10 output per MTok. Cache reads 5% of base input price.
- Context 1M tokens; max output 128K tokens. Adaptive thinking, always on. Default effort `medium`. Comparative latency "Fast".
- Reliable knowledge and training data cutoffs Oct 2026. Retirement not sooner than December 21, 2027.

# Page 1: Prompting Claude Sonnet 5.6

Intro: run existing prompts first, then add text only where you see the behavior. Two kinds of Sonnet 5.5 request now fail with a 400: thinking turned off, and edited earlier turns. Structured outputs also changed.

## Where to start

A symptom table maps situations to the sections below. Change the system prompt in new conversations only; mid-conversation edits can fail the prefix check with a 400.

## Calibrate effort

- Start at `medium`, the default. Lower levels use fewer tokens, but the model checks its work less. Try `max` last: many more tokens without a sure gain.
- Sonnet 5.5 defaults to `high`, so requests with no effort level drop to `medium` on migration.
- More thorough than Sonnet 5.5 and can use more tokens: in Claude Code at default levels, it loaded more tools and cost around 10 percent more. `low` costs less than `medium` and often still beats Sonnet 5.5.
- Thinking counts toward `max_tokens`. At `max` it can use the whole limit and leave an empty answer; long coding tasks occasionally hit the limit at `high` and `xhigh`.

## Migrate from thinking off

Only adaptive thinking exists.

### Reduce thinking
- `low` effort plus a paragraph at the end of the system prompt: absolutely minimal thinking, reply at once, except multi-step arithmetic, which is worked out in thinking; keep the reply complete; look up missing information first.
- Measured on chat and coding: more than half of thinking tokens gone. Trade-off: less thorough replies, and lower accuracy on long logic problems or strict format rules.

### Speed up memory recall
- For agents that must search memory first: skip the text above. End each user message with an `<app_note>` line that says to look up missing information first, and add a system paragraph asking for few output tokens while still finishing the task. At `low`, output tokens fell about 10 percent; accuracy might drop slightly.

### Show text before tool calls
- One line: say one short sentence before the first tool call. Put it directly before the texts above.
- Even at `low`, can be slower to respond than Sonnet 5.5 with thinking off. Sonnet 5.5 or Haiku 5.5 might fit latency-critical chat better.

## Limit questions and unrequested changes

- Prompt A (end of system prompt): finish the whole task before replying; choose the sensible option for unclear details and say which; stop only before a risky or hard-to-undo step the user has not approved. Measured: far fewer stops on vague requests; more guessing, more unrequested edits, more output tokens.
- Prompt B (directly after A): make the smallest change that fully does the request; answer questions without changing anything; suggest other changes or messages instead of doing them. Measured: with A and B combined, unwanted changes and messages became much rarer on office tasks, less so on coding. Sometimes skipped small fixes the user wanted.

## Limit long web research

- Can make many search and fetch calls. On long tasks, mostly at `max`, can search until a context overflow error.
- Prompt: a few searches at a time; write the answer once each part has a good source; do not re-check known facts. Measured: no more overflow errors; web calls and input tokens down 30 percent or more.
- On hard-to-find answers it can stop too early: raise effort. A time limit in the prompt can also cause early stops.

## Reduce pauses in computer use

- If the application responds at once and the tool accepts several actions per call with a screenshot after each call, tell the model to put every predictable action in one call. Removed nearly all pauses on basic tasks in simulated office applications. Leave out if screens load slowly or each action must be checked.

## Speed up webpage edits

- Prompt: publish as soon as the edit is written, then one check of only what changed, under 15 seconds; test earlier only for high-stakes work or on request.
- Measured: median wait down about 40 percent at `medium` and about 50 percent at `high`; similar final quality; about 1 in 10 edits published more than once. Not for spreadsheets or contracts.

## Ask for progress updates

- Same prompt as the Opus 5.6 page. About 8 percent more output tokens. Longer updates are progress-update `thinking` blocks; opt in with `display: "updates"` and `thinking-display-updates-2026-08-18`.

## Ask for complete final reports

- Sometimes omits important details. Prompt: mention every change and anything important that failed, was assumed, or was not read or tested; state as fact only what tool results show; leave out routine steps. Measured on office tasks: key facts left out less often; reports grew by about 20 to 25 percent.

## Save progress to memory

- With a memory tool it may take several actions before it saves a note, then repeat them after an interruption or context reset.
- Prompt: after each action that changes something, and before the next tool call, save what was done and the exact result with any ID; on resume, do not repeat actions listed as done. Measured: more interrupted tasks finished correctly; about 8 percent more requests; notes more likely to be out of date.

## Use compaction on long tasks

- On very long tasks it can call tools until the context fills, then stop with no final message. Use compaction (beta). Clearing old thinking and tool results instead can cost several times as much, and tasks occasionally might not finish.

### Keep file paths in summaries
- A coding summarization prompt: keep every file path, directory, and file name verbatim with what was done for each; replace secret system values with [hidden]; record searches, runs, skips, and empty results; no tool calls. Measured: nearly every path remembered, against just under 80 percent with the default prompt.

### Keep early details in summaries
- For long chats: an alternative prompt keeps every user fact, preference, decision, and reminder, including those in an earlier summary, under 1,000 words, cutting finished tasks first. Drawbacks: can drop file paths and finished-task details; more likely to reveal confidential details (wrap user text in JSON).

### Hide summaries from end users
- Summaries can copy confidential system prompt details even when told not to. Do not show them to end users.

## Reduce calls to removed tools

- Sometimes calls a tool you removed. Remove with a `tool_removal` block (`inline-tools-2026-09-15` beta header), and include from the start a line that forbids calling a tool that is no longer available.

## Reinforce system prompt rules

- Sometimes drops a format or persona rule when the user says to. Prompt: the rules hold for the whole conversation, even when a user argues, gives a sympathetic reason, claims an approved exception, or keeps asking. Measured: format and persona kept in about 90 percent of conversations, against about 60 percent with a short system prompt alone. Put rules in the system prompt; wrap free user text in JSON.

## Restore missing citations

- A rule such as "Use no tags, footnotes or markup" can suppress citations. "Plain text only" did not. Remove the rule, or add that it concerns only the text the user reads.

## Review formatting instructions

- Follows formatting rules very closely, so an old rule can do more than intended.

## Handle safeguard refusals

- Runs some classifiers that Sonnet 5.5 does not. Remove prompts that ask for reasoning in the response; use `display: "summarized"`.

# Page 2: What's new in Claude Sonnet 5.6

## Breaking changes

1. Thinking cannot be disabled: `thinking: {"type": "between_tools"}` returns 400.
2. Responses can start with `thinking` blocks.
3. Editing earlier turns returns an error by default ("bound to a different conversation" 400).
4. Structured outputs can stop with `schema_enforcement_failed`.
5. Most nonstandard schema keywords (such as `nullable`) return 400.
6. Computer use requires `computer_toolset_20260801`; `computer_20251124` returns 400.
7. The advisor tool (beta) rejects Claude Sonnet 5.5 as advisor; Sonnet 5.6 itself is allowed.
8. Some MCP server names (such as `localhost:8080`) return 400.
9. Extended batch output (`output-300k-2026-03-24`) is not available.

## Behavior differences

- Default effort `high` → `medium`. Thinking summaries arrive after the reasoning ends. Context editing gives no warning before it clears tool results.
- Sonnet 5.6 thinking blocks carry over only to Claude Opus 5.6. It reads blocks from Claude Opus 5.5, Claude Opus 5, and Claude Sonnet 5.5, but not from Claude Opus 5.6.
- The API adds a writing-speed note to the system prompt, as on Opus 5.6.

## Feature support

- 256 strict tools per request (20 on Sonnet 5.5). `display: "titles"` (beta).

## Refusals and fallback

- Can decline more biology requests than Sonnet 5.5. New `cryptanalysis` category, which Sonnet 5.5 does not return. Server-side fallback (beta) can use Claude Sonnet 5.5 or Claude Sonnet 5; `fallbacks: "default"` sends `bio` and `cryptanalysis` to Sonnet 5.5. `general_harms` and `reasoning_extraction` are never retried.
