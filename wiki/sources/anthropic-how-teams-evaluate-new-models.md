---
title: "Anthropic: How to evaluate new models — four best practices from six teams"
type: source
created: 2026-12-22
updated: 2026-12-22
author: Sara Mote (Anthropic)
date: 2026-12-17
source_url: https://claude.com/resources/articles/how-teams-evaluate-new-models
source_path: raw/anthropic-how-teams-evaluate-new-models.md
models: [claude-opus-5-5, claude-opus-5, claude-fable-5-2]
as_of: 2026-12-22
tags: [agent-evals, model-selection, effort, cost-per-task, case-study, model-specific]
---

# Anthropic: How to evaluate new models — four best practices from six teams

> **Model note (checked 2026-12-22).** Claude Opus 5.5 and Opus 5, which most of the results compare, are now legacy; see [[anthropic-prompting-claude-opus-5-6]]. The evaluation method does not depend on the model version.

> Six companies (Optiver, Rogo, Deloitte, Walleye Capital, Factory, Box) describe how they test new Claude models: evals from real work, a full effort sweep, scores beyond pass rate, and upkeep of the eval itself.

## Summary

Sara Mote of [[anthropic]] published this article on claude.com on 2026-12-17. The article says that public benchmarks are a start, but small margins no longer tell the whole story. Strong models saturate many benchmarks, and some gaps come from infrastructure noise. The six teams therefore test models on their own work.

Most reported results compare Opus 5.5 with Opus 5. The companies report the numbers themselves, and Anthropic publishes them. The `models:` list uses API IDs by naming convention, because the page gives product names only.

## Key points

### 1. Build the eval from real work
- **Rogo** built BigFinance Bench: 928 open-ended research tasks and 15,656 grading criteria. 52 finance professionals wrote the criteria, and 12 senior reviewers audited them. Each task has 17 weighted criteria on average. They score the derivation, not only the final answer. (see [[agent-evals]])
- **Walleye Capital** runs tasks in a real checkout of its code with real market data. The results also show how to improve instructions, tools, and harness.

### 2. Re-test every effort level for each new model
- **Optiver** gives models its trading-intern exam: 88 questions, five runs per effort level, no tools.

| Effort | Opus 5.5 | Opus 5 |
|---|---|---|
| Low | 74.3% | 68.4% |
| Medium | 75.7% | 72.0% |
| High | 75.9% | 73.4% |
| Extra-high | 76.8% | 75.0% |

- **Deloitte** sets a quality standard per task and picks the lowest effort that meets it consistently. It counts the time people spend on review and correction as cost.
- **Factory** says Opus 5.5 is the first Anthropic model that it would run at medium effort by default. (see [[prompt-tuning-axes]])

### 3. Score more than pass or fail
- **Box** logs tokens, cost, time, and tools called on every run. Its rubrics include traps that penalize confident claims without support in the documents. It repeats runs to measure consistency, because its customers run one task over many documents.
- **Deloitte** seeds code with known defects and counts misses and false alarms together. Counting only catches rewards a noisy model. Counting only false alarms rewards a silent one.

### 4. Check the eval, not just the model
- **Optiver** found that one pitfall was among the last things models failed. Nanosecond timestamps lose precision in standard floating-point types, which creates a false timing pattern. Opus 5.5 noticed the pattern and reran at full precision. The benchmark is now near saturation, so Optiver plans a harder one.
- **Rogo** adds tasks for each new product capability and retires tasks that every model passes.

## Notable claims & data

All figures are self-reported by the named company, as of the article date.

- SWE-bench Pro, on a subset: Opus 5.5 solved 89.9% and Fable 5.2 solved 93%.
- Optiver exam: Opus 5.5 at medium (75.7%) compared with Opus 5 at extra-high (75.0%) used 53% fewer output tokens.
- Optiver agentic coding, both at high effort: equal judged quality with 31% fewer turns and 21% fewer output tokens.
- Optiver market-data eval: 96.3% of marks for Opus 5.5 against 93.2% for Opus 5, with 39% fewer output tokens. Opus 5.5 ranked first of eight models.
- Deloitte code review: Opus 5.5 at its lowest effort caught 72% of known bugs. Opus 5 at high effort caught 56%.
- Factory: Opus 5.5 at medium matched Opus 5 at high with 20 to 25% fewer output tokens.
- Box: Opus 5.5 reached equal quality with a third of the tokens.

## Entities

[[anthropic]], [[claude]].

## Concepts

[[agent-evals]], [[prompt-tuning-axes]], [[multi-agent-economics]], [[agent-verification]].

## Connections

- Infrastructure noise as a cause of small gaps: [[anthropic-eng-infrastructure-noise-evals]].
- Graders, trials, and pass rates: [[anthropic-eng-demystifying-evals]].
- Medium effort as the default for Opus 5.5: [[anthropic-which-claude-model-to-build-with]], [[anthropic-prompting-claude-opus-5-5]]. The Factory result agrees.
- Other company evals on private work: [[anthropic-cursor-evaluates-models]], [[anthropic-jetbrains-evaluates-fable-5]], [[anthropic-balyasny-evaluates-fable-5]].

## Contradictions / open questions

- **How many effort levels to run.** This article says to sweep every level. [[anthropic-which-claude-model-to-build-with]] (2026-11-09) says to run each candidate at two or three levels. The later advice costs more and gives a full curve.
- **Retire or keep saturated tasks.** This article says to retire tasks that every model passes. [[anthropic-eng-building-strong-safety-evaluations]] keeps saturated sets as regression checks. The two fit together if retired tasks move to a regression set, but this article does not say so.
- **Small gaps.** Optiver calls 75.7% against 75.0% a match. The article gives no confidence intervals for the 88-question exam.
