# Migrating our Messages API to Rust — Anthropic (Engineering) (raw capture)

> Source: https://www.anthropic.com/research/migrating-api-to-rust
> Publisher: Anthropic (Engineering) · Date: 2026-11-25
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed).
> Byline: Lance Martin, Jake Eaton, Arvin Aminpour, Emma Webb, Bharat Mediratta, and Ravi
> Trivedi; editorial guidance from Caitlin Love.
> Items marked "(alt text)" come from the figure descriptions in the live page's HTML.
> Policy: agent-written condensed paraphrase. Headings, numbers, and identifiers are kept;
> prose and example prompts are paraphrased; only a few short phrases are quoted.

## Introduction
- Many problems have a generator–verifier gap: checking is easier than producing (Sudoku, formal
  proofs, migrations of well-tested code). Live systems reverse it: users depend on quirks no test
  covers.
- The Messages API moved from Python to Rust. Traffic grew roughly 1,800 times from early 2024 to
  fall 2026. Claude wrote a first version of the core request path in about a week.
- Hard parts of proving parity: Python kept changing; Claude's replies are nondeterministic; the
  team could not read customer requests.
- Method: the production API itself became the verifier, and agents were sent to fix differences.
- Result: about 70% less CPU per request, about 20% lower median time to first token, no downtime,
  no feature freeze.

## Why migrate?
- Built in 2023 in Python as "basically a request forwarder." Shared libraries with research and
  inference teams made it hard to move.
- By late 2025 each request was validated, turned into a prompt, tokenized, and screened by safety
  classifiers; output tokens were sorted into text, thinking, and tool calls. Python added
  overhead at each step.

### Incremental or all at once?
- Partial rewrite first: the output parser in Rust, called from Python. CPU use fell about 8% to
  10%, but each token crossed the language boundary three times, so the gain did not justify the
  complexity. (Alt text: March 2026.)
- By May 2026 Claude wrote more than 80% of the code Anthropic merged. Verification, not
  generation, was the bottleneck.

## How we verified the migration

### General approaches
- Three sources of "correct": a rule (Lean), examples (tests; Bun's move from Zig to Rust used a
  TypeScript test suite), or an existing system as oracle. The team used the third.

### Tests
- About 700 integration tests existed. They ran the Python API in process with mocked services, so
  tests had to change with the code. An audit of ported tests found more than 100 weakened
  assertions.
- Coverage is limited: 20 binary options give over a million combinations, or 12 days at one
  second each, for one model.

### Detecting parity with production
- Shadowing: run requests through old and new code and compare.
- In April the Rust API passed about 98% of its tests, yet about a quarter of production inputs matched. Example: Python escapes some characters (emoji) in JSON tool calls; Rust did
  not. A common bug also counts once in a suite but on every affected live request. (Alt text:
  match rate 24% in late April, 6.5% in early May, 99.6% at the end in August.)
- A request may count only once for limits and billing. The model ran once and its output was
  replayed to Rust.
- Every stage before and after the model call had to match exactly, because Claude accepts almost
  any prompt and a small change gives no error.
- Privacy: the team recorded the shape of each difference, not text.
  - **Checkpointing:** compare each step's result; the first differing step locates the fault.
  - **Fingerprint:** where the difference starts plus the length gap. One bug tends to leave one
    fingerprint, so errors can be grouped.
- Record fields: `step`, `piece`, `first diff`, `python` bytes, `rust` bytes.

## Verification loops
- One bug could create hundreds of thousands of records. A script grouped them every 10 to 30
  minutes and alerted a coordinating Claude agent only for a new kind. The coordinator assigned a
  worker agent and opened a Slack thread where engineers could steer.

### Inner loop
- April version: agents guessed from the code, opened a PR, and waited for staging. Feedback took
  hours or days.
- Redesign: each agent got a cloud sandbox with both codebases. The input check compared prompts
  without a model call, in under a second. The output check replayed a scripted reply through both.
- Agents saw only the fingerprint, so each wrote its own request to reproduce the difference, edited
  the Rust until both matched, and added a test that failed on old code and passed on new.
- PR review sits between the loops, so engineers judge fixes, not guesses, and decide whether a
  difference is a bug or deliberate.
- Mid-May example: Rust did not call the internal service that supplies the web search tool's
  description. An agent copied the text into files; prompts matched and the check passed. An
  engineer rejected it as throwaway. The verifier had rewarded the cheapest match.

### Outer loop
- Deployments with and without a fix were compared on shadowed traffic, using logged facts (model,
  features such as prompt caching, tools, extended thinking), not text. A surviving fingerprint
  sent the task back to the inner loop.

### Memory loop
- Engineers' corrections were saved as memory notes with the decision, the reason, and the right
  fix. Later agents matched new fingerprints to the known web search bug, whose real fix took weeks.
- General rules came out too: after one agent guessed at Python's behavior, the rule became to port
  exactly what Python did, and an agent found seven more places that relied on a guess.
- In June an agent grouped about 60 review comments and proposed rules; an engineer edited and
  approved them for `CLAUDE.md`.
- Permanent checks: drift tests, lints for banned patterns, and a merge check that required a
  matching Rust change, or an exemption, for each Python change.

## Looking ahead
- A parallel "ship" was built next to the sailing one, and traffic moved over a little at a time.

### Lessons learned
- Verification is the new bottleneck; ambition can grow as far as Claude can verify.
- When proofs and tests are not enough, a production system can be the verifier.
- Design the signal: checkpoints locate, fingerprints separate one bug from another.
- Build loops that act on the signal: fast inner, slower outer, memory in prose.
- Keep loops simple. Humans define "correct"; agents choose hypotheses, reproductions, and fixes.
- Move humans outward: from running the inner loop, to the seam, to writing rules and checks.
- Fig 15: 100 is about the level before the move. CPU is one region, memory is all of production,
  time to first token covers customer requests from Claude Code in a shorter window. (Alt text: memory
  per request fell by more than 80%.)
- Fig 16: Rust changes merged per two weeks, April to September 2026, when public traffic moved. Not
  all are migration work. (Alt text: under 100 at first, roughly 1,000 by late June, more than 3,000
  in the period from August 10.)
