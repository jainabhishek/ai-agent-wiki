# Check an agent's work with outcomes — OpenAI (Agents API docs) (raw capture)

> Source: https://developers.openai.com/api/docs/guides/agents-api/sessions/outcomes
> Publisher: OpenAI (API documentation) · Date: none on the page; accessed 2026-12-22. The OpenAI API changelog dates the feature 2026-12-14 (public beta).
> Captured: 2026-12-22 via curl of the page's .md export (condensed)
> Note: agent-written capture. It keeps headings, event names, parameters, and limits, and paraphrases the prose. The page is mostly code in TypeScript, Python, Go, Java, Ruby, and bash; this capture describes the code and does not copy it. The samples use the model ID `gpt-6-astra`. The date comes from the changelog page (https://developers.openai.com/api/docs/changelog), not from this page.

## (Intro)

- An **outcome** defines success for a session. After the main agent finishes a turn successfully, a separate evaluator checks the work against the criteria.
- If the work falls short, the evaluator says what to fix, and the agent revises on its own while checks remain. The cycle ends on a pass or at the limit.
- Outcomes are for checks that need judgment. A test can check what a script prints; an evaluator can also look at how the script gets there.
- To review actions before they run, the page points to Automatic review.

## Define success

- `input` tells the agent what to do. `outcome.input` tells the evaluator what to review, which evidence to use, and when to ask for a revision.
- The evaluator can read files in the shared workspace. It cannot see the agent's conversation. So the facts to verify go into `outcome.input`, or it points to source files.
- Example: the agent writes a Python script that computes π to 20 decimal places. Two files in `/workspace/outputs/` are checked:
  - `pi.py` must compute π from scratch. A hardcoded string or a precomputed value such as `math.pi` is rejected.
  - `pi.txt` must hold only `3.14159265358979323846`.

## Set an outcome

- At session creation, put `agent.session.input.set_outcome` in `events`. `outcome.model` selects the evaluator's model.
- `max_iterations` is an integer from `1` to `10`. It counts completed evaluations, the first one included. `1` means feedback only. `2` allows one revision and a second check.
- Sample session: `agent.model` and `outcome.model` both `gpt-6-astra`, `environment.type` `openai_hosted`, `stream` true, `max_iterations` 2. The bash sample sends `OpenAI-Beta: agents=v1`.

## Read the verdict

- Every attempt gets a separate turn ID. IDs to store: session and outcome (from `agent.session.outcome.set`) and turn (from `agent.session.turn.completed`).
- The stream must stay open after the turn ends. The verdict comes in `agent.session.outcome.evaluation.completed`.
- The sample loop stops on `verdict` `pass`, or when `iteration` reaches the maximum. It raises an error on `agent.session.outcome.evaluation.failed`, `agent.session.outcome.evaluation.interrupted`, `agent.session.turn.failed`, `agent.session.turn.cancelled`, and `agent.session.failed`, and also if the stream closes before the final verdict.
- Sample event fields: `outcome_id`, `turn_id`, `iteration` 1, `status` `completed`, `verdict` `needs_revision`, `feedback`. The sample feedback says that formatting `math.pi` to 20 places gives 3.14159265358979311600, and asks for higher precision and a new `pi.txt`.
- `needs_revision` with checks left: the agent revises automatically. The application waits for the next verdict. Sending a message meanwhile can interrupt the evaluation.
- `pass`: download the file version that passed, matched by `session_id`, `evaluation.turn_id`, and path.
- `needs_revision` on the last check: no more revisions. Read the feedback before you use the work.
- A failed or interrupted evaluation gives no verdict.

### Recover a missed verdict

- If the stream drops after a turn ends, use the saved IDs to find the evaluation. The first turn and its revisions share one outcome ID, so match on the turn ID.
- List the evaluations for the outcome (`outcome_evaluations.list`; path `/outcomes/{outcome_id}/evaluations`), then retrieve the one that matches.
- Restore the IDs from the application's own storage after a restart. A new session would start a new task.
- Status `queued` or `in_progress`: retrieve it again later. Read `verdict` only when `status` is `completed`.

## Reuse the session

- A session holds one active outcome. A `pass` stops revisions but leaves the outcome active, and later turns use up any `remaining_iterations`.
- Before an unrelated task on the same session, send `agent.session.input.clear_outcome`.
- To replace the outcome, send `agent.session.input.set_outcome` again. The outcome ID changes and the limit starts over.
- Either action interrupts an evaluation that is still pending. It does not cancel the agent's current turn.
