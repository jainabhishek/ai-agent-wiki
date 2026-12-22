# Our PRs doubled every 45 days. Here's how code review kept up. — Anthropic (claude.dev blog) (raw capture)

> Source: https://claude.dev/blog/our-prs-doubled-every-45-days/
> Publisher: Anthropic (claude.dev blog) · Date: 2026-12-08
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed).
> Byline: Mohamed Hegazy; category "Engineering"; 13 min read.
> Items marked "(aria-label)" come from chart descriptions in the live page's HTML.
> Policy: agent-written condensed paraphrase. Headings, numbers, and identifiers are kept;
> prose and example prompts are paraphrased; only a few short phrases are quoted.

Subtitle (paraphrased): June to October, over the Claude Code CLI and the web, desktop, and mobile
apps for Claude, the revert rate fell about two thirds while landed changes rose more than
sevenfold.

## Earlier this year, we had a problem
- PRs opened faster than they cleared.
- Fig A: merged changes per week grew more than 12x in 23 weeks (June 1 to November 15, 2026;
  incomplete data removes the week of July 27). (aria-label: 3,099 in the first week;
  30,323 in the week of November 2; 38,876 in the week of November 9.)
- Two reactions: some teams rubber-stamped each other's PRs in Slack "stamp channels"; others
  kept strict review and carried weeks of backlog.
- Cited: a Harvard study of 655 firms. Coding agents raised PR counts, and time from submission
  to approval rose too. 79% of the firms already used AI code review.
- Author's view: an AI reviewer alone is not enough while a person must approve every change.
- PRs for Claude Code and the Claude apps doubled roughly every 45 days.
- Follows the October post on how the Claude Code team reviews code.

## Making PR approval tunable
- Neither humans on everything nor humans on nothing was acceptable.
- An earlier set of GitHub workflows and bots interacted in ways engineers and DevEx teams could
  not follow.
- **Claude Approvals** (now in beta): a deterministic system that runs a set of checks on each
  change and defines who must approve: a person, code review, or another signal.
- It is fine-grained: classifiers detect the kind of change made to a file, and a policy applies
  on top, instead of marking whole files sensitive.
- Early problem: one PR needed repeated human approval over its iterations. Approvals now
  detects whether the PR's intent or shape changed enough to need a new approval, instead of
  asking after each push. A reviewer can approve with comments and trust later changes to land
  if they stay inside those comments and add no risk or scope.

## Identifying safe changes by looking at outcomes
- Review comments were a poor base for an eval: subjective, inconsistent, not exhaustive.
- Outcomes with user impact have a single source of truth. The team collected 12 months of:
  - incidents, traced to the causing changes
  - public GitHub issues that trended or drew reactions from several users
  - all reverts
  - fix-forwards
  - app-specific signals: for the CLI, each canary not promoted to stable and what blocked it

## Getting Code Review to where green means something
- Goal: green means a high probability that the PR is bug free.
- Code Review was optimized on that data set, on other public data sets, and on industry
  benchmarks. By the end of September it caught close to 80% of the real incidents in the eval.
- Rounds of review were cut by clearer coding standards and fewer, more useful comments.
- Fig B: 95th percentile review rounds per merged PR and median hours to merge, July 6 to
  November 8, 2026. (aria-label: p95 rounds 11 at the start, peak 16 in the week of August 24,
  ending at 7; median time to land about 9 to 14 hours through August, ending at 5.7 hours.)
- Product behavior: skips drafts by default; comments on the pattern, not every instance; favors
  important issues over nits and pre-existing issues; later rounds cover only new changes and do
  not reopen closed findings.

## Deciding what needs human review
- Fig C: June 29 to November 8, 2026. "One human or fewer" counts the author, if human, and
  each approver of the final commit. On November 4 the CLI joined the web and desktop repo. The data
  stops before a move of changes to another code host, which Approvals does not cover.
  (aria-label: weekly share 61.9% in the week of June 29, 87.1% in the week of September 21,
  95.9% in the week of November 2.)
- A separate security scan runs on changes. Classifiers rate risk and scope of impact.
- First attempt: a multi-vector decision tree (risky files, general risk, the change, its size).
  Recall was fine; precision was poor, so too many safe changes were flagged.
- What worked: describe the system (type of product, where the risks are, where a fix is
  costly), then have a classifier ask the model whether the change needs more human input.
- Tuned on historic data with a held-out set, and replayed on the past year's PRs before
  production.
- Result: two sets. Lower risk merges with one human in the loop, usually the person who
  instructed Claude, who reads the code and clicks merge once signals are green. The rest needs
  two humans.

### From one to zero
- Some risk is inherent: billing, user data, security, login, credentials. Some paths always
  need a person for compliance.
- Most changes touch none of these. Low-risk ones were allowed through, with a monitor on
  target metrics.
- Where a change was riskier than expected, the design was usually the problem. Example: a crash
  in the CLI startup sequence, before auto-update runs, costs far more to recover from, and
  most components loaded in that path. The fix is to shrink startup to the minimum set and
  handle exceptions normally afterwards.
- After zero-approval merges were enabled, people still asked for reviews and blocked their own
  changes. Trust took time.
- By early November, 96% of changes in these repos had one human or fewer;
  about a third had no human review, where policy allows.

## The outer loop: checking that quality holds
- Fig D: daily review of reliability, incidents, bugs, and reverts feeds back into the
  classifiers. Eval baselines signal a problem.
- Fig E: reverts per 1,000 merged changes went from 4.9 in June to 1.6 in October; fix-forwards
  are not counted as reverts. (aria-label by month, with merged changes: June 4.9 / 13,362;
  July 3.6 / 13,098; August 2.5 / 30,527; September 1.6 / 58,235; October 1.6 / 100,788.)
- Last three months: Claude chat API availability 99.76% → 99.988%; Claude Code API 99.82% →
  99.985%. The author credits many teams and claims only that more changes did not get in the way.

## Letting teams write their own policies
- One risk classification for different products was either too strict or too loose.
- Now a central default policy covers most code; projects override parts of it. Policy and
  classifier changes follow one process. Claude Approvals supports nested policy files.
- Custom classifiers seen: risk; architecture (invariants); decisions (does a human need to make
  one?); break glass (relax some rules during an incident).
- The security team uses a variant to land large sets of vulnerability fixes quickly.

## From approval to merge
- **PR Steward** (now in beta) gets a PR ready to land: it works on merge conflicts and failed
  tests. It is designed not to approve or merge.
- If main is broken, it waits for the fix and then updates the other branches.
- Tens of thousands of changes a week also forced work on the land and release flows; a later
  post will cover it.

## Focusing on developer experience as an empirical problem
- People spend review time on whether the problem, approach, and trade-offs are right.
- claude.ai web, median times, about three months ago → early November:
  - 5 → 2 hours waiting for approval
  - 11 → 4 hours from landing to production
  - 21 → 8 hours from first push to production
- Approvals is one part; continuous deployment and faster, more reliable review also count.
- No single piece is trusted alone. Each is tested by evals, tuned on past data, and guarded.
