# Unhobbling agent harnesses — Anthropic (claude.dev blog) (raw capture)

> Source: https://claude.dev/blog/unhobbling-agent-harnesses/
> Publisher: Anthropic (claude.dev blog) · Date: 2026-12-08
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed).
> Byline: Lance Martin; category "Playbooks"; 8 min read.
> Items marked "(alt text)" come from the figure descriptions in the live page's HTML.
> Policy: agent-written condensed paraphrase. Headings, numbers, and identifiers are kept;
> prose and example prompts are paraphrased; only a few short phrases are quoted.

Subtitle (paraphrased): anti-patterns that are common in harnesses.

## Introduction
- Harness engineering usually adds structure, such as prescriptive instructions, to cover a
  model weakness or an observed failure. As Claude improves, structure that no longer helps
  should come out.
- The post lists anti-patterns that "hobble frontier models" and two audit commands
  from the `claude-api` skill: `prompt-audit` and `harness-audit`.
- Fig 1: the "goldilocks" zone of structure shifts between models. (Alt text: a newer model
  peaks higher and with less structure, so the old harness over-constrains it.)

## Patching a gap that Claude no longer has
Better self-checking and longer-horizon work turned old best practices into anti-patterns
that often add cost and no performance.

### Verification rituals
- Early models declared work done without checking, so harnesses added lines like
  "double-check your work."
- From Opus 5 on, models check their work unprompted. Anthropic's docs now advise removing
  such rituals.
- Toy support-desk benchmark, Claude Opus 5.5: an instruction to look the order up again
  after each refund or escalation raised cost ~23% per ticket with no performance gain.
- Fig 2: average over all 44 tickets. (Alt text: 1.59¢ → 1.95¢.)

### Redundant review steps
- Early models were weaker on long tasks, so harnesses reviewed intermediate stages. The game
  maker built with Claude Opus 4.5 had an evaluator agent after every build stage.
- With Claude Opus 4.6 the evaluator moved to one check of the finished app. Such final
  checks can now use Claude Code's `/goal` or, in Claude Managed Agents, dynamic workflows (beta).
- Fig 3: a reviewer model on every tool call raised cost ~89% per ticket; accuracy did not
  improve. (Alt text: 1.81¢ → 3.42¢.)

### Reasoning scaffolds
- Before built-in thinking, harnesses asked for reasoning in visible output or in
  `<brainstorm>` tags; later came dedicated "think" tools.
- Interleaved thinking, starting with the Claude 4 models, made think tools unnecessary in
  most cases. On Opus 5.5, asking for written-out reasoning can even get a request declined.

## Telling Claude how to solve problems
Fig 4: fixed steps can block a better route. (Alt text: a five-step route next to Claude's
own two-step path.)

### Fixed process guidance
- Harnesses fixed the order of steps in code or in rules. Claude Opus 4.5 needed the game
  maker's long builds cut into sprints; Claude Code had rules against mistakes such as file
  deletion.
- For the Claude Opus 5 and Claude Fable 5 generation, Claude Code dropped over 80% of its system
  prompt, with no measurable loss on coding evaluations. Judgment moved to Claude.
- Example: the old prompt said to avoid comments by default, which is wrong in a codebase with
  detailed docstrings. The new one says to match the nearby code's "comment density, naming,
  and idiom."
- Fermat's Last Theorem (FLT), first run: agents lost track in several early attempts, so the
  team adopted Prove2Me, a platform that organizes how work is split and tracked. An internal
  research model roughly comparable to Claude Fable 5.1 finished the proof.
- FLT, later run: Prove2Me was replaced by general tools (git, a SQL database). An early
  version of Fable 5.2 chose the coordination method. Starting from parts of the earlier
  proof, the team finished faster on one-third of the output tokens.
- Fig 5: Claude got a database without instructions for using it; the lead agent made tables
  for a 1,000-agent team. (Alt text: 30-hour run; tables announce, assign, notes, subtasks,
  landed, and others; 36,612 writes and 311,734 reads; notes had 20,625 writes and 177,177
  reads.)

### Narrow tools
- A narrow tool helps a weaker model find an action. For a stronger model it can be a ceiling,
  because its author fixed in advance what it does. General tools pair a simple, familiar
  interface with many uses.
- In the FLT work, agents had a shared SQL database and no messaging tool. Claude made tables
  for announcements, assignments, notes, subtasks, and finished work.

### Mis-calibrated sub-agents
- Older harnesses split context over predefined roles and forced delegation. Claude now
  manages context better and delegates unprompted.
- Several enterprise deployments: one agent with skills often beat a predefined team of
  specialists.
- Fig 6: a mandate to send fact-finding to a specialist raised cost ~55% per ticket compared
  with offering the specialist as an option. The specialist did its own lookups and Claude
  often repeated them. (Alt text: 1.63¢ → 2.52¢.)

## Hiding or distorting resource signals
Fig 7: Claude cannot plan around a hidden limit, and a limit set too low ends work early.

### Undersized token budgets
- Token use differs by model. Thinking was off by default through Claude Opus 4.8; on Opus 5.5
  it is always on.
- Test: a 6,000-token budget with a countdown for a shift of 12 tickets. Nothing enforced the
  limit, yet Claude stopped as it ran low and wrote hand-off notes that nothing used.
- Fig 8: over 18 shifts, last five tickets of each: 37 of 90 resolved (41%) at 6,000 tokens;
  90 of 90 (100%) with the same countdown from 40,000 tokens.

### No sense of time
- With a timeout but no clock, Claude may start work it cannot finish, or stop with time left.
- Opus 5.5 responds strongly to displayed elapsed time. A time budget helps it pace work and
  keep more sub-agents running in parallel.

### Boosters
- Older models needed IMPORTANT, MUST, or CRITICAL. Now the effort parameter sets how hard
  Claude works, and boosters are a second, uncalibrated effort signal.
- Fig 9: a line asking for extra care on each ticket added a refund-history check on refund
  tickets and raised cost 11%. (Alt text: 1.59¢ → 1.77¢.)

## Adding and removing structure

### Overall guidance
- **Verification:** check finished work against clear completion criteria; return specific
  failures and cap retries; avoid redundant verification instructions and intermediate
  quality reviews.
- **Effort:** use effort to set how hard Claude works; no boosters or scripted reasoning; if
  work looks shallow, raise effort before adding instructions.
- **Process guidance:** give the goal, the reasons, and completion criteria; prescribe steps
  only when order or completeness matters; delete outdated rules; for kept rules, say when and
  why they apply.
- **Tool design:** general tools with simple interfaces (shell, SQL); no single-purpose tools
  that overlap; a narrow tool stays if it guards a boundary or proves useful in tests.
- **Multi-agent:** say when delegation is worthwhile; do not mandate it; divide work by the
  context each part needs; no fixed roles that copy an org chart.
- **Resource signals and persistence:** show the real time and token limits; say whether to
  finish fast or use what is available; if Claude stops early, name the stops to avoid but keep
  required approvals; size limits to the task; hard limits stay as a backstop.

### Applying this guidance
- Claude Code instructions (`CLAUDE.md`, skills): `claude update`, then `/doctor prompt-audit`.
- Custom harnesses on Claude Platform: `/claude-api prompt-audit` for prompts, tool
  descriptions, and skills; `/claude-api harness-audit` for harness code.
- Fig 10: eight anti-patterns planted one at a time (five prompt, three harness) in the
  support-desk benchmark. After the audits, average cost per ticket was about 23% lower
  and accuracy around 0.8 points higher. The authors planted the patterns and call the result illustrative.
  (Alt text: 2.23¢ → 1.72¢; accuracy 99.1% → 99.9%.)
- The guidance may not fit every harness: run evals before and after, comparing score and cost.
- In unattended runs, give Claude a tool for reporting problems with its task or environment
  (missing file, dead credential, tool that fails silently). `harness-audit` suggests adding it
  and uses kept reports as evidence.
- The commands are updated as guidance changes.
