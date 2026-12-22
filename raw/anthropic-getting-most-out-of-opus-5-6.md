# Getting the most out of Opus 5.6 — Anthropic (claude.dev blog) (raw capture)

> Source: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/
> Publisher: Anthropic (claude.dev, "Playbooks") · Author: Addy Osmani · Date: 2026-12-21 · 16 minutes reading time
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed).
> Capture policy: prose and example prompts are paraphrased; short operative phrases are quoted. Videos and figures are described only by their captions.

## Intro

Opus 5.6 against Opus 5.5 on the same prompts, with Fable 5.2 for some. Claims:
- **Vision:** from 12 repair drawings of an old building, it produced a one-page bid sheet; all 31 checked quantities, windows, and doors right, five times out of five.
- **New approaches:** in a chess-engine task it trained its own small neural network unprompted, and beat Opus 5.5's engines 98 times out of 100.
- **Changing requirements:** after a change to a circuit board, at max effort its board passed all 70 checks in three of five runs, and four of five after one last feedback round; Opus 5.5's passed in none, either time.
- **Mouse control:** solved a 144-piece on-screen puzzle five times out of five; Opus 5.5 finished none.
- It does more checking, so many tasks took longer than on Opus 5.5.

A dinosaur video demo used roughly 32 hours per model and about 40 feedback notes each.

## QUICK TIPS

Retry something Opus 5.5 could not do, with a way to check the result; give the sketch, photo, or screenshot directly; plan a follow-up message; say how much testing you want; on Pro, start small.

## GIVE IT THE FULL PROBLEM

- Bigger tasks work once it can check its own work. Where there is a score, a failing test, or a number to beat, give that and leave the method open.
- Chess engine prompt: implement a strong engine, rules in a file, one hour, workspace scored as it stands. One hour, no internet, no chess software. Each model built five engines at medium effort; 100 games against each. The neural network appeared in every run without a request. It had some chess practice in training, but it also won at shogi and Go.
- Circuit board prompt: states what will be judged, the 20-minute limit, and that nobody will answer questions.
- Container port simulation: Opus 5.6's cranes unloaded all 360 containers in about four simulated hours; Opus 5.5's unloaded 89. The difference was truck routing, which the prompt did not spell out. The prompt gave a target outcome and a practice port that scored the software.
- Photo classifier from one example of each of 29 objects: 870-photo test set, ten runs each, two-hour limit, high effort.
- Browser computer that boots a desktop OS in ten minutes: Opus 5.6 three of five tries; Opus 5.5 none. With twelve hours both succeeded; boot 35 seconds against about two minutes.

### Try it on everyday software work

- Python-Markdown prompt: measure first, fix the biggest cause, keep a change only if clearly faster and all tests pass, show times before and after.
- A paragraph with 1,000 links: version 3.11.4 takes about 4 seconds; Opus 5.5's code 3.96 s; Opus 5.6's 0.03 s. Opus 5.6 found the biggest slowdown in 5 of 5 runs, Opus 5.5 in 2 of 5. Medium effort; 4 to 11 minutes a run against 2 to 16.
- For your own code: say what is slow, how you measure it, and what must stay the same.

## SHOW IT DRAWINGS AND SCREENSHOTS

- National Park Service drawings, 12 pages to one page. Opus 5.5 read a 25-foot cornice as 15 feet.
- With several sources, ask what does not match up. It informs you and shows whether the model read them.
- Works from a whiteboard sketch, and from a finished infographic in Claude Motion.

## CHANGE THE REQUIREMENTS MIDWAY

- Motor circuit board: center hole from 12 to 22 mm, marked in blue pen. The authors corrected some checks after the runs started and reran the last round; on the original checks Opus 5.6 passed two of five, Opus 5.5 none. They note the change may have been unfair to Opus 5.5.
- Pattern: whatever is not marked stays; "The pass list is the same as in the last request" saves retyping; put the result in a new folder to compare.

## GIVE IT ACCESS TO A MOUSE

- 300-piece puzzle: all 300 placed against 28. 144-piece: 13 to 17 minutes per run; Opus 5.5 joined 27 to 43 pieces; 900 actions allowed.
- Opus 5.6 spent almost six minutes planning before it assembled anything: let a long screen task run for a while.
- Describe the controls in detail, or you pay for discovery in screenshots.

## USE IT TO MAKE ANIMATIONS

- It writes code that renders images and video, so a parameter can change. State real-time or offline rendering in the prompt. A person must judge whether an animation looks right.

## DECIDE HOW MUCH IT SHOULD CHECK ITS WORK

### Ask for a second round of review
- Follow up with specific instructions, not "improve it". Garden planner demo: 23 then 15 minutes; Opus 5.5 9 then 11.

### Use subagents for review
- In the dinosaur demo, fresh subagents that had not worked on it reviewed frames; the model fixed the worst part and kept a new version only if it won a blind test.
- Prompt from Alex Albert: rough version end to end first, then look and improve; treat "done" as a first draft; a fresh subagent critiques; another full pass; report what is weak or unchecked. Those scenes took between 5 and 13 hours. Set a limit such as "two rounds max".

### Tell it how closely to review
- CLAUDE.md example: run tests for the change once and the full suite once at the end; no benchmarks, old/new comparisons, or re-runs unless asked; do what was asked and list other work at the end; check as much as needed for hard-to-reproduce bugs and risky changes such as migrations.
- "Aim for about 60 minutes" sped up long tasks, though a few stopped before they finished.
- A quiet terminal usually means it waits for a command. Prompt for a plan first and short updates.
- With other agents, it sometimes stops when an agent objects, even if the objection is invalid. CLAUDE.md line: "Do independent thinking. Don't just blindly trust/obey other bots."
- In one case (post "Evidence from scaling agents at Anthropic"), a team of agents sent 61,435 permission requests to another agent within one day.
- Put key rules in CLAUDE.md, not in another agent's relay. Remove writing rules such as "sacrifice grammar"; `/doctor prompt-audit` finds them.
- Start at medium, the default. Levels do not map across models. Try low on tasks you can check fast.

## COMPARE OPUS 5.6 WITH FABLE 5.2

- Simulated robot soccer: Opus 5.6 won 126 of 144 games against Opus 5.5 and 112 of 144 against Fable 5.2.
- Starting points: drawings, screenshots, 3D, mouse → Opus 5.6. Open problems with a score → Opus 5.6. Common features and bug fixes → Opus 5.6 at medium. Fast back-and-forth → Opus 5.6 or Sonnet 5.6, low effort. Leading many agents, or multi-day unattended runs → Fable 5.2. A prompt that already works on Opus 5.5 → run both and compare time and cost.

## FLAG IT IF A SAFE TASK GETS BLOCKED

New safeguards might occasionally block legitimate tasks. Claude Code usually switches to another model. Report with `/feedback`.

## SET UP YOUR API CALLS

- `max_tokens` 128,000 with streaming for agentic coding. Compaction: at least 16,000, or 64,000 at xhigh or max. Consider the 1-hour cache for pauses over five minutes.
- Thinking summaries arrive only when a block is complete; `thinking-token-count-2026-05-13` beta header gives a running count.
- When thinking is sent back, the history before it must be unmodified: otherwise a 400 error, on all accounts.
- Check `stop_reason` for `schema_enforcement_failed` before you parse structured output.
- Research system prompt: same text as the docs page (small tool outputs, narrow searches). Not for coding agents.

## GET STARTED

Return to a task that Opus 5.5 could not finish, give it an image, a check, and an hour, then iterate.
