# A practical guide to shipping with Claude Code — Anthropic (claude.dev blog) (raw capture)

> Source: https://claude.dev/blog/the-work-after-you-open-a-pr/
> Publisher: Anthropic (claude.dev blog) · Date: 2026-11-24
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed).
> Byline: Addy Osmani; category "Playbooks"; 16 min read.
> The URL slug says "the-work-after-you-open-a-pr"; the headline is the title above.
> Policy: agent-written condensed paraphrase. Headings, numbers, and identifiers are kept;
> prose and example prompts are paraphrased; only a few short phrases are quoted.

Subtitle (paraphrased): use `/ship` to give Claude Code the follow-up on an open pull request.

## Introduction
- Follow-up work: failing CI, review comments, conflicts after a merge to main. On the Claude
  Code team an agent commonly does it.
- Audience: a developer or tech lead on GitHub without admin rights. Admins are needed only for
  automatic agents on the team's PRs.

## The post-PR process
- Three jobs: find issues, address issues, decide whether to merge.
- **Claude Ship** is three agents: Code Review (generally available), PR Steward (beta), and
  Claude Approvals (beta). `/ship` works before an admin turns on any of them. The merge
  decision lives in branch protections and an optional policy file.
- Commands: `/code-review` (find bugs first; your session), `/ship` (open a PR, review it, keep
  working on it; your session), `/steward` (look after an existing PR; your session), Claude Ship
  (all of a team's PRs; Anthropic's cloud by default).

## On your own PRs

### Getting started today with `/code-review`
- Reviews branch commits plus uncommitted changes for correctness bugs.
- Variants: `/code-review high 1234`; `--fix` (apply findings); `--comment 1234` (post on the
  PR); `ultra` (deeper cloud review).
- Effort runs from low to max. Low shows only the surest findings. The last level is remembered.
- Caveats: `ultra` needs a claude.ai login and can be billed apart from the plan; `/rewind` may
  miss `--fix` edits made in a background review, so commit first; local `/code-review` reads
  `CLAUDE.md` but not `REVIEW.md`.

### Run `/ship` for your next PR
- Without a PR, `/ship`: (1) commits pending changes as `git add -A` would, making a branch if
  needed (Esc aborts); (2) pushes and opens the PR as you; (3) runs `/code-review` unless Code
  Review has covered the commit, and fixes findings it judges valid; (4) watches the PR for up to
  seven days, working on failed checks, conflicts, and comments, until merge or close.
- Run `git status` first: the broad commit surprises people.
- It does not commit files whose names look like secrets, or rule files: `CLAUDE.md`,
  `REVIEW.md`, `.claude/`, `.github/`. In a public repository it commits nothing for you.
- Options: `/ship high`, `/ship 41`, `/ship +my-lint-bot`, `/ship stop`.
- It reads comments from you, people with write access, and the Claude GitHub App. A bot added
  with `+name` is treated as a claim to check against the code.

#### Letting Claude watch the PR
- Runs as you, on your machine, on your quota; closing the laptop stops it. Needs `gh auth
  login`. Watches only PRs that you opened.
- Outside auto mode the watch stops at each prompt. It does not run in bypass-permissions mode.
  On Windows, `/ship` opens and reviews but does not watch.
- Give the watch its own checkout or worktree.
- A `PreToolUse` or `PermissionRequest` hook on Bash in the repo's `.claude/settings.json`
  prevents the watch; the review still runs.

#### Only run the watch on repos you trust
- The watch merges the base branch and runs tests, so anyone who can land on the base branch can
  run commands on your machine.
- Claude is told never to merge. Claude Code also limits `gh` and `git` commands in unattended
  turns, which blocks direct merges and force-pushes. The watch's commits leave out `.github/`,
  `CODEOWNERS`, `CLAUDE.md`, `.claude/`, and git hooks.
- Gaps: test scripts run with your credentials; a message typed during a turn lifts the limits
  for that turn; with auto-merge on, a watch fix can be what lets GitHub merge.
- Git hooks do not apply to the watch's commits and pushes, so put required checks in CI and
  branch rules. `/ship terms` shows the full terms.

### `/steward` for existing PRs
- `/steward 41` runs only the watch part. No number means the current branch's PR.
- It does not run on a PR labeled Steward. One session holds one watch; a new one replaces it.
  Stop with `/steward stop` or `/ship stop`.
- `/steward` runs as you. PR Steward is a separate team service that runs as `claude[bot]`.
- Good fits: red checks, conflict loops. Bad fit: a PR in a design debate.

### Claude escalates bigger calls to you
- Small changes are made; redesign requests and unresolved security issues go to the author.
- At most 3 pushes per issue, then a report of what was tried. The verification post makes the
  same three-round claim.

## In your repo
- Convention for code: `CLAUDE.md` (read by Claude Code, local `/code-review`, Code Review, PR
  Steward).
- Rule for reviews: `REVIEW.md` (Code Review and PR Steward, not local `/code-review`).
- App start-up and test steps: `.claude/skills/verify/SKILL.md`.
- How PRs are looked after: `.claude/skills/steward/SKILL.md` (`/ship`, `/steward`, PR Steward).

### Repeat comments become review rules
- Example `REVIEW.md`: defines Important (wrong results, data leaks, blocked rollback); two
  always-check items (tenant-scoped queries, integration tests for new API routes); at most five
  Nits; skip generated files and lockfiles; file-and-line evidence.
- Code Review ignores the copy of `REVIEW.md` in the PR under review. Some instructions (path
  exclusions, nit limits) count only when the default branch is protected.
- Team bar: a pattern must repeat on at least 2 PRs, and a person approves the rule's PR. Delete
  rules too.

### Repeat setup becomes verify skills
- Example `verify` skill: start with `npm run dev:stack`, wait for `/healthz` on port 3000 to
  return 200, sign in with a seeded account, exercise the flow with a screenshot, report steps
  and evidence. Fix flakiness, because people ignore checks they do not trust.

### Repeat PR maintenance becomes steward rules
- The local watch reads the steward file from the working directory; PR Steward reads it from the
  default branch.
- Example settings `user-invocable: false` and `disable-model-invocation: true` hide it from the
  menu and from automatic use. Example rules: regenerate the lockfile, rerun the flaky
  `e2e-nightly` once, test and lint before a push, leave API design to the author.
- The file cannot change the watch's limits. Review edits to it like CI changes.

## Across your team's PRs

### Standardizing the post-PR process
- Pilot: one repository, a few volunteers, a time limit, an agreed budget.
- Protect the default branch: approval on the latest push, and no bypass for the Claude GitHub App.
- An Owner enables Code Review, and PR Steward in Manual mode (`@claude steward` from a user with
  write access, or author opt-in; `@claude stop` ends it).
- Add an observe-mode approval policy; merging the file enables Approvals.
- Comments can fool PR Steward. Use it only with trusted collaborators.

### Configure your first approval policy
- File: `.claude/approvals.yml` on the default branch. Fields in the example: `version: 1`,
  `mode: observe`, `rules`, `purpose`, `paths`, `nested: inherit`, `verdict` with `claude` and
  `seats`, `advisory: [claude/code_review]`.
- Example policy: two people for all paths, and two for rule files (`.claude/`, `REVIEW.md`,
  `CLAUDE.md`, `CODEOWNERS`, `.github/`).
- `seats` is the number of approving people; the author can take one. After the watch merges the
  base branch, the last commit is a merge commit with no author seat, so the author comments
  `@claude approve`.
- `claude: comments` means Claude will not approve. The strictest matching rule wins.
- Once a policy is on the default branch, automatic Code Review runs only on PRs that match a rule
  naming it. Dropping the advisory line stops automatic reviews.
- An `override` can say: if `claude/code_review = pass`, then `claude: approves` with `seats: 1`.
  Text in a PR can sway Claude's review and so lower the requirement.
- Billing: billed reviews can start from any policy that names Code Review, observe mode included.
- Custom classifiers: `.claude/classifiers/<name>/def.yml`; each run is billed.

### Monitoring and transitioning to enforcement
- After a week or two of observe mode, compare its decisions with reviewers' behavior:
  - would approve, reviewers added nothing: keep the rule
  - would approve, reviewers asked for changes: add a person rule or fix `REVIEW.md`; fix these
    before relaxing anything
  - needs two people, approved at a glance: consider narrowing it
  - needs two people, real questions: keep it
- Claude's approvals count as real GitHub approvals. If a ruleset needs one approval, Claude's can
  satisfy it alone.
- With auto-merge and an author-only policy, a PR can merge with no human action. Decide this per
  path and write it down.
- Lock-down order: (1) rules with no override for paths that need a non-author person, such as
  auth, billing, and CI; (2) remove `mode: observe`; (3) after about five minutes comment
  `@claude approvals rerun` on open PRs; (4) an admin makes the Claude Approvals check required.
- The tools can miss bugs; keep existing tests, scanners, and reviewers.

## Things to try this week
- On the Claude Code team, whoever called the agent is responsible for the change.
- Today: `/code-review`. Next PR: `/ship`, and stay nearby. By Friday: a small PR with the rule
  you repeat most, committed by hand.
