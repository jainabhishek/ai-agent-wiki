---
title: "Agent-Building Best Practices: Anthropic vs. OpenAI"
type: synthesis
created: 2026-06-21
updated: 2026-12-22
tags: [agents, best-practices, comparison, synthesis]
---

# Agent-Building Best Practices: Anthropic vs. OpenAI

> Side-by-side synthesis of [[anthropic-building-effective-agents]] and
> [[openai-practical-guide-to-building-agents]] — where they agree, where they
> emphasize differently, and the distilled checklist.

## The shared thesis

Both companies, writing from large numbers of real deployments, land on the same
core message: **don't build an agent until you need one, build the simplest
version that works, measure it, and add complexity only when it earns its keep.**
See [[agent-design-principles]].

## Where they agree

| Best practice | Anthropic | OpenAI |
|---------------|-----------|--------|
| **Start simple** | "Simplest solution possible"; single LLM call often enough | "Maximize a single agent first"; incremental approach |
| **Agent ≠ every LLM app** | Workflows vs. agents spectrum | Chatbots/classifiers are *not* agents |
| **Use evals to optimize** | Optimize single calls with evaluation | Baseline with best model, then down-size on evals |
| **Tools are high-leverage** | Agent-Computer Interface (ACI) craft | Standardized, documented, tested tools |
| **Tool clarity > tool count** | Clear descriptions, examples, poka-yoke | 15 clear tools beat 10 overlapping ones |
| **Single → multi only when needed** | Orchestrator-workers when subtasks unpredictable | Manager / decentralized patterns when single agent strains |
| **Watch your abstractions** | Frameworks can hide behavior | Prefer code-first over declarative graphs |

See [[agents-vs-workflows]], [[tool-design]], [[agent-orchestration]].

## Where they emphasize differently

- **Anthropic goes deeper on workflow patterns** — five named, composable
  building blocks (prompt chaining, routing, parallelization,
  orchestrator-workers, evaluator-optimizer). See [[workflow-patterns]].
- **OpenAI goes deeper on production safety** — a full **guardrails** taxonomy
  (relevance, safety, PII, moderation, tool safeguards, rules-based, output
  validation) plus explicit **human-in-the-loop** triggers. See [[guardrails]].
- **OpenAI offers a crisper component model** — Model / Tools / Instructions —
  and concrete instruction-writing advice. See [[agent-core-components]],
  [[agent-instructions]].
- **Anthropic offers crisper principles** — simplicity, transparency, ACI.

The two are largely **complementary**: read Anthropic for the architecture
vocabulary and tool-interface craft; read OpenAI for the component checklist,
orchestration recipes, and the safety layer.

## Distilled checklist

1. **Decide if you even need an agent** ([[agents-vs-workflows]]). Prefer a
   workflow or single call when the path is predictable.
2. **Nail the three components** ([[agent-core-components]]): right model
   (baseline high, then down-size), well-documented tools, clear instructions.
3. **Engineer the tools** ([[tool-design]]): clarity, examples, poka-yoke,
   testing; reduce overlap before adding agents.
4. **Write unambiguous instructions** ([[agent-instructions]]): from real SOPs,
   step-by-step, with edge cases.
5. **Start single-agent with a run loop + prompt templates**
   ([[agent-orchestration]]); split to manager/decentralized only when logic or
   tool overlap forces it.
6. **Layer guardrails and human-in-the-loop** ([[guardrails]]).
7. **Measure with evals throughout; add complexity only when it pays**
   ([[agent-design-principles]]).

## Update: additional Anthropic operational depth (2026-06-21)

Four further Anthropic blog sources now extend this comparison beyond the two
original guides, adding *operational* best practices the OpenAI guide touches only
lightly:

- **Context engineering** — load on demand, let the agent manage/persist its own
  context, design for cache hits. ([[context-engineering]],
  [[harnessing-claudes-intelligence]])
- **Agent harness** — separate brain (harness) from hands (sandbox) via durable
  sessions; co-evolve the harness with the model and prune dead scaffolding.
  ([[agent-harness]], [[anthropic-evolution-of-agentic-surfaces]])
- **Skills & steering** — package procedural know-how as on-demand
  [[agent-skills]]; choose the right steering mechanism for the job
  ([[agent-steering]], [[anthropic-steering-claude-code]],
  [[anthropic-lessons-building-claude-code-skills]]).

These reinforce rather than contradict the shared thesis: the new principles
("ask what you can stop doing," progressive disclosure, harness co-evolution) are
all forms of *start simple and add complexity only when it earns its keep.*

## Update: architecture convergence, Nov 2025 – Oct 2026 (2026-10-12)

Thirty further sources from both vendors narrow the gap noted above. OpenAI now
publishes harness, skills, and context guidance of its own, and the two vendors
reach the same architecture on four points. Per the wiki's scope note, this
compares **architecture only**; per-model prompting advice stays on the
model-scoped source pages.

| Architecture point | Anthropic | OpenAI |
|--------------------|-----------|--------|
| **Hosted agent runtime** | [[claude-managed-agents]]: session, harness, and sandbox behind small interfaces ([[anthropic-eng-scaling-managed-agents]]) | [[openai-agents-api]]: managed Codex harness with durable sessions and hosted or self-hosted sandboxes ([[openai-agents-api-guide]]) |
| **Harness as a reusable runtime** | Interfaces are the stable part; the harness changes as models improve ([[anthropic-eng-scaling-managed-agents]]) | The open [[openai-codex]] harness embeds in a host app, which owns UI, tools, and approvals ([[openai-codex-as-a-platform]]) |
| **Credentials out of the agent's reach** | Vault plus a proxy that swaps a session token for the real MCP credential ([[anthropic-eng-scaling-managed-agents]]) | `domain_secrets` injected by a sidecar, so the model sees placeholders ([[openai-shell-skills-compaction]]); browser sign-in through a dedicated request ([[openai-agents-api-guide]]) |
| **Skills as routed, on-demand context** | Progressive disclosure; short descriptions; lightweight multi-file guides ([[anthropic-new-rules-context-engineering-claude-5]]) | Descriptions as routing logic; root file as a router; trigger evals ([[openai-shell-skills-compaction]], [[openai-rethinking-skills-prompts-gpt-6-astra]], [[openai-testing-agent-skills-with-evals]]) |

Two differences in emphasis remain:

- **Anthropic publishes its containment record in detail**, including risks it
  missed and measured classifier error rates. See
  [[anthropic-eng-how-we-contain-claude]], [[anthropic-eng-claude-code-auto-mode]],
  [[guardrails]].
- **OpenAI frames runtime choice as an explicit three-way decision** (Agents API,
  Agents SDK, Responses API) by who runs the loop and who owns state. Anthropic
  offers the analogous layers ([[claude-managed-agents]], [[claude-agent-sdk]],
  the Messages API) without one decision guide in the ingested sources. See
  [[openai-agents-api-guide]].

Both vendors also tell builders to delete instructions written for weaker models.
That advice is prompting, so the wiki records it per model and does not merge
it here. See [[prompt-tuning-axes]].

## Update: independent convergence in engineering practice (2026-10-12, second batch)

OpenAI's engineering posts on openai.com, ingested on 2026-10-12, describe how
OpenAI builds Codex and its hosted runtime. On several points they reach the
same rules as Anthropic's Claude Code posts, with no sign that either team
copied the other. Independent convergence on architecture is the strongest
evidence this wiki records, so these points are listed here.

| Point | Anthropic | OpenAI |
|-------|-----------|--------|
| **Keep the prompt an exact growing prefix** | Append-only history; never edit or delete earlier messages; send config changes as messages ([[anthropic-prompt-caching-is-everything]]) | Each request appends items so the old prompt is an exact prefix; changing tools, model, sandbox, approval mode, or cwd breaks the cache ([[openai-unrolling-codex-agent-loop]]) |
| **Brain and hands run apart; secrets stay out** | Session, harness, and sandbox behind small interfaces; credentials injected outside the sandbox ([[anthropic-eng-scaling-managed-agents]]) | API service runs the loop, a container runs commands, and an egress proxy injects secrets per domain as placeholders ([[openai-responses-api-computer-environment]]) |
| **Short instruction file that points elsewhere** | Keep `CLAUDE.md` to purpose and gotchas; move the rest to skills ([[anthropic-new-rules-context-engineering-claude-5]]) | A ~100-line `AGENTS.md` works as a table of contents into `docs/` ([[openai-harness-engineering]]) |
| **Objectives over fixed graphs** | Agent loops replace fixed workflows in several Claude case studies ([[agents-vs-workflows]]) | Agents as rigid state-machine nodes failed; objectives plus tools worked ([[openai-symphony-codex-orchestration]]) |
| **Contain injection by limiting damage** | Environment first, model second; an allowlist is a capability grant ([[anthropic-eng-how-we-contain-claude]]) | Defend the sinks: an attack needs untrusted input plus a dangerous capability ([[openai-designing-agents-resist-prompt-injection]]) |

One difference stands out. Codex keeps requests stateless and does not use
`previous_response_id`, to support Zero Data Retention, while OpenAI's own
skills post recommends it for long runs. See [[openai-unrolling-codex-agent-loop]]
and [[openai-shell-skills-compaction]]. Prompting advice from both vendors
stays on the model-scoped source pages, as the scope note requires. The
security comparison in full is on [[prompt-injection]].

## Update: containment and operations for long-running agents (2026-11-24)

Sources from Oct–Nov 2026 show both vendors reaching the same design for
agents that run code on a user's machine or run all the time. As before, this
section compares **architecture only**.

| Point | Anthropic | OpenAI |
|-------|-----------|--------|
| **OS sandbox, not a container, for local coding agents** | Claude Code uses Seatbelt (macOS) and bubblewrap (Linux) for both filesystem and network isolation ([[anthropic-eng-claude-code-sandboxing]]) | Codex uses Seatbelt, bubblewrap plus seccomp, and Microsoft's MXC, so native toolchains keep working ([[openai-inside-the-codex-sandbox]]) |
| **Network only through a filtering proxy** | All traffic goes to a proxy outside the sandbox that enforces a domain allowlist and asks about new domains ([[anthropic-eng-claude-code-sandboxing]]) | A shared proxy filters by domain rules, can pause an unknown domain for approval, and resolves DNS only after approval ([[openai-inside-the-codex-sandbox]]) |
| **A domain allowlist is not enough** | Allowlist down to organization or path and log DNS, because an attacker can own an account on an allowed domain ([[anthropic-securing-coding-agents-enterprise]]) | Broad wildcards or access to DNS services can still leak data through DNS ([[openai-inside-the-codex-sandbox]]) |
| **Trusted control plane, untrusted agent** | Always-on agents: a credential proxy outside the agent's environment; self-hosted Managed Agents keep credentials in the customer's secrets manager ([[anthropic-building-always-on-agents]], [[anthropic-self-hosted-managed-agents]]) | Persistent agents: a trusted gateway in a separate cluster configures an untrusted harness and environment ([[openai-securing-persistent-agents-openclaw]]) |
| **Each agent has its own identity** | A gateway stamps each agent's identity outside its sandbox; coding agents in CI get their own revocable identity ([[anthropic-scaling-multi-agent-teams-fable-5-2]], [[anthropic-securing-coding-agents-enterprise]]) | Each persistent agent acts under its own identity and its own inference credential ([[openai-securing-persistent-agents-openclaw]]) |
| **Trace everything the agent does** | OpenTelemetry GenAI traces from Managed Agents and the APIs; an offline monitor across agents ([[anthropic-agent-observability-claude-platform]], [[anthropic-scaling-multi-agent-teams-fable-5-2]]) | Every turn and every control-plane change of a persistent agent is logged, with tight read access ([[openai-securing-persistent-agents-openclaw]]) |
| **Agent review adds to, not replaces, the gate** | An agent's approval never fills a human approval slot in Claude Code's repos ([[anthropic-solving-code-review]]) | Codex Security is an extra reviewer; the hard CI gate is a scan step that fails at a severity threshold ([[openai-codex-security-review-sdlc]]) |

The prefix rule from the earlier table also got stronger. On OpenAI's newer
models, editing earlier history drops the model's stored reasoning, not only
the cache hit ([[openai-prompting-gpt-6-2]]). Anthropic's append-only rule
([[anthropic-prompt-caching-is-everything]]) already forbids such edits.

One difference is new. **The scope of automatic action review differs.**
OpenAI runs an Auto-review agent on every action of a persistent agent
([[openai-securing-persistent-agents-openclaw]]). Anthropic's always-on design
reviews only higher-risk actions with classifiers, and asks the user about the
most important decisions ([[anthropic-building-always-on-agents]]). Neither
source measures the cost or the miss rate of its choice.

## Update: async work, hosted checks, and a fixed history (2026-12-22)

Sources from Nov–Dec 2026 show four more points where both vendors reached the
same design. This section compares **architecture only**.

| Point | Anthropic | OpenAI |
|-------|-----------|--------|
| **Slow tools do not block the agent** | Async tools in the Messages API and Managed Agents: the application says that a result will come later. Anthropic supplies a wait tool ([[anthropic-async-tools]]) | Async tool calls in the Responses API. The application defines its own wait tool ([[openai-async-tool-calling]]) |
| **History before a reasoning block is fixed** | Opus 5.6 and Sonnet 5.6 return an error by default when earlier turns, tools, or the system prompt change ([[anthropic-prompting-claude-opus-5-6]]) | The Responses API drops the stored reasoning after such an edit ([[openai-prompting-gpt-6-2]]) |
| **A separate evaluator can send the agent back** | Rubrics in Managed Agents use a separate grader agent ([[claude-managed-agents]], [[anthropic-verification-loops-with-skills]]). `/goal` in Claude Code has a model check the goal after every turn ([[anthropic-rethinking-claude-code-best-practices]]) | Outcomes in the Agents API: a hosted evaluator gives a verdict and feedback ([[openai-agents-api-outcomes]]) |
| **Agents get their own scoped credential** | Workload Authorization Grant in Claude Tag and Managed Agents ([[anthropic-workload-authorization-grant]]) | OpenAI engineers co-author the same draft standard ([[anthropic-workload-authorization-grant]]) |

One emphasis differs. Anthropic published controlled measurements of **failures
between agents**: duplicate work, overuse of a shared limit, rule growth, and
errors that spread through a shared board ([[anthropic-multi-agent-governance]],
[[anthropic-emerging-multiagent-systems]]). The wiki has no OpenAI counterpart.

## Caveats & open questions

- Anthropic's *Building Effective Agents* piece is condensed in our raw capture;
  re-verify against the source URL if a claim is load-bearing.
- ~~The deeper Anthropic engineering posts are un-ingested.~~ Resolved: the core
  engineering posts were ingested on 2026-06-21, and most of the rest on
  2026-10-12.
- ~~OpenAI-side depth on harness/context engineering is thin.~~ Partly resolved
  on 2026-10-12 by the Codex, Agents API, and skills sources. OpenAI still has no
  counterpart in the wiki to Anthropic's long-running-harness and eval-noise
  posts. Further resolved on 2026-10-12 by OpenAI's Engineering posts
  ([[openai-harness-engineering]], [[openai-unrolling-codex-agent-loop]]).
- **Still open (2026-11-24):** OpenAI has no counterpart in the wiki to
  Anthropic's eval-noise post ([[anthropic-eng-infrastructure-noise-evals]]) or
  safety-eval method ([[anthropic-eng-building-strong-safety-evaluations]]).
  Anthropic has no counterpart to OpenAI's time-aware, asynchronous agent loop
  ([[openai-time-awareness-async-input-agents]]).
  Partly resolved on 2026-12-22: Anthropic now ships async tools
  ([[anthropic-async-tools]]), and it describes an advisory elapsed-time
  budget ([[anthropic-prompting-claude-opus-5-5]],
  [[anthropic-unhobbling-agent-harnesses]]). No Anthropic source combines the two
  in one loop.

## Sources & pages drawn on

- [[anthropic-building-effective-agents]]
- [[openai-practical-guide-to-building-agents]]
- [[anthropic-steering-claude-code]], [[anthropic-lessons-building-claude-code-skills]],
  [[harnessing-claudes-intelligence]], [[anthropic-evolution-of-agentic-surfaces]]
- [[agents-vs-workflows]], [[agent-design-principles]], [[agent-core-components]],
  [[tool-design]], [[workflow-patterns]], [[agent-orchestration]],
  [[agent-instructions]], [[guardrails]], [[agent-skills]], [[agent-steering]],
  [[context-engineering]], [[agent-harness]]
- [[anthropic]], [[openai]], [[openai-agents-sdk]], [[claude]], [[claude-code]],
  [[claude-agent-sdk]], [[claude-managed-agents]], [[openai-agents-api]],
  [[openai-codex]]
- 2026-10-12 update: [[anthropic-eng-scaling-managed-agents]],
  [[anthropic-eng-how-we-contain-claude]], [[anthropic-eng-claude-code-auto-mode]],
  [[anthropic-new-rules-context-engineering-claude-5]], [[openai-agents-api-guide]],
  [[openai-codex-as-a-platform]], [[openai-shell-skills-compaction]],
  [[openai-rethinking-skills-prompts-gpt-6-astra]],
  [[openai-testing-agent-skills-with-evals]]
- 2026-12-22 update: [[anthropic-async-tools]], [[openai-async-tool-calling]],
  [[openai-agents-api-outcomes]], [[anthropic-workload-authorization-grant]],
  [[anthropic-rethinking-claude-code-best-practices]],
  [[anthropic-prompting-claude-opus-5-6]], [[anthropic-multi-agent-governance]],
  [[anthropic-emerging-multiagent-systems]]
- 2026-11-24 update: [[anthropic-eng-claude-code-sandboxing]],
  [[openai-inside-the-codex-sandbox]], [[anthropic-securing-coding-agents-enterprise]],
  [[anthropic-building-always-on-agents]], [[anthropic-self-hosted-managed-agents]],
  [[openai-securing-persistent-agents-openclaw]],
  [[anthropic-scaling-multi-agent-teams-fable-5-2]],
  [[anthropic-agent-observability-claude-platform]], [[anthropic-solving-code-review]],
  [[openai-codex-security-review-sdlc]], [[openai-prompting-gpt-6-2]],
  [[openai-time-awareness-async-input-agents]], [[prompt-injection]],
  [[agent-identity-and-access]]
