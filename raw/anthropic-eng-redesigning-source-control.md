# Redesigning source control at Anthropic — Anthropic (Engineering) (raw capture)

> Source: https://www.anthropic.com/research/redesigning-source-control
> Publisher: Anthropic (Engineering) · Date: 2026-10-13 (updated October 15 with more detail on
> the projects that pioneered techniques used in Scion)
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed).
> Byline: Nick G. and the source control team (S.G., R.K., Dan C., Garrett H., Ben L., Colin M.,
> Joe P.).
> Policy: agent-written condensed paraphrase. Headings, numbers, and identifiers are kept;
> prose and example prompts are paraphrased; only a few short phrases are quoted.

## Introduction
- Coding is no longer the bottleneck. Source control, builds, and CI are, because they were built for
  human scale.
- Around 2,500 changes merged per day in May 2026; over 30,000 per day as of September.
- Anthropic built **Scion**, an in-house version control system, and fully moved its monorepo off git
  in five months. It also built Antique (code review), code search, and source control IAM.

### Growing our monorepo
- Git clones are complete and work offline. That is right for the vast majority of repositories.
- The main branch history alone is almost 100 GB; a compressed working copy is over 25 GB. CI does on
  the order of 25 million checkouts per day. Fetched naively, that is over 600 PB of git traffic a day.
- Shallow clones, sparse checkouts, promisor remotes, several hundred git mirrors, and snapshots
  (seeds) bought time but got harder to operate as the merge rate rose.
- Git was used as a central system whose clients, agents and jobs, are always online.

### Principles for agent-scale source control
Prior art: Google's Piper and Meta's Sapling (footnote 2: its server, Mononoke, and the Bonsai model).
- **Clients are always online.** They fetch data when needed.
- **Client-server asymmetry.** The server does history, blame, commits, merges, and rebases. The
  client keeps a bounded object cache and the working files.
- **A comprehensive source control service.** All queries are also an API, so many jobs need no local
  repo. Automated bisect and revert pipelines depend on this.
- **Everything horizontally scalable.** No full copy of the repo exists anywhere, even on the server.
- **Commits cheap, incremental, and lock-free.** Cost follows the size of the change. Refs are
  discouraged except main and release branches.
- **Working copy optional and sparse.** Jobs can ask the server for a diff or write through the API.
  Virtualized checkouts create files on demand.

### How Scion works

#### Data structures
- A **changeset** is an entry in a write-ahead log: changed files relative to the first parent, plus
  content-addressed pointers to blobs. No packfiles, locks, or ref moves on commit. A ref move is a
  compare-and-swap on one Spanner row.
- **Derived data** (blame, path history, skip lists) is computed from changesets by one recursive
  mechanism, eagerly or on demand, and hidden from the client.

#### Scaling Scion
- Data is content-addressed and immutable, so any server can cache it. Servers act as large caches.
- The `scn` client asks only for the trees and blobs it wants. Requests are resumable.
- Tiers: client → `scion-daemon` (per node) → `scion-cache` (per region) → `scion-server` → Spanner or
  cloud storage. All answer the same RPCs, but tiering is enforced to isolate failures.
- Each tier's cache hit rate is over 99%. The footprint is 200x smaller than the git mirrors in CPU and
  memory. CI and research jobs check out two orders of magnitude faster (seconds, not minutes). CI
  gained 25% CPU capacity.

### What we learned building Scion
- The start coincided with internal access to Claude Mythos Preview and Claude Tag.
- The first git-to-Scion ingestion pipeline was largely handwritten. An early internal snapshot of
  Claude Mythos Preview rewrote it with no further instructions: 20x less memory, 4x faster, implicit
  invariants kept.
- **Small team, fast.** Seven people built Scion, Antique, and half a dozen related systems and
  migrated in five months, while merged code per day grew 10x.
- **Engineers' work changes.** The engineers rate Claude better than them at writing code. They supply
  system understanding and design trade-offs, and often tell Claude "no." Agents break core constraints
  to satisfy a bad pattern: several systems read the commit log linearly to learn when a change merged,
  instead of asking the review tool. Adversarial review works well but can be myopic: one review
  distrusted another internal service, and Claude added excessive validation. Team members still review
  every change request, but for intent, not every line.
- **Quality.** Hermetic simulations of each non-trivial interaction (infrastructure or source control)
  that they had met, plus fuzzing and rate limiting. Claude found an ancestry query that missed an index.
- **Monorepo security.** Access control per repository and per directory. Review tooling expresses
  semantic approval rules, for example comment-only versus sensitive logic changes.
- **Operations.** Claude Tag "superfans": one Slack channel and one Claude per component
  (scion-daemon, scion-cache, the Antique merge queue), with telemetry and logs. They find subtle,
  new issues that ordinary alerts miss; alerts stay in place.
- **Rethinking priors.** A proper merge queue "doesn't make much sense at agent scale" when hundreds or
  thousands of changes merge while tests run. The team could not reproduce a global repository lock and
  invested in post-merge and pre-deploy testing. Concurrent changes can conflict; Claude usually fixes
  them faster than people can identify them.

### Contributing to the wider ecosystem
- Scion is not a general replacement for git. It fits only enormous monorepos with tens of thousands of
  engineers or swarms of agents. Anthropic's token spend is also far above what others would accept.
- It is hard to release: it needs its own review, search, and CI.
- The team expects others to meet these problems over the next six to 12 months. Ideas that git can
  adopt: server designs that differ from the client, server-side RPCs shared by forges, a different
  negotiation protocol, and sparse and shallow features that compose.
