# Don't let infrastructure slow down your agent build — Anthropic (claude.com articles) (raw capture)

> Source: https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build
> Publisher: Anthropic (claude.com articles) · Date: 2026-12-14
> Author: Alexander Bricken (contributors: Alex Paris, Mikaela Grace, Tobias Harrison-Noonan, Michael Segner, Willem Pienaar)
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed)
> Capture policy: agent-written paraphrase of a copyrighted page. It keeps the headings, numbers, and names; quotes are short.

Page labels: Category Best practices · Product Claude Platform · Reading time 20 min. "Notes from the Field" series.

Subtitle (paraphrased): enterprise agent projects stall on data, access, and infrastructure more often than on the agent.

Intro:
- Production-ready means three things: one governed route to systems, a recorded transcript for every run, and quality eval results on realistic business data.
- Delays come from surrounding infrastructure, which several teams own. Anthropic met the same coordination problems itself.
- Of 15 forward deployed engineers (FDEs) asked about recent deployments, 14 said needed infrastructure was missing when work began. One project waited about five months for data access; another about two months for production MCP servers.
- An Anthropic analysis earlier in 2026 of nearly a million tool calls on its public API: almost half were software engineering; finance, sales, and customer service were a few percent each. Suggested reason: software teams already have readable code, a place to run, and tests.
- Figure 1: requesting dependencies early speeds up the life cycle.

## Sample project
A hypothetical accounts-payable agent at a manufacturer. It investigates invoice exceptions (invoice does not match purchase order or goods receipt), reads the three documents and contract terms, picks a cause (missing receipt, freight charge, duplicate), and proposes a resolution. Figure 2: a single call or a coded workflow can be tested step by step; an agent test needs tools, data behind them, and a check on what changed.

## The production-ready stack
Seven pieces:
- Backend access and capacity
- Test case schema and data intake
- MCP gateway: one governed route; decides between frozen copy and production
- Agent runtime: same in evals and production
- Observability platform: every transcript, tied to the versions that produced it, readable by experts
- Evaluation harness: runs, grades, scores; can gate releases and score shadow mode
- Agent release CI/CD pipeline: runs new tagged versions against regression evals and promotes only those that pass thresholds

Security, governance, and compliance also apply but are mostly settled when an enterprise first adopts Claude. Figure 3 shows the flow of cases, runs, transcripts, and expert fixes.

Note, "Ways to build": the guide is for custom builds. Claude Managed Agents runs the loop and several components, with self-hosted sandboxes possible; backend access, test cases, and expert review remain the customer's job.

## What each component does and what happens without it

### 1. Backend access and capacity
- No API access means no tool to call. Exposing it is the system owner's job and can take months.
- Capacity is often overlooked: internal systems are sized for people clicking, not for concurrent agent calls.
- Pro tip: ask owners about connectivity and rate limits, estimate peak load, and run a load test ahead of production.

### 2. A test case schema and data intake
- Run evals on realistic data through the production gateway and runtime. Iterating against them is "hillclimbing".
- Experts rarely can write down years of judgment on request. They can correct a specific case (example: a small overage from one supplier is always freight).
- Pro tip: showing experts real examples is the most reliable way to turn knowledge into rules.
- The older advice of 20 to 50 simple tasks from real failures still holds, but complex agents need complex cases, and experts need realistic data to write them. Labeling competes with daily work and gets postponed.
- Agree on a schema first; one improvised for the first five cases often gets redone. Give an approved submission channel. Historical and handwritten cases must form one test set.
- Closed cases in the business system are worked examples: input plus human decision.
- Large volumes and PII make this hard: start with only the tables the process reads and writes; agree on copy frequency and viewers. Staging or UAT environments can create time-stamped replicas. One engagement kept PII eval data inside the customer's network.
- Hide each case's resolution, and anything recorded later, from the agent.
- Figure 4: a frozen copy gives ground truth before the agent exists.

### 3. An MCP gateway
- Without one, each system is its own integration, approval, credential, security review, and audit log, and moving from eval data to live data means reconfiguring each connection.
- Example servers: Purchasing, Invoices, Supplier master.
- With one: a single authenticated endpoint and URL, plus a separate credential per environment. The gateway checks identity, authorizes each tool, logs every call, and picks the route from the credential. Credentials live in a secrets vault and are fetched at start, never kept in code or config.
- It can serve every AI tool in the company, and it is one point to record calls and responses.
- Figure 5: the same tool call works in both environments; tool quality still decides how well the agent works.

### 4. An agent runtime
- 100 test cases with five trials each is already 500 runs, too many for a laptop in sequence. Without a shared runtime, state is hard to keep between errors, results are not reproducible, and the tested environment is not the deployed one.
- Pin the harness, package it in a container, set network policy and resource limits. Outbound traffic usually goes through an egress proxy that must allow each host. Evals and production both run here. Claude Managed Agents is one option.

### 5. An observability platform
- Without it, failures cannot be explained or fixed. A transcript holds each tool call, what came back, and the next decision, stored durably and searchably with the test case or data ID and versions.
- Experts review here, since engineers cannot judge the business result and experts will not read raw JSON.
- Pro tip: one page with test case, agent answer, expected answer, and transcript; the expert marks right or wrong and says why.
- Example: an agent reported only that some data was unavailable. Traces showed a tool failing on every call because an input key needed trimming; the fix was one line.
- Self-improving loop: a second agent finds common failures across transcripts, turns the main ones into evals, and hillclimbs by changing the first agent or its architecture. Keep a holdout set to detect overfitting.
- The platform needs its own approvals: where transcripts live, who opens them, retention. Host the review page inside the network with single sign-on.

### 6. An evaluation harness
- Without it, an engineer runs tasks by hand into a spreadsheet, and runs stop being comparable.
- It loads cases, starts trials, runs graders, and writes results to observability. During an eval, changes go to a log instead of real systems, and graders check the log. One command should do all of it.
- Build it on synthetic data in parallel with the rest of the stack. After launch it is the regression test for model, prompt, and tool changes.
- Sample production runs for new cases; refresh the frozen copy when the process changes; experts recheck graders regularly.

## What to request in week one

| Request | Ask for | Usual owner | What slows it |
|---|---|---|---|
| Production data access | Read-only access to workstream inputs and outputs | Business unit IT or central platform | Approvals |
| Backend access and capacity | API access per live system, limits, and a replica to load test | System owners | Exposing an API, building the replica |
| Test case schema and data intake | Agreed schema and 5 expert-written test cases | Business sponsor, experts, data governance, system owners | Expert time, data sign-off |
| MCP gateway | One endpoint; separate service identity and route for evals and production | Platform, security | Authentication design, network path |
| Agent runtime | Usually a sandboxed container, the harness, and run management | Platform, security | Security review of sandbox and egress |
| Observability platform | Approved transcript storage, access and retention policy, hosting | Compliance, platform | Deciding transcript sensitivity |
| Evaluation harness | A named engineer with time | Agent team | No dedicated bandwidth |
| Security and compliance requirements | Written security, privacy, and audit list before design | Security, compliance, audit | Requirements spread over teams |

Readiness questions (paraphrased): can the agent read realistic data without touching production; are inputs identical a week apart; does eval-to-production need any agent change; can someone other than the author start a full eval; is there an approved place to deploy; can you open last week's failed transcript and name its agent version; do experts know how many cases, what format, and by when; are requirements in writing; do you know how much agent traffic each system can take.

Ownership split: the agent team owns eval harness and observability; system owners own MCP servers and capacity; access and retention belong to security and data governance; the test set and expert time belong to the business.

## When you don't need all of this
- Still deciding on the use case: prototype on mock data; a live demo persuades more than a diagram.
- A single model call with no tools: a spreadsheet and a short script.
- Only static documents: use a product such as Claude Code.
- An early win with low risk: scheduled tasks in Claude.ai or simple workflows.

Put value before a platform for every use case. One customer asked for platform help; the team agreed to pick a few real use cases first and let them validate the platform.

## Acknowledgements
Listed in the header.
