# How Anthropic's engineers turn ideas into AI agents — Anthropic (claude.com articles) (raw capture)

> Source: https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents
> Publisher: Anthropic (claude.com articles) · Date: 2026-12-07
> Author: Abby Sticha (contributors: Giorgio Demarchi, Alex Paris, Garvan Doyle, Joe Sweeny, Alena Fedorenko, and Anthropic's FDE team)
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed)
> Capture policy: agent-written paraphrase of a copyrighted page. It keeps the headings, numbers, and names; quotes are short.

Page labels: Category Best practices · Product Claude Platform · Reading time 28 min. Part of the "Notes from the Field" series by forward deployed engineers (FDEs) and technical deployment leads.

Subtitle (paraphrased): how FDEs carry agents through intake, design, evals, sign-off, and production in large enterprises.

Intro:
- Scope: one agent, from idea to production, run by an enterprise's own technical and business people.
- A working prototype takes days. Production takes far longer, most of all in regulated industries. The time goes to work around the agent: access to source and target systems, reviewer time from subject matter experts (SMEs), and sign-off from risk and compliance owners.
- Groups expect different things and want different evidence. Problems then appear late: data access gaps, an acceptance bar that shifts, a first security review one week before launch.
- The playbook has five phases and 13 steps:
  - Phase 1 Prioritize the use case; Phase 2 Discover and design; Phase 3 Build, evaluate, and prove it in production; Phase 4 Go live; Phase 5 Sustain.
- Figure 1: the build loop. Each new use case restarts at step 1 on the same platform.

## Phase 1: Prioritize

Company leadership first sets an AI ambition (how far) and pace (how fast). Ambition shapes which use cases come first; pace shapes the approach: piece by piece, several places at once, or an AI-native mirror organization. The article mostly covers what follows.

### 01 Prioritize the use case

- Enterprises typically hold tens to hundreds of proposed use cases. Two checkpoints narrow them: (1) is it agent-shaped, technically and commercially; (2) is it ready to build.
- The answers sort each use case into four buckets (Figure 2: Build, Delay, Redirect, Backlog). Only one bucket moves on.

### Checkpoint: is this use case agent-shaped?

#### Rule out the other solutions first
- Check whether an existing Claude product already does the job.
- Non-AI or simpler tools: an ML model for prediction, an OR solver for optimization, plain code for deterministic flows, one API call for one-pass classification or summarization.
- Most processes mix types, so judge each step. Write code where fixed rules suffice. Common failure: an agent built for work that proves fully deterministic after the rules are written down.

#### The "should this be an agent?" checklist
Yes, or mostly yes, across the list means build an agent.
- Technical shape:
  - Orchestration: several steps and systems, with reasoning in between.
  - Judgment: cases need interpretation of context, ambiguity, or policy.
  - Steerability: an SOP, policy, or template exists, or could be written in days.
  - Verifiable output: structured and checkable (report, filing, extraction, decision memo).
  - Definability: trigger, inputs, and "done" each fit in one sentence.
- Commercial shape:
  - Business value: a measurable outcome (cost, cycle time, capacity, revenue, risk).
  - Volume and frequency: enough to clear ROI after cost per case.
  - Error tolerance: can the workflow absorb the agent's errors; if not, which review and controls are needed.
  - Compensating controls: layered checks (maker-checker, reconciliations, attestations), so one miss does not reach the final output.
  - Durability: still worth having in a year, given new model capabilities.
- Figure 4 plots use cases on a technical-fit and commercial-fit grid.

### Checkpoint: is the use case ready to build?
Each item must be in place or have a firm date before a dedicated team is assigned:
- Systems and environments: named systems and APIs, confirmed credentials and network paths, a test environment that mirrors production.
- Process knowledge: SOPs, decision logic, and the unwritten edge cases veterans know.
- Data access: read access to live production data, ideally with snapshots.
- People: a business DRI who can settle disputed cases, SMEs with weekly time set aside, an engineer for connectors, an executive sponsor, and teams ready to change how they work.
- Security and compliance: review path known and started early, in parallel with the build.

Most schedule risk sits in this list. Start access requests, provisioning, and security and architecture reviews on day one; they can outlast the build. Agent-shaped but unready use cases go to Delay with a short to-do list.

## Phase 2: Discover and design

### 02 Discover the use case
- Knowledge of current work is usually unwritten or out of date, and held by busy people.
- What speeds discovery: good SOPs, stated edge cases, one business DRI for conflicts, SMEs with reserved time, and session recordings that Claude can analyze.
- Run deep-dive sessions with SMEs and engineers; watch the workflow end to end. Record baseline metrics: volume, cycle time, error rate, the team's quality measure.
- Output: an Agent Requirement Document (ARD): sections on the business problem, current workflow, proposed scope, human review and guardrails, success criteria and evaluation, governance and security, and roles, risks, and timeline.
- Pro tip: open the ARD on day one. Its gaps set each session's agenda. The draft also shows whether scope is too narrow to scale or too wide to be feasible.

### 03 Design the agent architecture
- Reimagine the whole process first: some steps vanish, some appear. Plan the fit with dependent workflows.
- The target state says which steps the agent takes, which stay with people, where a person reviews, and what happens to cases the agent cannot handle.
- Pro tip: match the current state's level of detail, so SMEs can compare both and see that nothing was lost.
- Then design triggers, tools, decision points, escalation paths, and the split into sub-agents and tools.

### 04 Design the agent platform
- Platform = MCP servers + runtime + supporting infrastructure. The first build designs it with the use case; later agents reuse it.
- Pro tip: one central platform (shared runtime and MCP gateway) per enterprise or business unit works well. One per use case does not.
- MCP servers: list reads and writes per step, group those into servers (one per source system as a rule), and shape tools by task, not by API endpoint.
- Agent runtime: a sandbox where the agent and its tools run; design isolation, credentials, and network access.
- Supporting infrastructure: container lifecycle, session state storage, observability.
- Hosting: Anthropic (Claude Managed Agents, public beta), a third party, or in-house (Self-hosted Claude Managed Agents). Choice usually follows data location limits, what the platform team already runs, and who maintains the agent.

### 05 Design the acceptance criteria
What approvers will judge:
- Accuracy targets: measurement, sampling coverage, regression approach.
- Critical errors: a short list agreed with risk and compliance of errors that must never happen or must always be caught; risk tiers allow a target per tier.
- Human-in-the-loop checkpoints for high-risk or irreversible actions.
- Entitlements: what the agent reads, what it writes, what stays human-only.
- Interaction: trigger, where output appears, escalation and override.
- Business metrics: leading and lagging, with baselines.

Agree in writing with the sign-off teams before the build. Treat quality targets as provisional until experiments on real data, then lock them before production testing; a moving bar is a common cause of delay (Figure 5). The bar gates go-live; it is not a ceiling.

## Phase 3: Build, evaluate, and prove it in production
Five overlapping steps, started in order: prototype, evals, hillclimb, production setup, production shadow mode.

### 06 Build the agent prototype
- A day-zero prototype from the SOP and ARD: system prompt, skills, tools, knowledge.
- Pro tip: SMEs react faster to a prototype than to a written spec. After the demo, build the first working version on the chosen runtime.

### 07 Create the evals
- Golden dataset: real cases with agent inputs and expected outputs. Best start: a snapshot of every production system the agent reads, covering all cases in a period, not cases that SMEs export by hand.
- Pro tip: serve snapshots through mock MCP servers that match the production ones.
- Benefits: no rework from historical data to live data; production environment setup moves ahead of the build.
- SME time goes to reviewing output, marking the wrong step, and plain-text feedback, not to crafting test cases. Give them a simple review UI. Behind it, one command runs, grades, and scores every case.
- An agent turns feedback into proposed prompt or skill changes; an engineer reviews them. Each correction becomes an eval case.
- Fallback without live access: historical cases with SME-annotated reasoning. This adds work in shadow mode, because old records favor common paths and lack reasoning.
- Synthetic data: advised against past first prototypes. Masked, sanitized historical data that keeps its mess is better.
- Rules for any source:
  - Freeze inputs as the agent sees them; no cleaning or cherry-picking.
  - Match production proportions of common paths, edge cases, and hard variants.
  - Keep the rationale, not just the label.
  - Version and lock the set; add cases to the next version; account for corrected cases before comparing runs.
  - Keep a held-out set; check it before each release.
  - Agree on sensitive data handling before data moves.
- Graders come from the Phase 2 criteria: code checks where answers match, or a model with an SME-drafted rubric (SMEs review a sample). Weight by the cost of an error; in most regulated work a miss costs far more than a false alarm.

### 08 Hillclimb on the evals
Refining agent instructions until the benchmark meets the acceptance criteria, usually with Claude Code workflows:
- Run the full set, ideally several trials per case.
- Read the traces; SMEs look at output and full transcript.
- Cluster the failures with Claude Code; fix the most common mode first, not the latest case.
- Patch the primitives (system prompt, tools, skills), then rerun everything for regressions.

Also: ground truth is sometimes what needs fixing (example: a reviewer's "approve" label was wrong after a policy change, and the agent's denial was right). Ship versioned releases. Set a budget and a stop rule. Use a small subset for quick checks. Figure 6's numbers are illustrative.

### 09 Set up the prod environment
After the golden-dataset bar is met: deploy MCP servers, containers, and runtime; repoint tools to production systems with production credentials; integrate surrounding systems; add the trigger (schedule, event, or request); deploy the UI; apply identity, access controls, and entitlements. Then run a production smoke test.

### 10 Run in production shadow mode
- The agent works live cases beside the current process; nobody acts on its output. SMEs grade agent and current process with one rubric.
- Errors join the golden dataset. Shadow mode also measures cost and latency and exposes integration faults that test environments hide.
- Pro tip: reach shadow mode as early as possible; hillclimbing continues there and can replace snapshot hillclimbing.

## Phase 4: Go live

### 11 Finalize go-live sign-off
The decision should be nearly mechanical, because criteria (Phase 2) and evidence (Phase 3) exist. Record go/no-go with evidence; get sign-off from the business sponsor and governance. Two common failures: no single decision owner; operations not ready (no named owner, rollback trigger, or trained team).

## Phase 5: Sustain
Lasts until the agent is retired.

### 12 Plan the rollout
- All at once, by case type, or a time-boxed pilot. Phased rollouts begin with the case types that did best in shadow mode.
- Human review falls the same way: most regulated agents launch with people checking some or all output, plus an agreement on the evidence that permits smaller samples.
- Plan cutover, including in-flight cases. Define a rollback trigger that on-call staff can apply without a meeting.
- Train users on scope, escalation, and override; overriding is expected. Add change management per user group.

### 13 Maintain the agent
- Name an owner before go-live, usually the tech lead with the SME lead. The owner keeps runbooks, evals, prompts, and rollback current.
- Put prompt, tool, and model changes through the normal release process: review, eval suite, staged rollout.
- Measure: sampled QA on live output, regression evals on each change (model upgrades too), alerts on drift and cost per case. Wrong cases join the golden dataset. A model upgrade then becomes routine.
- Keep agent and SOP in step, in both directions.

## A repeatable process is as valuable an output as the agent
Other outputs: prioritization checkpoints, MCP servers, runtime, eval suite, acceptance framework, runbooks, and an experienced team. The build is rarely "the long pole"; environment setup, system access, expert time, scope, and sign-off are.

## Additional resources
Links to Anthropic posts on effective agents, Managed Agents, self-hosting, the Agent SDK, secure deployment, tools, success criteria, and evals.

## Acknowledgements
Listed in the header.
