# How to evaluate new models: four best practices from six teams — Anthropic (claude.com articles) (raw capture)

> Source: https://claude.com/resources/articles/how-teams-evaluate-new-models
> Publisher: Anthropic (claude.com articles) · Date: 2026-12-17
> Author: Sara Mote
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed)
> Capture policy: agent-written paraphrase of a copyrighted page. It keeps the headings, numbers, and names; quotes are short.

Page labels: Category Best practices · Reading time 12 min. HTML title: "How six teams evaluate new models".

Teams: Optiver (trading firm), Walleye Capital (hedge fund), Deloitte (consultancy), and three software companies: Rogo, Factory, Box.

Intro:
- Public benchmarks are a start, but small margins no longer tell the full story, because strong models saturate many of them. On a subset of SWE-bench Pro, Claude Opus 5.5 solved 89.9% and Claude Fable 5.2 solved 93%. Some small gaps come from infrastructure noise.
- Common pattern: evals from real work, every effort setting run, speed, cost, and consistency scored next to accuracy, and the eval itself checked.

## 1. Build your eval from real work
Use real tasks and the standard that your own staff must meet.

### Rogo: hold the model to the same bar as analysts
- Rogo: AI platform for investment banks, private equity, and other financial firms. Alex Wang, Applied AI, says public finance benchmarks check one sub-skill or one final number and supply the source text; real judgment starts earlier, with picking sources.
- BigFinance Bench: 928 open-ended research tasks written by finance professionals (valuation, comparables, M&A, earnings quality, screening). Open-book, with tools.
- 15,656 grading criteria by 52 finance professionals, audited independently by 12 senior reviewers. Average 17 weighted criteria per task, covering research quality, financial concepts, and rigor, not only the final answer.
- Wang: a wrong answer with clean steps is quick to fix; a right answer without shown steps "cannot be trusted and so cannot be used".

### Walleye Capital: test where the work happens
- Frank Corrao, Head of Central Equity Quant Research Engineering: public benchmarks do not run on the firm's data, code, or conventions.
- Tasks run from routine data analysis to alpha modeling and portfolio optimization, in a real checkout of the firm's code with real market data.
- Results show where people can rely on a model, where they must stay involved, and how to improve instructions, tools, and harness.

## 2. Re-test every effort level when a new model lands
Effort sets how much a model reasons, checks, and explores. More effort often means more tokens. Optiver, Deloitte, and Factory each saw a newer model at lower effort match or beat an older one at higher effort.

### Optiver: same accuracy, half the reasoning budget
- Exam for trading interns: 88 questions on market mechanics, derivatives pricing, risk and hedging. Each model sat it five times per effort level, low to extra-high, without tools.

| Effort | Claude Opus 5.5 | Claude Opus 5 |
|---|---|---|
| Low | 74.3% | 68.4% |
| Medium | 75.7% | 72.0% |
| High | 75.9% | 73.4% |
| Extra-high | 76.8% | 75.0% |

(Optiver internal testing, September 2026)
- Opus 5.5 at medium (75.7%) against Opus 5 at extra-high (75.0%): 53% fewer output tokens.
- Agentic coding suite, noisier between runs, both at high effort: Opus 5.5 equalled the judged quality of Opus 5, with agent turns down 31% and output tokens down 21%.

### Deloitte: find the lowest setting that holds up
- Two kinds of work: code review for bugs, and business analysis with a recommendation. Per task, set a quality standard and find the lowest effort that meets it consistently. Carl Bennett, CIO of Deloitte Consulting LLP: look at the average and at what the model got wrong.
- Code review: Opus 5.5 at its lowest effort caught 72% of known bugs; Opus 5 at high effort caught 56%.
- Business analysis asks three things: correct calculations, a clear line between evidence and assumption, and analysis that supports the recommendation. Opus 5.5 met the standard at low effort on many tested tasks. The eval is rerun per new type of work.
- Human review and correction time counts as cost; a cheap answer that needs reruns or fixes can cost more.

### Factory: the payoff is a new default
- Factory builds coding agents for enterprises. Zimu Li, Member of Technical Staff: the default is the level that best balances cost and results, historically high.
- Internal evals: Opus 5.5 at medium equalled Opus 5 at high with 20 to 25% fewer output tokens. It is the first Anthropic model that Factory would default to at medium.

## 3. Score more than pass or fail

### Box: repeated runs reveal consistency
- Box grades agent deliverables on expert-built test cases, not customer content. Rubrics have weighted criteria, with traps that penalize confident claims the documents do not support.
- Each run also logs tokens, cost, time to finish, and tools called. Repeated runs measure consistency, because customers run one task over every contract or invoice.
- Yashodha Bhavnani, VP of AI Products: "repeated runs tell you what it will do".
- Opus 5.5 reached the same quality as Opus 5 with a third of the tokens.

### Deloitte: count misses and false alarms together
- Cases carry known defects, so the eval sees catches, misses, and false flags. Counting only catches rewards a noisy model; counting only false alarms rewards a silent one.
- Opus 5.5 caught more known bugs with less noise.

## 4. Check the eval, not just the model
Read how models handle the hardest tasks, to see if the eval still measures its target and when to raise the bar.

### Optiver: a pitfall no earlier model caught
- Task: decide which market-data feeds are worth combining, from trade messages with nanosecond timestamps. Converting them to standard floating-point rounds them and creates a false timing pattern. People and models often do this.
- Opus 5.5 saw a too-regular pattern, checked the original timestamps, found the rounding, and reran at full precision. Score 96.3% of marks against 93.2% for Opus 5, with 39% fewer output tokens; first of eight models tested.
- Rohan Mirchandani, Senior AI Engineer: no earlier model had caught this item in any eval.
- That benchmark is now near saturation; Optiver plans a harder one in the same domain.

### Rogo: retire what every model passes
- Add tasks that prove each new product capability; retire those that every model passes. Wang: "Treat the eval as a product, not a one-time report".

## A checklist for your next model eval
- Begin with the inputs and standards of real work.
- Sweep all effort levels, pick a default, and revisit it per new model.
- Score latency, cost, and variance as well as pass rate.
- Near saturation, retire tasks and build harder ones.
