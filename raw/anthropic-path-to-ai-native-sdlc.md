# The path to an AI-native SDLC: where and how to start — Anthropic (claude.com) (raw capture)

> Source: https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start
> Publisher: Anthropic (claude.com resources) · Date: 2026-12-17
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed).
> Byline: Louis Claxton, Reshmi Krishna, Bernard Park; category "Best practices"; 16 min read.
> Reviewers thanked: Andrei Korchagin, Bernard Park, Morgan Westlee Lunt, Tom Deaney, Akshay Surve.
> Items marked "(alt text)" come from the figure descriptions in the live page's HTML.
> Policy: agent-written condensed paraphrase. Headings, numbers, and identifiers are kept;
> prose and example prompts are paraphrased; only a few short phrases are quoted.

## Introduction
- Companion to the AI-native SDLC playbook (plan, design, build, test, deploy, maintain). It answers
  how to start.
- Faster coding alone moves the queue to code review and release evidence.
- New since the playbook: Claude Ship and updates to Claude Security.
- Core advice: find the stage where work waits longest, fix it with one team, then move on.

## Before you begin: the prerequisites
These hold for one team or more:
1. Weekly use of Claude Code on real work. Stripe gave 1,370 engineers a zero-configuration
   setup.
2. Agents can read and check the code and ticket systems: a merged repo map, a short shared
   `CLAUDE.md`, tracked sessions. Claude Ship needs GitHub and a Claude Team or Enterprise plan, and is
   not available with customer-managed encryption keys, the HIPAA configuration, or Zero Data Retention.
3. Sessions export telemetry (usage, cost, tool failures per team).
4. Limits on agent reach come before autonomy. The sandbox cut permission prompts by 84% internally.
   Anthropic's engineers code on remote VMs with an allowlist of destinations.
5. Tests and build run with one command. Repeated checks become verification skills. A tool the team
   designed, such as an MCP server, lets Claude query one or more internal systems.
6. A directly responsible individual (DRI) or team owns the rollout, with a senior champion.

## Step 1: Agree on your overall targets
Shared by engineering, security, product, and release.

### Set goals you can measure
- One number for speed, one for quality.
- Example: in 30 days, median days from ticket to deploy from 20 to 15, with no rise in regression rate
  (reverted PRs over merged PRs).
- Claude Code team target: most PRs merge with at most one person, author included, without more
  reverts or incidents. June to September: merged PRs more than doubled; the reverted share fell by more
  than 40%.
- Intercom used average merged PRs per R&D person and downtime from breaking changes.
- PR counts are easy to get but imperfect. Salesforce and Stanford built an "effective output" metric
  from each commit's quality, complexity, and effort.

### Set your risk levels
- A senior engineer and the control owner sort recent changes into exploration, routine, and critical,
  using regulation, scope of impact, and past incidents, issues, reverts, and fix-forwards.
- The stated goal should be more changes with fewer human approvals. That need not mean more risk: add
  guardrails and AI review before reducing approvals.
- The Claude Code team used a classifier based on its description of the product and risks, and began
  shrinking the CLI startup path.
- A person can still approve every change; the lists say how closely to look. Block may merge a thousand
  agent-orchestrated PRs in one migration, but leaves merges to main and production deploys to people.

### Build a small eval set
- Sources: incidents, reverts, and fix-forwards; bugs missed in review; review comments that found
  real problems. For Anthropic's own set, engineers familiar with the code confirmed the bugs. `/eval-builder` (beta) can help.
- Saved transcripts show tasks, corrections, models, settings, and cost. Corrections make good cases.

### Assign your owners
- Executive sponsor, product owner, tech lead (review policy), security lead from the start, platform
  engineer and release or change manager. `/security-review` and an open-source GitHub Action work
  without the managed products.

## Step 2: Find your bottleneck

### Map your current state and find your longest wait
- Measure one to three months of data per stage: plan (request → requirements approved), design
  (→ spec approved), build and test (→ PR ready), CI (triggered → final result, with queue and reruns),
  review (PR ready → approvals), release (merged → live), maintain (detected → fix live).
- (Alt text example: 15 of 20 days were waiting; deploy review was longest at 7 days, release 3.)
- Maturity levels: at Crawl, people prompt; at Walk, they approve; at Run, they set limits or policies.

### Diagnose the issue and plan your AI native solution
- **Plan.** Crawl: product owner drafts a PRD with Claude. Walk: Claude drafts `intent.md` with a
  governed skill. Run: the intent definition ships as a plugin, and the file is merged to the feature
  branch.
- **Design.** Crawl: design doc with separate assessments. Walk: an accepted `intent.md` triggers one
  `spec.md` with policies applied. Run: for Claude Code, more planning in PRs and prototypes; a team can
  approve its own security review if Claude rates the launch low risk.
- **Build.** Crawl: agree the approach, review each edit. Walk: auto mode from `spec.md` with skills,
  hooks, and `CLAUDE.md`. Run: several isolated sessions with a clear definition of done.
- **Test.** Crawl: inconsistent checks. Walk: `CLAUDE.md` tells Claude to run build, tests, and lint
  before it says it is done. Run: `/code-review` and `/verify` before the PR; evals for setup changes.
- **Deploy.** Crawl: same tests on every PR, manual peer review. Walk: `REVIEW.md` reviews on every PR,
  `/ship`, a code owner approves each PR, and a hook holds Claude's Bash deploy commands for a release
  manager's approval. Run: test impact analysis, PR Steward (beta), Claude Approvals (beta).
- **Maintain.** Crawl: people respond. Walk: a metric breach starts Claude read-only, which writes an
  `intent.md`; Claude Security (beta) scans regularly. Run: Claude opens a PR or starts a pre-approved
  runbook; Claude Tag responds first in Slack; each incident and vulnerability type adds an eval.

## Step 3: Fix the bottleneck you picked

### Prepare for the new process
- Optional workshop: one core feature on an existing repo, a pod of four to six people, masked real
  inputs, at least 10 acceptance cases, policies with owners, access, approvals, everyone on site. Check
  the list two days before; change the use case if inputs are missing.

### Run the change
- Prompt by hand, then automate what works. Write a policy as a skill before enforcing it. Use a hook for
  a rule with no exceptions.
- New agents start in shadow mode: grade on the eval set, assess live changes without acting, compare with
  the team. Rerun evals when a rule, skill, or model changes.

### Compare and expand
- Add teams when the speed target is met and reverts stay flat. (Alt text: slower and more reverts means
  back to shadow mode.)
- One standard for intent format, review policy, and approval gates. Shared plugins get two or three owners
  from different teams; managed settings can install them.

## Your reward for all this hard work? A new bottleneck.
- Anthropic's Deputy CISO finds test and CI the most painful bottleneck after this change.

## Addendum: frequent questions
- **Other tools:** keep them; pick one source of truth per artifact and link each record to its commit.
- **Stop reading code?** For some code, probably; each team decides.
- **Agent-readable code:** context plus deterministic checks. A repo map (areas, build and test,
  conventions, common problems) that the owner corrects. If tests take more than about two minutes, find a
  faster subset.
- **Decades-old code:** start with a small task, not the most fragile system.
- **Large monorepo:** start with one package, per-area commands, block generated and vendored code, add a
  code intelligence plugin, one owner for the setup.
- **Many repos:** trace one real change, connect each source under current access rules, and test Claude
  with questions that senior engineers can answer.
- **Change over several teams:** one spec owner, linked sub-specs, compared for gaps before the build.
