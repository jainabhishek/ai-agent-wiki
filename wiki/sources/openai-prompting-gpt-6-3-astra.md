---
title: "OpenAI: Using GPT-6.3 — prompting and migration"
type: source
created: 2026-12-22
updated: 2026-12-22
author: OpenAI
date: accessed 2026-12-22 (model released 2026-12-11)
source_url: https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra
source_path: raw/openai-prompting-gpt-6-3-astra.md
models: [gpt-6.3-astra]
as_of: 2026-12-22
tags: [prompting, model-specific, openai, gpt-6-3, migration, persistent-reasoning]
---

# OpenAI: Using GPT-6.3 — prompting and migration

> OpenAI's model guide for GPT-6.3 Astra. It adds persistent reasoning, audio input,
> and video input, gives a short migration list from GPT-6.2 Astra, and offers five
> prompt excerpts from the Codex system prompt.

## Summary

On 2026-12-11, OpenAI released `gpt-6.3-astra` as its flagship model. It replaces
GPT-6.2 Astra in the featured list. GPT-6.2 **Sol** is still featured, so
[[openai-prompting-gpt-6-2]] stays the guide for that model. The current featured
models are GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, and GPT-6 Luna.

The migration is small: change the model name and keep most settings. The prompt
advice is a **deletion pass**: remove broad formatting, coding style, and frontend
instructions one at a time, and compare each change on the same tasks at production
settings. The five excerpts target judgment, completion, updates, messages to
others, and animation. See [[prompt-tuning-axes]].

## Key points

### Model facts
- 1,050,000 context, 922,000 maximum input, 128,000 maximum output, knowledge cutoff
  2026-05-18.
- Per 1M tokens: $8 input, $0.40 cached input, $10 cache write (30 minutes), $40
  output. Above 272,000 input tokens the whole request costs $16 input and $60
  output.
- Effort: `low`, `medium`, `high`, `xhigh`, `max`. Omit it with persistent reasoning.
- Text, image, and audio input. Text output only.

### What's new
- **Persistent reasoning (beta):** up to 24 hours on one task, more than `max` effort
  spends. See [[openai-persistent-reasoning]].
- **Audio understanding:** the model hears tone and background sounds that a
  transcript loses.
- **Video understanding:** the `video_read` tool lets the model choose which parts of
  a video to inspect.

### Migration from GPT-6.2 Astra
- There is no Pro mode and no Ultrafast mode. Remove `mode: "pro"`, and change
  `service_tier: "ultrafast"` to `"fast"` or omit it.
- **Agents API trap:** change the tier in the same request as the model. If you omit
  the tier, the saved `"ultrafast"` value stays and the update fails. See
  [[openai-agents-api]].

### Prompt excerpts (from the Codex system prompt)
1. **Independent judgment.** Weigh a user's challenge on its merits. Defend sound
   reasoning, investigate when unsure, and admit a specific mistake.
2. **Task completion.** Define how to verify the result. If the chosen approach
   causes the block, change the approach within scope and continue, unless the user,
   a policy, or a real technical dependency requires the stop. Finish the parts that
   are not blocked. Ask before you substitute a different result.
3. **Progress updates.** State the frequency and the content. The excerpt asks for an
   update roughly every 60 seconds, at a natural point.
4. **Writing for others.** Separate the context that helps the model write from the
   information that belongs in the message. Leave out internal deliberation.
5. **Code-driven animation.** Describe the motion, and have the model check the frames
   if it can see them.

## Changes from GPT-6.2

Compared with [[openai-prompting-gpt-6-2]]:

- **New:** independent judgment, update frequency, writing for others, and animation.
- **Changed:** the completion prompt moves from "do not stop at a plan" to "change an
  approach that blocks you".
- **Not mentioned:** the collaborator style, the self-contained final answer, and the
  coding style prompt. The guide now suggests that you try to remove broad coding
  style and frontend instructions.
- **Not repeated:** the GPT-6.2 platform rules (an edited prefix drops reasoning, and
  top-level `instructions` come after `input`). The guide says that most API settings
  stay the same.
- **Price:** unchanged for standard short-context input, cached input, and output.

## Entities

[[openai]], [[openai-codex]], [[openai-agents-api]]

## Concepts

[[prompt-tuning-axes]], [[agent-instructions]], [[agent-verification]],
[[human-agent-teams]], [[agent-steering]]

## Connections

- Supersedes [[openai-prompting-gpt-6-2]] for the Astra model only.
- Feature detail: [[openai-persistent-reasoning]].
- [[anthropic-prompting-claude-opus-5-6]] came out ten days later with a similar
  first step (start from the existing prompt). That is a parallel in method
  only, because prompting guidance does not port across vendors.

## Contradictions / open questions

- **Do the GPT-6.2 platform rules still apply?** The GPT-6.3 guide does not repeat
  them. It is probable that they do, because most settings carry over, but the page
  does not confirm it.
- **Sol, Terra, and Luna.** The guide names only GPT-6.3 Astra. Terra and Luna still
  have no guide of their own.
