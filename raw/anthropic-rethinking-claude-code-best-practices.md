# Rethinking Claude Code best practices — Anthropic (claude.dev blog) (raw capture)

> Source: https://claude.dev/blog/rethinking-claude-code-best-practices/
> Publisher: Anthropic (claude.dev, "Playbooks") · Author: Lydia Hallie · Date: 2026-12-16 · 38 minutes reading time
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed).
> Capture policy: prose, example prompts, and scripts are paraphrased or summarized; settings keys, commands, and rule strings are kept.

## Intro

Best practices moved from the prompt to the setup. Sessions now run for hours, many at once, some in the cloud, some started by other sessions. Wherever a person leaves the loop, something else must take over: the model, the harness, or the environment. Two questions: is the code still high quality, and does the run stay safe? Four parts: steering, approving, checking, orchestrating.

## REMOVE UNNECESSARY INSTRUCTIONS (Part 1 of 4: Steering)

- Emphatic rules such as `IMPORTANT: always use the auth helper` can make newer models over-apply the rule.
- `/doctor prompt-audit` checks CLAUDE.md and skills against the current model; it changes nothing without approval. Repeat at each model change.
- Remove: code descriptions such as folder structure; "Think hard" (use effort); all-caps IMPORTANT and MUST; step-by-step instructions (a real procedure belongs in a skill); fixes for mistakes from months ago; anything a tool can check, such as formatting.
- Keep only what Claude cannot see from the code, such as a hidden legacy dependency or the exact test command. Give the reason with each rule.
- A "never" or "always" in CLAUDE.md is still up to the model. A rule that must hold belongs in a deny rule, a hook, or a CI check. Keep one plain sentence in CLAUDE.md, because auto mode and Project threads read it.

## LET AUTO MODE APPROVE COMMANDS (Part 2 of 4: Approving)

- Auto mode has been the default permission mode since August. A separate classifier reviews nearly everything except reads and edits in the project. It blocks things such as a force push or `git reset --hard` that you did not ask for. After three blocks in a row, or twenty in total, it asks the user.
- `claude auto-mode defaults` shows the built-in rules.

### Know the limits of auto mode
- August study: 1,053 paid testers; one prompt swapped for a clearly dangerous command. About 14% of people caught it. Auto mode blocked 89% of the same commands. The numbers do not show how often such commands occur in normal sessions. Review production infrastructure changes yourself.

### Remove your old allow rules
- Auto mode ignores very broad ones such as `Bash(*)` or `Bash(python*)`. Specific ones still apply: `Bash(git push *)` also matches `git push --force`, and the classifier never sees it.

### Tell auto mode what you trust
- `autoMode` settings in `~/.claude/settings.json`: `environment`, `allow`, `soft_deny` (block unless explicitly asked), `hard_deny` (block even then). Keep `"$defaults"` in each list, or your list replaces the built-in rules.
- `/auto-mode-setup` drafts it; `claude auto-mode critique` finds ambiguous or redundant rules. `autoMode.classifyAllShell` set to `true` sends every shell command to the classifier.
- By default it trusts only the current folder and that repo's remotes. It can push to the default branch; add `Bash(git push *)` to `permissions.ask` in your own file to prevent that, not in the repo, because cloud sessions would wait.

## SET DENY RULES FOR WHAT YOU CAN'T UNDO

- A deny rule runs before the classifier. A spoken boundary ("don't push until I've seen it") can be lost after a compaction.

### Decide what needs a rule
- Test: if Claude gets this wrong once, can you take it back? Wrong code can be reverted. Lost uncommitted changes and a key in the transcript cannot.
- Rules go in `.claude/settings.json` at the repo root. Examples: `Read(/.env)`, `Bash(git * --hard*)`, `Bash(git checkout -- *)`, `Bash(git clean *)`, `Bash(gh pr merge *)`. Claude Code must start from the repo root to load them.
- A Bash rule matches only the command text: `Bash(git checkout -- *)` does not block `git checkout .` or `sh -c 'git checkout -- .'`. Read rules cover `cat`, `head`, and `sed` only when they name the file.
- An installed mod can approve calls and in some setups wins over a deny rule.

## RUN COMMANDS IN A SANDBOX

- `npm test` looks harmless, but a compromised dependency can read `.env` and send it out. Permissions decide only whether a call runs.

### Limit what a command can reach
- `/sandbox`: the operating system limits files, write folders, and hosts for everything the command starts. The `.env` deny rule is then enforced at that level too.
- Shell tokens stay readable until you list them in `credentials.envVars`.
- "It isn't a security boundary": it catches mistakes, but malicious code can still find a way around it. Commands can read most of the machine by default.
- Strict settings: `enabled` true, `failIfUnavailable` true, `allowUnsandboxedCommands` false, `autoAllowBashIfSandboxed` false. A repo's own settings file can loosen these, so read it before you start Claude in a cloned repo.
- Other keys: `sandbox.network.allowedDomains`, `sandbox.network.strictAllowlist`, `sandbox.excludedCommands`. Linux and WSL2 need `bubblewrap` and `socat`. No native Windows support.

## RUN LONG SESSIONS IN THE CLOUD

- The sandbox covers only shell commands; file tools, MCP servers, and hooks run outside it. A cloud session runs everything on a separate machine with a fresh clone. The GitHub token and network secrets are added after a request leaves the machine.

### Set up your environment
- Four settings: network access (None, Limited, Full; Limited is default), setup script (cached if under about five minutes), environment variables (readable by Claude, so no real secrets), network secrets.

### Start a session
- `claude --cloud "..."` clones the current branch from GitHub, so push first. `/remote-env` selects the environment.

### Limit what can leave the machine
- Smallest key scope; protect the default branch; for private code, uncheck Allow package managers and list only needed domains. `~/.claude/settings.json` does not travel to the cloud. Repo deny rules and hooks load only when the session has one repo, and do not cover the built-in GitHub tools.

## ADD CHECKS CLAUDE HAS TO PASS (Part 3 of 4: Checking)

### Write the tests first
- Acceptance tests define "done" before any code change; a person reviews them. Preferred kinds: end-to-end, property, and differential (same input to old and new code). Commit them, then deny edits, for example `Edit(/tests/acceptance/**)`.

### Let Claude run your app
- A `verify` skill with the exact steps to run the project; `/verify` works without setup. Claude can still skip it, because a skill is only an instruction.

## RUN YOUR CHECKS IN A HOOK

- `/goal`: a model checks after every turn whether the goal is met. For checks that must run, use a Stop hook.
- Exit codes: 0 lets Claude stop; 2 sends it back with stderr; 1 or anything else counts as a broken hook, and Claude finishes. Failing tests usually exit 1, so convert to 2.
- The example runs `scripts/check.sh` only when `CLAUDE_CODE_REMOTE` is `true`, because hooks run outside the sandbox. The short examples have no retry limit. The post suggests asking Claude to add one (three tries), and the full script at the end of the post has it. With the limit, failing code can still pass the hook; run checks again before merge. Hooks are cancelled after ten minutes unless `timeout` is set.
- Deny edits to the hook folder, the settings files, and `check.sh`.

## RUN THE SAME CI ON EVERY PR

- CI runs the same checks regardless of the session. Auto-fix lets Claude respond to failed checks and review comments.

### Protect your checks
- CODEOWNERS for `/.github/`, `/.claude/`, `/scripts/check.sh`, `/tests/acceptance/`, `/package.json`, `/tsconfig.json`. It blocks only if branch rules require the review, also for admins. Move deploy keys to a GitHub environment limited to the default branch. Require the job by name; a skipped job counts as passed.

## LET CLAUDE REVIEW EVERY PR FIRST

- On Anthropic's team, a different session with fresh context reviews every PR, and a separate group of agents double-checks each bug.

### Tell the reviewer what matters
- `REVIEW.md`: what failure means here; a file and line as evidence; skip generated code and CI-covered checks; at most five nits. One PR went through more than fifty rounds of review and fixes overnight. Limit rounds; review only what changed.
- Code Review and `/code-review` load `REVIEW.md` without being told. They use the merged version, so a PR cannot change its own rules. The GitHub Action does not load it.

### Decide what you review
- Small changes such as docs: no person once automated checks are green. Ordinary product changes: one, who can be the person who prompted it. Riskiest: two. The author does not choose the tier; risky paths go in CODEOWNERS.
- Three jobs: a fresh agent finds problems, the working agent fixes them, and rules written before the PR decide the merge.

### Handle what comes back after the PR opens
- `/ship` opens the PR, runs `/code-review`, and works on what comes back. Claude Ship covers a team's repo: Code Review, PR Steward (beta), Claude Approvals (beta; start in observe mode). Every few weeks, turn problems seen in at least two of the last 50 merged PRs into a test, a lint rule, or a `REVIEW.md` line.

## LET ONE SESSION START THE OTHERS (Part 4 of 4: Orchestrating)

- Claude Code Projects (beta): a coordinator session starts a thread per task and sees reports, not every step. The user states the goal and what the code does not show.

### Check what a thread gets from your repo
- Root CLAUDE.md, auto mode, and CI apply everywhere. Repo deny rules and hooks do **not** apply in a cloud Project thread, so CI and review must catch problems.

### Start a session from a schedule or an event
- `/schedule` (research preview), API calls, or Claude Tag in Slack.
- Suggested request limits: three threads at a time, and not two that touch the same files.

## GIVE CLAUDE A BIGGER TASK

- Mapping: steering → the model; approving → auto mode; saying no → deny rules and the environment; checking → tests, hooks, CI, fresh reviewer; session starts → the user or a coordinator.
- Ends with a long setup prompt that covers ten points (instructions, auto mode, deny rules, sandbox, cloud environment, checks, Stop hook, CI, review, Projects) and the full hook script.
