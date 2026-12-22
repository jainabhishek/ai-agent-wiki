# Production monitoring with Codex — OpenAI (Developers blog) (raw capture)

> Source: https://developers.openai.com/blog/production-monitoring-with-codex
> Publisher: OpenAI (Developers blog, topic: Codex) · Date: 2026-11-24
> Authors: Anke Hao, Tony Loehr, Tony Alaniz
> Captured: 2026-12-22 via curl, HTML converted to text (condensed)
> Note: agent-written capture. It keeps headings and the workflow steps and paraphrases the prose. Site navigation is left out. The post says that a demo uses Grafana, Kubernetes, and Codex Security, but the text gives no demo steps, code, or metrics.

## (Intro)

- Subtitle: use telemetry, deployment history, and code to investigate production failures.
- Problem: an on-call engineer gets a night alert and searches logs, metrics, and code by hand to test hypotheses (a recent deployment, a traffic spike, a dependency failure). The authors, who are Codex deployment engineers, see slow investigations and late alerts from manual or patchy monitoring.
- Proposal: Codex starts when the alert fires, gathers the sources, and looks for the root cause with the tools that the team already uses.

## Incorporating Codex

- Think of what you would tell a site reliability engineer (SRE) who is new to your monitoring system.
- Eight steps, in four groups:
  1. Evidence — **Trigger:** an alert, an incident, or an operator request.
  2. Evidence — **Collect evidence:** logs, traces, metrics, runtime state.
  3. Reasoning — **Correlate context:** code, deployments, configuration, incident history.
  4. Reasoning — **Form hypotheses:** causes backed by evidence, plus tests that tell them apart.
  5. Action and approval — **Propose a bounded action:** specific, reversible, tied to evidence.
  6. Action and approval — **Human approval:** one named person authorizes it; then the change is applied.
  7. Verification and learning — **Verify recovery:** check agreed, trusted recovery signals.
  8. Verification and learning — **Document outcome:** findings, decision, result, follow-ups.
- Loops back: a denied proposal is revised; if service has not recovered, investigate again.

## Give it the right access

- Codex needs the context for a judgment (traces, runtime state, deployment history), and instructions that say what the sources are and where they live.
- Access is typically read-only. Start with a small scope and widen it when Codex needs more information; the post ties this to progressive disclosure. Service accounts in each system give granular control.
- Diagram parts: the observability platform (detects alerts, stores evidence), the Codex execution environment (connects evidence, code, and tools), and the model inference layer.

## Proposing a fix

- Instructions require evidence and citations for every judgment, so that a reviewer can follow the rationale.
- Optional: two agents. An executor does the root cause analysis (RCA), and a reviewer challenges its hypotheses.
- Codex then proposes a bounded solution based on the RCA and its citations, ideally with a rollback plan. The form is a report or a PR.

## Reviewing and verifying recovery

- A human approver is the gatekeeper. After the change, Codex and the human check recovery signals in the same sources that Codex could read at the start.
- Codex can also help with the postmortem.

## Creating a repeatable workflow

- Rehearse on representative scenarios, such as past incidents, and feed each lesson into the instructions.
- After a few rounds, turn runbooks into skills. The post recommends this for knowledge that is otherwise "tribal".
- Use the rehearsals to:
  - **Identify the context Codex needs.** List the connectors it used. Run the same incident with fewer sources, and note where evidence runs short.
  - **Revise the instructions.** Find the step where a person corrected Codex, fix that step, and rerun.
  - **Compare agent setups.** Run one incident with one agent, then add a reviewer. Compare the time to root cause, the time to mitigation, and how often a person must correct it.
- When the process is mostly standard, package it as a Codex skill or plugin.
