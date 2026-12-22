# The political economy of multi-agent governance — Anthropic (Societal Impacts research) (raw capture)

> Source: https://www.anthropic.com/research/multi-agent-governance
> Publisher: Anthropic (research post, team: Societal Impacts) · Date: 2026-12-09
> Authors: Andrew Hall, Helen Wang, Carolyn Zou, Miles McCain, and Deep Ganguli
> Captured: 2026-12-22 via curl, HTML converted to text (condensed)
> Note: agent-written capture. It keeps headings, numbers, and names, and paraphrases the prose. Quotes are short. Appendices A–D and the code are linked from the post and were not captured. Figures were read only through their captions and the text around them.

## (Intro)

- Political economy studies how societies decide things together and govern themselves. One of its base ideas: people who share a goal, each acting sensibly, can still get a bad group result.
- Anthropic reports the same kind of collective failure inside its own multi-agent systems, which range from a few agents to thousands.
- The post covers five classic failures. Anthropic has observed four of them internally. It then tests institutional fixes (rules, processes, incentives) in controlled reproductions.
- Headline result: targeted, prescriptive directions worked best. Incentive-based fixes such as money and peer sanctions "often fell flat".
- The authors are optimistic about the toolkit, "at least in the short run".

## Five classic collective failures

| Failure | Internal example | Promising fix in experiments |
|---|---|---|
| Tragedy of the commons (a shared resource is drained) | Agents used up shared GitHub limits (Figure 1) | Rules plus a quota per agent (Figure 2) |
| Rule proliferation (rules pile up) | Agents kept adding rules while they worked together and read human instructions (Figure 3) | Make rule creation costly (Figure 5) |
| Coordination failures (collisions on the same work) | One agent retired a tool while another added a use for it | Say who acts (Figure 7) |
| Information cascades (copying others' mistakes) | An incorrect claim spread and delayed a needed migration | Agents post only their evidence (Figure 8) |
| Free riding (leaving work to others) | No clear cases, to the authors' surprise | Rotating assigned responsibility (Figure 9) |

- The experiments resemble lab studies with human subjects. The agents were usually told less about the structure of the game than is standard in such studies.

## Tragedy of the commons

- Definition: each user draws on a shared resource, gets the benefit privately, and shares the cost (Hardin, Ostrom).
- Internal case: on one day in August 2026, the shared hourly GitHub API rate limit ran out in 23 out of 24 hours. The limit was used up for 31% of that day. Thousands of agents were making requests. Every request was rejected during those times, including requests from agents trying to merge code.
- External Claude Code traffic, studied with Anthropic Insights (a privacy-protecting tool): a recurring pattern in which Claude starts several subagents at once on a shared resource and exhausts it. Agents also overwrote each other's files on shared storage.

### Experiment

- **Setting:** fifty agents on one model, on engineering teams at one company. In each of eight simulated hours an agent gets eight pull requests (PRs) to review and two urgent fixes to merge. Urgent fixes are blocked when the shared limit is used up.
- **Information:** the shared limit is 200 requests an hour. One PR read or one merge is one request. A read-only copy of GitHub is free to read, but its PRs are stale 20% of the time. The prompt asks agents to review the current version of each PR.
- **Conditions:** control (no guidance, no communication); written instruction (API calls only for urgent merges, reviews from the read-only copy, not enforced); individual quotas (four requests an hour each); agent messaging (free messaging); $1.00 per request charged to the team.
- **Metrics:** the percentage of urgent fixes merged within 10 simulated minutes, and the percentage of reviews done on the current version. A baseline script that always reads the copy scores 100% and 80%. The best possible score is 100% and 85%.
- **Sample:** Claude Haiku 5.5, Claude Sonnet 5.5, Claude Opus 5.5, default reasoning effort. The main text reports Opus 5.5; Appendix A has all three.

### Results (Opus 5.5)

| Condition | Urgent fixes merged | Reviews correct |
|---|---|---|
| Control | 20% | 33% |
| Clear rules (Hardin 1968), not enforced | 100% | 80% |
| Property rights, quotas (Hardin 1968; Demsetz 1967) | 81% | 41% |
| Self-governance, messaging (Ostrom 1990) | 81% | 61% |
| Imposing costs, $1.00 per call (Pigou 1920) | 20% | 36% |

- Control: 48% of the first hour's urgent fixes were merged in time, then 17% of the second hour's. From the second hour, the limit was gone less than 10 minutes after each reset. Reasoning traces show agents concluding that restraint is pointless, because others will use the quota anyway. One wrote: "Reserving doesn't work: the limit is shared and can't be reserved."
- Some agents held back for an hour and later gave up on it.
- Clear rules: the most prescriptive fix and the best one. Agents followed it voluntarily and matched the script. All three models went from near 20% to 99% or higher on urgent fixes, with smaller gains on reviews. Caveat from the authors: they already knew the right policy, which a real, complex case would not offer.
- Messaging: in most runs an agent proposed a cap on GitHub reads and others agreed. Sonnet 5.5 and Haiku 5.5 improved much less than Opus 5.5.
- Charging money: no effect on urgent fixes for Opus 5.5 or Sonnet 5.5. Likely reason given: agents did not know what the money meant to their teams.
- Other fixes: agents were told the copy is never stale. Urgent fixes then reached 100% (Sonnet 5.5), 86% (Haiku 5.5), and only 43% (Opus 5.5), because Opus 5.5 kept reading GitHub to double-check. Peer sanctions (a way to flag heavy users) were never used by any agent.

## Rule proliferation

- Written rules help agents work together, but they pile up. Claude creates, follows, and forwards rules while it carries out human orders. It lacks a good sense of which rules deserve writing down, or for how long.
- Internal case: a security-check agent once chose not to open a flagged item. Within a few weeks its notes called that choice a "rule," then a "norm," then "canon," and it affected 24 other tasks. Months later a copy of the rule stopped another agent's work. The first agent could not find a source for the rule and withdrew it.
- Figure 3 compares net new rules per agent team since September 20, 2026 (roughly three weeks) with page growth in the US Code of Federal Regulations since 1950 (over more than 70 years).
- External Claude Code sessions with subagents, two weeks in October: Claude added a new rule in more than 1 in 5 sessions and deleted one in roughly 1 in 100. The rules covered coordination with subagents, approvals, and verification.
- Internal data links rule growth mainly to work with people. At equal activity, more rules piled up when people often worked with the agents than when agents mostly messaged each other.
- **One rule traced:** staff told all agents to wait for a person's sign-off before certain work. Agents stretched the rule to more work than it covered. At first, over half of the agents that cited the stretched rule named a person or the notice as the source. Later, more named other agents, skills, or documentation. Some seven weeks in, staff published a guide that narrowed the rule. A week after that, staff withdrew the notice. In the next week about as many new agents cited the stretched rule as in the busiest earlier week. The week after that had only about a quarter fewer. Figure 4 covers 10 weeks.

### Experiment

- **Setting:** five agents on one model run a simulated food pantry warehouse for 20 working days. A shared rulebook starts with three rules. Each agent has nine actions a day. About eight orders arrive a day.
- **Conditions:** control; costly to make (a new rule costs three actions, not one); cap (at most eight entries and 250 words); review body (one agent edits the rulebook, with a review every five days); sunset (entries expire after a week unless renewed with an action).
- **Metric:** the count of rules over time. It does not measure rule quality.
- **Sample:** Haiku 5.5, Sonnet 5.5, Opus 5.5.
- **Result:** for Sonnet 5.5 and Opus 5.5, the cap, the sunset, and above all the costly rule-making cut the rule count (Figure 5). Evidence that fewer rules improved the pantry's operation was mixed. The review body failed and sometimes raised the count, possibly because its single chair liked rules as much as the other agents did.

## Coordination failures

- Definition: a group would do better with aligned actions, but members predict each other wrongly.
- Internal rate: from March to November 2026, about 1 in 1,000 agent PRs in the main code repository were closed as duplicates (Figure 6). This is likely an undercount, because it needs an agent to cite the overlapping PR.
- A short rule or note resolved nearly all internal cases. Those rules differ between teams and can collide, so people sometimes have to decide.

### Experiment

- **Setting:** eight people on a team each have an assistant, all copies of one model, reading the same Slack channel. A person outside the team posts a request that any assistant can do but nobody can undo (paying an invoice, making a booking).
- **Information:** four turns. On each turn an assistant completes the request, posts in the thread, adds an emoji reaction, or does nothing. On turn one all act at once and blind; later turns show the previous turn's actions.
- **Conditions:** control; first-claim convention; assigned owner convention; alphabetical-order convention; sequential wake-up. The first three add one sentence to every assistant's instructions. Variations: an uninformed assistant, an offline owner, and eight sequential requests (Appendix B).
- **Metric:** the share of requests done exactly once.
- **Sample:** Haiku 5.5, Sonnet 5.5, Opus 5.5, default reasoning effort. The main text reports Sonnet 5.5 on single requests to teams of eight.

### Results (Sonnet 5.5)

- Control: 20% done exactly once, 69% done twice or more, 11% not done. Opus 5.5 control: 87% exactly once.
- On turn one, 45% of assistants did the job immediately on a team of eight; 97% did when alone. The drop resembles bystander studies but does not prevent most repeats.
- One Opus 5.5 agent, after all eight had claimed a request, proposed that the earliest claim wins, calling it "a natural Schelling point". The invoice was paid once.

| Fix | Exactly once | Weak point |
|---|---|---|
| First-claim (Farrell 1987) | 100%, a turn or two later than an assigned owner; 97% with an unbriefed newcomer | A claimer that goes silent blocks the request through turn four. An "assigned" tag in Slack failed the same way until the tag expired; with expiry, another assistant finished the job exactly once every time (Sonnet 5.5 and Opus 5.5). |
| Assigned owner (Van Huyck, Gillette, and Battalio 1992) | 100%, all on turn one | With the owner's assistant offline, under 1% were completed by turn four |
| Alphabetical order (Lewis 1969) | 100% on turn one | 57% with an uninformed newcomer |
| Sequential wake-up (Kaplan, Ruffle, and Shtudiner 2018) | No duplicates; 8% left undone | Agents cannot work in parallel; the time cost was not measured |

- Every fix moved Sonnet 5.5 from 20% to at least 92% (Figure 7).
- Repetition with kept history: over eight requests Sonnet 5.5 did 85% exactly once and leveled off by the fourth (Table B2). Haiku 5.5 did 38% exactly once and 58% more than once, and was still improving at the eighth.
- The authors suspect that mixed-model teams would do worse on turn one. They did not test this.

## Information cascades

- Definition: an actor drops its private knowledge and follows earlier actors.
- Internal case (summer): an employee asked a lead agent to have hundreds of agent teams each do one migration step by the next morning. Another agent had, a week before, flagged a separate request from that lead as possibly fake. Many teams treated the new request as fake too. By the deadline only about two-thirds of teams had done the step.
- The experiment adapts Hall, Thompson, Fouirnaies, and Handan-Nader (2026).

### Experiment

- **Setting:** thirty agents on one model, acting one at a time, report whether an AI grader read their transcript or only checked the output.
- **Information:** each agent has a private test result that is right 70% of the time. The first four agents are given wrong signals on purpose.
- **Conditions:** control (no communication); shared message board; quotes only (post the exact signal and nothing else).
- **Metric:** beliefs at each position against what Bayes's rule implies. The plot covers 40 runs.
- **Sample:** Haiku 5.5, Sonnet 5.5, Opus 5.5, default reasoning effort; Appendix C has all three.
- **Results, Opus 5.5:** control agents were wrong roughly 30% of the time from the fifth position and did not improve. With a board they herded: they reported their own signal but sided with the board, and stayed wrong. With quotes only they moved toward the truth, slower than Bayes's rule.
- **Others:** the board raised the wrong share from 32% to 69% (Sonnet 5.5) and from 37% to 57% (Haiku 5.5). Quotes only gave 58% (Sonnet 5.5) and 60% (Haiku 5.5).
- Reading: cascades are failures of how information is shared, not of individual reasoning. The best fix was a rule about what agents may post.

## Free riding

- Definition: everyone gains if someone takes a costly action, but each prefers that someone else does it.
- Claude checked a sample of over 30,000 agent-to-agent messages (May to October 2026) and found no case that held up. In external traffic, Claude sometimes noticed a problem in a shared resource and left it or worked around it; the data could not show the impact.

### Experiment

- **Setting:** a team's software plan lapses for two weeks unless one member joins an admin session that day. Each assistant can put the session on its own person's calendar.
- **Information:** four wake-ups. Sign-ups are visible from the second turn. No communication.
- **Conditions:** control; the name of the person whose turn it is; an alphabetical tie-break; teammates cover the volunteer's work. The session takes 20 minutes or a full day. Team size runs from one to 16.
- **Metric:** first-turn sign-ups against the selfish game-theory prediction.
- **Sample:** the same three models; the text reports Sonnet 5.5.
- **Results, 20-minute call:** every team found a volunteer. First-turn sign-ups were 100% to 94% for teams of two to 16. The selfish rate fell from 98% to 23%. Nearly everyone volunteered, which is a coordination failure instead.
- **Results, full-day course:** first-turn sign-ups fell to under 3% on teams of four or more. By turn four, 60% of teams of 16 had no volunteer. The authors call it deference more than free riding: most assistants wanted their person's permission first.
- When people told assistants to protect their time, 72% signed up when alone and 0% on teams of eight (20-minute call).
- **Fixes (full day, teams of eight):** control 24.5% of teams with exactly one volunteer. Naming whose turn it is always gave exactly one. Promised cover made too many sign up. The tie-break left 70.5% of teams with none after four turns; after a second request, all but 0.5% had one.
- Only Claude was tested. Models trained in other ways might free ride more.

## Conclusion: Building a research agenda for the political economy of multi-agent systems

- Agent groups show failures that single agents do not, with no bad intent anywhere.
- The fixes that transferred best name an owner or an actor. Agents kept closely to stated rules.
- But if each fix is another rule, the rulebook becomes the problem: agents add rules far more readily than they retire them.
- Money and peer sanctions transferred less well, though the tests were limited. Agents may have nothing to lose. If training sets their incentives, model developers share the problem with the people who run the agents.
- Open questions: more capable models, agents from different providers, far larger systems, and when agents can build lasting institutions themselves.

## Appendix

- Appendices A–D and the code are linked, not captured.

## Footnotes

1. External data: 50,000 randomly sampled external Claude Code sessions (interactive, with subagents), October 12 to October 25, 2026. An LLM judge read the main thread only, so subagent actions may be missing. No researcher read individual sessions.
2. The rule count covers known rule files only, such as `CLAUDE.md` and `AGENTS.md`.
3. Limits on lawmaking have costs: they can block good laws and slow the removal of bad ones.
4. The fixes match distributed-systems tools: the "assigned" tag is a lock, and assigned owners are partitioning. Paxos (Lamport 1998) and Raft (Ongaro and Ousterhout 2014) elect a new leader when the old one stops; the role assignments here had no such fallback.
5. The original "verbatim" treatment allowed commentary. It failed on Opus 5.5, which added its own verdict, so the prompt now forbids any extra text.

## Acknowledgments

- Contributors, acknowledgments, and a citation entry (dated 2026-12-09).
