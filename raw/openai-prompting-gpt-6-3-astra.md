# Using GPT-6.3 — OpenAI (API docs) (raw capture)

> Source: https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra
> Also captured: https://developers.openai.com/api/docs/models/gpt-6.3-astra and https://developers.openai.com/api/docs/models
> Publisher: OpenAI · Date: accessed 2026-12-22 (no byline date; the API changelog dates the model Dec 11, 2026)
> Captured: 2026-12-22 via curl of each page's `.md` export (condensed).
> Capture policy: prose and example prompts are paraphrased; short operative phrases are quoted.

## Models overview (2026-12-22)

- Featured models: GPT-6.3 Astra (flagship, complex reasoning and coding), GPT-6.2 Sol (everyday work, balance of intelligence and cost), GPT-6.1 Terra (visual reasoning, computer use, writing), GPT-6 Luna (focused, high-volume tasks).
- GPT-6.2 Astra appears only in the full catalog list.

## Model page: GPT-6.3 Astra

- Model ID `gpt-6.3-astra`. Input: text, image, audio. Output: text.
- 1,050,000 context window; maximum input 922,000; output up to 128,000 tokens; knowledge cutoff May 18, 2026.
- Reasoning effort: `low`, `medium`, `high`, `xhigh`, `max`. Omit effort with persistent reasoning.
- Standard price per 1M tokens (short context): input $8, cached input $0.4, cache writes $10, output $40. Cache write covers 30 minutes; a 12-hour cache write costs $20.
- Above 272,000 input tokens the long-context rate applies to the whole request: input $16, cached $0.80, output $60, cache writes $20 (30 minutes) or $40 (12 hours).
- Batch: half the Standard rate. Fast mode: twice. No Ultrafast mode. No fine-tuning or predicted outputs.
- Tools in the Responses API: web_search, video_read, file_search, image_generation, code_interpreter, hosted_shell, apply_patch, skills, computer_use, mcp, tool_search.

# Guide: Using GPT-6.3

Positioned for coding, visual design, and professional work, with "less back-and-forth".

## What's new

1. **Persistent reasoning.** More time on one task than even `max` effort would spend. The model questions its assumptions and learns from each attempt. Up to 24h.
2. **Audio understanding.** Native audio input; no transcription needed. Picks up tone and background sounds.
3. **Video understanding.** Reads video files agentically, at varying frame rates.

## Migrating from GPT-6.2 Astra

- In Codex: `$openai-docs migrate this project to gpt-6.3-astra`.
- For API use (Responses or Agents), change the model name. Most other settings, tools, and reasoning effort can stay. No Pro mode and no Ultrafast mode.
- Pro mode: remove `mode: "pro"` from `reasoning`.
- Ultrafast in the Responses API: change `service_tier` from `"ultrafast"` to `"fast"`, or omit it.
- Ultrafast in the Agents API: change the tier in the same request as the model; omission keeps `"ultrafast"` and the update fails. Saved agent: `service_tier` `"fast"` or `"auto"` (new sessions only). Existing session: `agent.service_tier` `"fast"` or `null`.
- Test on representative inputs with your own evals.

## Prompting best practices

Begin from the current prompt. Delete broad formatting, coding-style, and frontend instructions one by one. Keep the conventions, design requirements, and output formats that the application needs. Compare each change on the same tasks at production reasoning settings. The excerpts come from the Codex system prompt.

### Independent judgment
Let the model reconsider its advice and challenge assumptions that conflict with the evidence. Prompt: weigh a user's challenge on its merits; defend sound reasoning; investigate when unsure; admit and correct a specific mistake.

### Task completion
For unsupervised tasks, define how to verify the result and let the model try different approaches. It should ask before it delivers something other than what was requested. When only one part is blocked, it completes the others and explains the gap. Prompt: if the chosen approach creates an obstacle, change the approach within scope and continue, unless the user's instructions, a policy, or a real technical dependency requires the stop.

### Progress updates
Say how often and what to report: plan up front, key findings, changes of direction. Skip routine updates while waiting. Prompt: a brief commentary update roughly every 60 seconds, at a natural point, then continue.

### Writing for others
Give the audience and purpose. Prompt: separate context that helps the model write from information that belongs in the message; leave out internal deliberation and anything the user would not want shared.

### Code-driven animation
Describe the motion. Name WebGL and Blender as examples, not requirements. If the model can see the rendered sequence, ask it to check motion between frames. Prompt: realistic physics, accurate anatomy, composed scenes; no flat 2D warping of generated images.
