---
okf_version: "0.2"
title: Standing orientation for cloud sessions, December 2026
description: "The SpecKitty cloud environment's standing orientation after Operation False Dawn: what it does, why, and how it differs from a commission's context. Evidence."
doc_status: draft
updated: 2026-12-18T00:00:00Z
type: Context
kind: Hub
tags: [research, standing-orientation, cloud-environment, continuity, delegation, false-dawn, spec-kitty]
audience:
  - profile: architect
    guidance_text: What the operator ruled for the cloud environment, what it guarantees and does not, and the two matters that are yours to decide.
  - profile: kitty-maintainer
    guidance_text: Why every cloud session now starts with the released CLI, its hooks and a standing orientation, and what that orientation is not.
related:
  - research
  - research/standing-orientation-2026-12/commission
  - research/architectural-coherence
  - research/architectural-coherence/d-orientation-and-governance
  - research/architectural-coherence/e-delegation-and-experience
  - handbook/delegating-to-specialists
  - operations/ways-of-working
  - context/operational-debrief-2026-12-12-recover-the-purpose
---

# Standing orientation for cloud sessions, December 2026

*Research evidence, 17 December 2026. A record of an operational
arrangement and of what it means for Wayfinder: evidence and proposals,
not architecture and not a decision of the Architect. One contributing
session, with corrections at landing, working ad hoc; nothing here was reviewed independently. The
commission is on [its own page](./commission.md).*

**Labels.** **[Decision]** is a ruling, with whose it is and whether it is
relayed. **[Observation]** was seen by the contributing session, at the
place cited. **[Relayed]** is someone else's account, named.
**[Interpretation]**, **[Hypothesis]** and **[Proposal]** are this
session's.

**Question.** After Operation False Dawn, the operator set up the
`SpecKitty` cloud environment so that every new session starts with the
same way of working. What does that arrangement do, why does it exist, and
what does it guarantee: continuity of instructions, or continuity of
understanding?

**Short answer.**

- **[Decision, the operator's, relayed]** Sessions in the `SpecKitty`
  environment use the Kitty ecosystem as their operating instruments: the
  released Spec Kitty CLI 4.0.0rc9, its own session hooks, and a standing
  orientation loaded into every session.
- **[Interpretation]** The standing orientation carries **how to start**:
  choose the unit of work, load guidance, consult Wayfinder, keep purpose
  before proxy. A commission carries **what this work is for**. Neither
  carries understanding. Understanding survives a session only where it has
  been written down somewhere a later session will look: for the ecosystem's
  architecture, that place is Wayfinder.
- **[Proposal]** The ways of working are not contradicted by the ruling,
  but they no longer say enough. A proposed amendment is
  [below](#reconciling-the-ways-of-working). The page is ratified, so the
  amendment is the Architect's to accept; it is not made here.

## The arrangement

The operational steps are in Core's how-to,
[Set up a Claude Code cloud environment for Spec Kitty](https://github.com/open-kitty/spec-kitty/blob/ecbc78dfd1f444e25449748990ed7257903a392c/docs/development/how-to/cloud-environment-setup.md)
(at `ecbc78d`, 18 December 2026, after Core #8335), which another session maintains. This
page does not repeat them. It records what the arrangement is for.

**[Observation]** The environment's setup script, read with the
environment tool on 17 December 2026, runs as root each time a container is
built for a new session, and does five things that matter here:

1. **Tooling for the repositories.** CodeGraph, `uv`, a checksum-verified
   Java 25, Graphviz and a pinned PlantUML for Charter's docs, and a warm-up
   of Core's pinned packs when Core is checked out.
2. **The instrument.** It installs `spec-kitty-cli==4.0.0rc9` from the
   Open Kitty release index, first with `uv tool install`, and with `pip`
   into `/opt/spec-kitty-cli` if that fails. A repository's own
   development build is "the product under test", not the instrument.
3. **The standing orientation.** It replaces a marked block in
   `~/.claude/CLAUDE.md`, the user-level instruction file loaded into every
   session. The block says: choose the unit first (Mission, governed Op or
   ad hoc) "whatever the request's wording", citing RC9's `DIRECTIVE_053`
   and `tactic:op-or-mission-selection`; how to load profiles and doctrine;
   research squads before substantial design; what Wayfinder holds and when
   to consult it and contribute to it; purpose before proxy; and how to
   commission other sessions.
4. **RC9's own hooks.** It adds `spec-kitty session-start` as a
   `SessionStart` hook and `spec-kitty session-stop` as a `Stop` hook in
   `~/.claude/settings.json`, replacing earlier Spec Kitty hook entries.
   Each falls back to whatever `spec-kitty` is on the path and never fails
   a session.
5. **A summary** of versions, checkouts and Core's pins at the end of the
   setup log.

**[Observation]** What the hooks did in this session:

- `session-start` printed nothing in Wayfinder, which has no `.kittify/`.
  In a checkout of Core at `b0c15de` it printed RC9's orientation block:
  the two units, and "ALWAYS run `spec-kitty dispatch`" when a request
  uses trigger phrases such as "hey spec kitty" or "use spec kitty to".
- `session-stop` printed nothing in either, with no Op open.

**[Interpretation]** So in a repository that is not Spec Kitty-initialised,
Wayfinder included, the user-level orientation is the only Spec Kitty
orientation a session receives. Where RC9's hook does speak, it keys
dispatch to the wording of the request. The standing orientation removes
that dependence on wording. The two are complementary, not duplicates.

## Why it exists

**[Relayed, the commission]** Operation False Dawn found that no session
ran a Mission or a governed Op, and that guidance arrived late, by relay or
not at all.

**[Observation]** No written record of False Dawn was found: not on
Wayfinder's `main` or its open branches, and not by GitHub search of the
`open-kitty` organisation's code, issues or pull requests. The two
findings above are all this page has of it. The mechanisms the commission
says False Dawn identified are not stated in it, so they are not recorded
here. The links below are this session's reading, not False Dawn's.

**[Interpretation]** Both findings are cases Wayfinder's research had
already described:

- **Guidance that arrives in bulk, late or not at all.** Stream D found
  that governance reaches a participant "either in bulk or nearly not at
  all", and that in one case a ruling may simply not have reached the
  sessions that acted against it: "a delivery failure, not a disregarded
  boundary"
  ([stream D, F2 and F4.4](../architectural-coherence/d-orientation-and-governance.md#f2-governance-text-reaches-a-participant-either-in-bulk-or-nearly-not-at-all)).
- **Loss at hand-over.** Each delegation passes on the objective and less
  of what surrounds it
  ([synthesis supplement](../architectural-coherence/00-synthesis.md#supplement-added-after-this-synthesis);
  [stream E](../architectural-coherence/e-delegation-and-experience.md)).
  Guidance "by relay" is this loss: what the dispatcher knew does not
  reach the specialist
  ([delegating to specialists](../../handbook/delegating-to-specialists.md)).

**[Hypothesis]** One mechanism for "no session ran a Mission or a governed
Op" is visible in the instrument itself: RC9's own orientation appears only
in initialised repositories and directs dispatch only on trigger phrases.
A session whose request did not use them, or that worked in a repository
without `.kittify/`, was never told to choose a unit. Not tested against
False Dawn's sessions.

**[Interpretation]** A standing orientation answers delivery, not
judgement. Stream D's clearest case is one where direction was "present,
explicit, recent and in the assignment itself" and the first draft still
departed from it; a bounded review with the source in hand caught it
([F3](../architectural-coherence/d-orientation-and-governance.md#f3-explicit-direction-at-the-point-of-work-did-not-prevent-the-behaviour-it-named-one-independent-review-did-catch-it)).
The orientation makes the instruments and the knowledge reachable from the
first turn. It does not make them used well.

## Two kinds of context

**[Interpretation]** The commission asks for the distinction between
environment-level orientation and commission-level context. The two differ
in what they carry, who owns them and how they survive:

| | Standing orientation | Commission context |
|---|---|---|
| **Carries** | How we work here: the instrument, choosing the unit, where guidance and knowledge live, purpose before proxy | What this work is for: purpose and guarantee, the unit, boundaries and authority, starting points, an invitation to challenge |
| **Applies to** | Every session in the environment, whatever its task | One objective, one session |
| **Owned by** | The operator, through the environment's setup script | Whoever commissions the work, within authority delegated to them |
| **Changes** | Rarely; when the way of working changes | With each objective |
| **Survives replacing the session** | Yes: a new container rebuilds it | Only if the commission was written down somewhere durable |
| **Survives compaction** | Yes, as far as user-level instruction files are reloaded after compaction (not verified here) | As far as the summary keeps it |
| **Must not carry** | Task specifics, rulings on particular work, architecture | Restated doctrine or architecture that has a home elsewhere |

**[Interpretation]** Neither column carries **understanding**: what has
been learned, what is intended and why, what was rejected, and what is
still open. A session holds that only in its context, and loses it when the
session is replaced or its context is compacted. Continuity of instructions
is what the orientation and the commission give. Continuity of
understanding needs a third thing: a durable place that later sessions are
told to consult, and that working sessions write back to. For the
ecosystem's architecture that place is Wayfinder. Wayfinder's purpose, as
relayed in the commission, is exactly this: to preserve "architectural
intent and accumulated understanding across repositories, undertakings,
environments and sessions".

**[Interpretation]** That is why the orientation does not say what
Wayfinder says, but points to it, and why it asks for findings to come back
"through its contribution practice". A pointer cannot drift from its
target the way a digest can; stream D names a short digest of Wayfinder as
"a second text that can drift from its source"
([implications](../architectural-coherence/d-orientation-and-governance.md#3-implications-as-possibilities-with-their-risks)).

**[Proposal]** What carries the guarantee, then, is three habits, not the
bootstrap alone:

1. **Commissions cite, they do not restate.** A commission names the
   Wayfinder pages, records and decisions that bear on the work, so that a
   replacement session can recover them without its predecessor.
2. **Consequential understanding is written back** while the work runs:
   to Wayfinder for architecture, to the component's repository for its
   own work. A session's context is not a store.
3. **Read-back before work.** Stream D's fifth candidate experiment,
   asking a session to state what must remain true and what is not its
   decision before it starts
   ([section 7](../architectural-coherence/d-orientation-and-governance.md#7-candidate-observations-and-small-experiments)),
   is the cheapest test that the context arrived. The orientation already
   asks commissions to "report outcomes read back, not CI colour".

## Risks and limits

- **[Interpretation]** **Another channel.** A session now holds the
  standing orientation, RC9's hook output, the repository's own agent
  files, the commission, and Wayfinder. Stream D warns that "adding a
  channel without retiring one increases the number of places a ruling must
  reach". The orientation stays safe while it only points and does not
  rule; a ruling written into it would be a second home.
- **[Interpretation]** **Outside version control.** The orientation lives in
  the environment's setup script. It has no history, no review and no
  pull request, and only the environment's owner can change it. That suits
  an operator's arrangement. It does not suit architectural knowledge,
  which is why none should be put there.
- **[Observation]** **The install path is not the one the script
  prefers.** The hooks look first for `/root/.local/bin/spec-kitty`, where
  `uv tool install` puts the CLI. In this session and, seen by the lander,
  in a later one
  (both on 17 December 2026) that path did not exist: the CLI was 4.0.0rc9
  at `/usr/local/bin/spec-kitty`, the `pip` fallback, which suggests the
  `uv` install fails at setup. The hooks found it through their fallback,
  and the orientation's text names "the released `spec-kitty` on PATH",
  not a path, so a session that follows the text finds the instrument.
  **[Relayed, the page's author]** An earlier text of the orientation
  named that path; it was changed the same day, after verification in a
  fresh session.
  **[Observation, the lander]** The `uv` install fails for two reasons the script's
  own comment now names: the session proxy answers its probe of the
  release asset with 401, and RC9 needs `spec-kitty-events` below 12
  (and a tracker 0.5) that the release index does not serve. uv takes a
  package only from the first index that has it, so it does not fall
  back to PyPI (reproduced on 17 December 2026 with
  `spec-kitty-events>=11.5.0,<12`). The `pip` fallback is therefore the
  route that works, not an exception.
- **[Decision, the operator's, relayed by the dispatcher; recorded in the
  setup script's comment]** **An accepted interim risk.** On 17 December
  2026, at about 20:30 UTC, the operator ruled: "Yes, record it as an
  accepted interim risk". RC9 is installed with `pip`, with PyPI as an
  extra index, so its transitive dependencies may come from PyPI. That
  exposes the install to dependency confusion. The risk is accepted for
  the RC9 interim only.
  This is an operational acceptance in the operator role, not an
  architectural decision under
  [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md).
- **[Observation]** **An Op can open where the brief assumes it cannot.**
  In a scratch clone of Wayfinder, `spec-kitty dispatch` opened an Op
  without `.kittify/` and created `.kittify/events/` and `kitty-ops/`. The
  probe Op was closed as done and the clone discarded; nothing was pushed.
  **[Interpretation]** Whether a repository is "Spec Kitty-initialised" is
  therefore a matter of choice, not of what the instrument permits.
- **Not examined.** Whether user-level instruction files are reloaded
  after compaction in every surface; any session other than this one; the
  environment verification that the dispatcher reports is running in a
  fresh session; False Dawn's sessions.

## Reconciling the ways of working

**[Observation]** The ratified
[ways of working](../../operations/ways-of-working.md#tools-coordination-and-traceability)
say:

> **Wayfinder prescribes no execution harness or coordination mechanism.**
> Use Spec Kitty, another tool, or ordinary manual collaboration, as suits
> the work and the governance that applies to you. Wayfinder must stay
> usable by people who use no agentic tooling at all. Don't open Ops or
> Missions just because an agent is doing the work: use them when they
> serve a real coordination, governance or execution need.

**[Interpretation]** The ruling does not contradict this text. It is "the
governance that applies to you" for sessions in one environment, and False
Dawn is evidence that, without it, the need was real and unmet. What the
text no longer does is say enough. Its last sentence was written to stop
ceremony for its own sake. Read alone in the `SpecKitty` environment, it
now points the other way from the orientation every session there
receives, which tells it to choose the unit first and to treat ad hoc
work as the exception that is named.

**What changed and why.** Before: Wayfinder left the choice of mechanism
to each contributor, with a warning against opening Ops or Missions only
because an agent was at work. Now: the operator has ruled, for one
environment, that sessions work through the Kitty instruments and choose
their unit of work before starting, because False Dawn found that left to
choose, no session ran a Mission or a governed Op, and guidance arrived late
or not at all. What has not changed: Wayfinder still prescribes no
harness to its contributors, and must stay usable without agentic tooling.

**[Proposal]** Replace the last sentence of that paragraph with:

> An environment may settle the choice for you: its operator may rule that
> sessions there work through particular instruments, as the operator of
> the `SpecKitty` cloud environment did in December 2026
> ([record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/standing-orientation-2026-12/README.md)). Where such
> a ruling applies, choose the unit of work before you start (a Mission, a
> governed Op, or work outside that governance, said as such) and follow
> the ruling. Where none applies, use an Op or a Mission when it serves a
> real coordination, governance or execution need, not merely because an
> agent is doing the work.

**[Interpretation]** This keeps the guarantee the sentence served (no
ceremony for its own sake, and Wayfinder usable without tools) and states
the one the ruling adds (in a governed environment, the choice is made
deliberately and first).

## What this asks of the Architect

1. **The amendment above.** The ways of working are ratified
   ([ratification](../../context/architect-ratification-2026-12-05-ways-of-working.md)),
   and an approved page is changed only with the Architect's approval
   (ADR-0001). The commission relays the operator's ruling; the
   [glossary](../../context/glossary.md) records that the operator's
   position "confers no authority" in Wayfinder. So the amendment is
   proposed here and the page is not edited. Should it be applied, and
   should the ruling be recorded as a source record in its own words?
2. **Op records in Wayfinder.** The orientation says to commit
   `kitty-ops/<id>.jsonl` with the work. The ways of working keep
   operational traceability "with your chosen mechanism, not in Wayfinder's
   knowledge base". `kitty-ops/` sits outside `docs/`. Should Wayfinder be
   Spec Kitty-initialised, and if so, are Op records at its root
   acceptable, or should Ops for Wayfinder work keep their records
   elsewhere?

## Open questions

- Where is False Dawn's own record, and what mechanisms did it identify?
  This page should cite it, not relay it.
- Does the standing orientation reach the sessions it is meant for? A
  read-back at the start of a few commissions would show it.
- Who keeps the orientation's text true to its targets: the instrument's
  path and version, the doctrine ids, Wayfinder's role? Today it is
  whoever edits the environment.
