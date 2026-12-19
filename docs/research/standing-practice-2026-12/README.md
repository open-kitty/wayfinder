---
okf_version: "0.2"
title: Standing practice for dispatching, implementing and landing sessions, December 2026
description: "Where the Operator's runbook for implementing sessions and related practice already live, conflicts and gaps, and a proposed home for each rule. Research, 19 December 2026."
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: Context
kind: Reference
tags: [research, delegation, commissioning, landing, authority, orientation, cloud-kitty, front-door, open-packs]
audience:
  - profile: architect
    guidance_text: The map of your runbook onto existing guidance, the conflicts found, the homes proposed, and the questions that are yours to answer.
  - profile: kitty-maintainer
    guidance_text: Which Open Packs procedures already carry this practice, which amendments are proposed to them, and where the released instrument serves an older text.
related:
  - research
  - context/architect-direction-2026-12-19-implementing-sessions
  - research/standing-orientation-2026-12
  - research/operation-front-door-2026-12
  - research/operation-front-door-2026-12/design
  - research/operation-living-blueprint-2026-12
  - handbook/delegating-to-specialists
  - architecture/domain/organisational-domain
  - operations/ways-of-working
  - operations/repository-governance
---

# Standing practice for dispatching, implementing and landing sessions, December 2026

*Research evidence, 19 December 2026. Evidence and proposals, not
architecture and not a decision of the Architect. One session working as a
governed Op (curator profile), with a squad of three delegates it started,
one of them opposed; not independent corroboration. The view is
**operational guidance placement**: where reusable practice for performing
work has its authoritative home, and how a session reaches it.*

**Labels.** **[Observation]** was read or run by this session at the place
cited. **[Relayed]** is someone else's account, named. **[Interpretation]**,
**[Hypothesis]** and **[Proposal]** are this session's.
**[Decision, relayed]** marks the two answers of the Operator received
after the first draft (Q1 and Q7), each as the dispatcher relayed it
([section 8](#8-questions-for-the-architect)); nothing else here is a
decision.

**Question.** The Operator gave the Root Dispatcher of Cloud Kitty a
standing runbook for sessions that implement a Mission, and asked that it,
and the related dispatcher, commissioning, landing and onboarding practice,
be findable by later sessions without being repeated
([source record](../../context/architect-direction-2026-12-19-implementing-sessions.md)).
Where does each rule already live, where does existing guidance disagree,
what is missing, and where should each rule have its one home?

**Short answer.**

- **[Observation]** Most of the runbook's rules have an existing text that
  says the same. **[Interpretation]** Its section 3, the sequence after the
  work packages, is Open Packs' `mission-wrap-up-sequence` almost step for
  step. Its section 4 is spread
  across that procedure, `landing-contributor-prs`, Core's own guidance and
  Wayfinder's repository governance. Its section 5 is the squad procedure,
  the model-routing tactic and the clean-history tactic.
- **[Observation]** No text read states **authorisation to undertake**:
  that a session asks once to start a Mission run, what that one clearance
  covers (every commissioned work package, review subagents, pushes to its
  own topic branches) and what it does not. **[Interpretation]** Of the
  Operator's four distinctions, consultation is the best covered and
  authorisation the least.
- **[Observation]** The released instrument (RC9) serves an older
  `mission-wrap-up-sequence` that ends at a draft pull request handed to the
  operator: no changelog step, no CI watch and no flip to ready for review.
  It does not resolve the dispatcher, semi-auto or landing procedures at
  all, although the dispatcher procedure tells runners to load the semi-auto
  one through it. The runbook agrees with Open Packs' current text.
  **[Interpretation]** So the decisive gap is **reach**, not text: a
  session following the instrument does not receive the current practice,
  and any new home in Open Packs, internal or foundation, would share that
  fate until a release vendors it.
- **[Proposal]** No new directive. Amend the runner-side standing orders
  (`semi-auto-delivery` today) with one step, placed in Open Packs'
  foundation pack as the Operator has since answered, on authorisation,
  discretion, consultation and separately authorised actions, pointing to
  the existing homes rather than restating them; make three small
  amendments to `mission-wrap-up-sequence`; close the reach gap; and have
  the environments' orientations point, not rule. Nothing has been changed
  outside Wayfinder.
- **[Decision, the Operator's, relayed]** The Operator confirmed the
  runbook first-hand (Q1): asked in the dispatcher's session at about
  10:10 UTC whether he confirmed it, he replied "yes". The confirmation
  was given there, not in this session, and reached it by relay. The
  runbook's text is unchanged; its source record now records it as
  confirmed. It documents the Operator's practice and grants no clearance
  by itself.
- **[Decision, the Operator's, relayed]** Asked whether the practice is
  the Spec Kitty organisation's own or the ecosystem's (Q7), the Operator
  answered "Foundation pack": the built-in pack shipped to every consumer,
  not the internal pack. P1 now places the clearance step there; how that
  bears on `semi-auto-delivery`, which sits in the internal pack today, is
  left open as [Q8](#8-questions-for-the-architect).

**Key.** *MWS* is Open Packs' `mission-wrap-up-sequence`, *SAD* its
`semi-auto-delivery`. *RC9* is the released Spec Kitty CLI 4.0.0rc9 used as
the instrument. *The Lab* is the Custodian Lab's cloud environment. *D4* is
point D4 of the [Native Kitty disposition](../../context/architect-disposition-2026-12-16-native-kitty.md):
a native representation may select or summarise, but must not silently
omit a consequential obligation.

## Contents

1. [Sources surveyed](#1-sources-surveyed)
2. [The runbook mapped](#2-the-runbook-mapped)
3. [The four distinctions mapped](#3-the-four-distinctions-mapped)
4. [Conflicts and gaps](#4-conflicts-and-gaps)
5. [Proposed homes](#5-proposed-homes)
6. [What orientations should point to](#6-what-orientations-should-point-to)
7. [Front Door: what an orienting aid should and should not do](#7-front-door-what-an-orienting-aid-should-and-should-not-do)
8. [Questions for the Architect](#8-questions-for-the-architect)
9. [How this was done, and its limits](#9-how-this-was-done-and-its-limits)

## 1. Sources surveyed

**[Observation]** Read at these revisions, as evidence:

| Repository | Revision | Read |
|---|---|---|
| open-kitty/open-packs | [`89c5503`](https://github.com/open-kitty/open-packs/tree/89c55035a2fc82d2b3e41edd9dda04d70259c5c8) (`main`) | `packs/internal/procedures/` (`cloud-session-dispatch`, `semi-auto-delivery`, `mission-wrap-up-sequence`, `landing-contributor-prs`, `issue-to-mission-delivery`); `packs/internal/directives/` (`cloud-session-orchestration`, `operator-signal-contract`); `packs/internal/anti_patterns/`; `packs/internal/skills/` (`land-pr`, `semi-auto`); `packs/foundation/procedures/` (`adversarial-squad-deployment`, `op-or-mission-lifecycle`, `land-changes-via-pull-request`); `packs/foundation/tactics/` (`model-task-routing`, `op-or-mission-selection`, `clean-linear-commit-history`); `DIRECTIVE_053`, `DIRECTIVE_046` |
| open-kitty/open-packs | [`a3ac32d`](https://github.com/open-kitty/open-packs/pull/425) (pull request 425, open) | `orient-on-entering-work`, `rehydrate-an-undertaking`, `commission-by-reference` |
| open-kitty/spec-kitty (Core) | [`dfb06b8`](https://github.com/open-kitty/spec-kitty/tree/dfb06b810d7c735f3583a34e3e7806d2d4bc09f6) | `CLAUDE.md` (git workflow, internal pack, release); `.kittify/charter/charter.md` (Agent Operating Discipline, Collaboration Strategy, DIRECTIVE_046 section); `CONTRIBUTING.md`; `RELEASE_CHECKLIST.md`; `docs/development/how-to/pr-landing.md`, `cloud-environment-setup.md` |
| open-kitty/spec-kitty-charter | [`956ec71`](https://github.com/open-kitty/spec-kitty-charter/tree/956ec7184b01d8a7f8870b68bd0c58df82a4d906) | `.kittify/charter/charter.md` ("How work lands"); the `PROJECT_001` directive |
| open-kitty/wayfinder | [`ee2beb5`](https://github.com/open-kitty/wayfinder/tree/ee2beb5) | [Ways of working](../../operations/ways-of-working.md); [repository governance](../../operations/repository-governance.md); [delegating to specialists](../../handbook/delegating-to-specialists.md); [organisational domain](../../architecture/domain/organisational-domain.md#decision-authority); [standing orientation](../standing-orientation-2026-12/README.md); [Operation Front Door](../operation-front-door-2026-12/README.md) and its [design](../operation-front-door-2026-12/design.md); [Living Blueprint](../operation-living-blueprint-2026-12/README.md) |
| The Lab's standing orientation | as loaded into this session | The "How we work here" block of `~/.claude/CLAUDE.md`, which the environment's setup script writes |

**[Observation]** Run: the released `spec-kitty` 4.0.0rc9 on the path,
`spec-kitty charter context --include procedure:<id>`, in Wayfinder and in
Core's checkout, for each procedure named above.

## 2. The runbook mapped

Section numbers are the runbook's; MWS and SAD at `89c5503`. The
"Existing home" column is **[Observation]**; "Standing" and "Proposed
home" are **[Interpretation]** and **[Proposal]**.

| Runbook rule | Existing home | Standing | Proposed home |
|---|---|---|---|
| **1. Ask once to start a Mission run** | None. SAD's entry condition is that the operator "has handed" the work, with the scope "agreed before work starts" | **Gap** | SAD, new step ([P1](#p1-authorisation-in-the-runner-side-standing-orders)) |
| **1. No separate approval per work package or review subagent** | SAD: "Inside the agreed scope, run autonomously"; Core charter, Collaboration Strategy: the orchestrator "runs the implement→review loop to completion" | Agrees in effect; not stated as a clearance | SAD, same step |
| **1. A blanket clearance covers every work package** | None | **Gap**, bounded by SAD's pause-and-escalate classes ([C7](#c7-a-blanket-clearance-and-the-gates-it-does-not-lift)) | SAD, same step |
| **2. Push to own topic branches without asking each time** | MWS rebase step force-pushes the branch with a lease; Wayfinder: "Force-push with lease is fine on your own working branch" ([ways of working](../../operations/ways-of-working.md#proposing-changes-and-merging)); `land-pr` skill: a refused push is handed "to the operator" | Agrees; the no-confirmation part is a gap | SAD, same step, pointing to MWS for the mechanics |
| **3.1 Consolidate** | MWS "Consolidate the lanes locally" | Agrees | MWS |
| **3.2 Clean history; bookkeeping apart and squashed** | Tactic `clean-linear-commit-history` ("Bunch administrative and bookkeeping noise together behind one boundary"); MWS compaction step with its tree check; `DIRECTIVE_046`; Core `CONTRIBUTING.md` and `pr-landing.md` | Agrees with Open Packs; **conflicts with Core's landing guide** ([C3](#c3-bookkeeping-kept-apart-or-folded-in)) | MWS, with the sense made explicit |
| **3.3 Rebase onto the main line, then push** | MWS "Rebase onto the canonical remote's main": rebase, re-run affected tests, force-push with lease, "Never push `main`" | Agrees | MWS |
| **3.4 Pre-PR review, lightweight squad** | MWS "Review the rebased branch and fold every finding"; `adversarial-squad-deployment` | Agrees | MWS and the squad procedure |
| **3.5 Remediate: one commit per finding, through profile-loaded, charter-aligned, model-disciplined subagents** | MWS: "Fix every finding … each as its own commit"; squad procedure's dispatch step; `model-task-routing`; Core charter, Agent Operating Discipline; Core `pr-landing.md` "Delegate remediation to subagents" | Agrees; MWS does not say the fixes are delegated | MWS, one sentence pointing to the squad procedure's dispatch step |
| **3.6 Changelog, then push** | MWS "Update the changelog" (owns the rule; fragments are its mechanism (b)) | Agrees; **order differs** ([C5](#c5-order-of-the-changelog-and-the-review)) | MWS |
| **3.7 Draft PR, watch CI to green** | MWS close-out, points 2 and 3 (red classification against the merge base; never skip or retry to green) | Agrees with Open Packs `main`; **absent from what RC9 serves** ([C1](#c1-the-instrument-serves-an-older-close-out)) | MWS |
| **3.8 Mark ready; tell the dispatching session, else the Operator** | MWS close-out point 4 (the implementer flips) and "Hand off to the operator" | Agrees on the flip; hand-off names only the operator ([C6](#c6-hand-off-to-the-dispatching-session)) | MWS |
| **4. Merging, releasing and repository settings stay with the Operator and the appointed Landers** | Anti-pattern `agent-merges-the-mainline`; MWS ("never merge, arm auto-merge or remove a CI-pause label"); `landing-contributor-prs` (claim before touching; auto-merge asked once per run, default no; never change branch protection); Core charter Collaboration Strategy; Wayfinder [authority to instruct merges](../../operations/repository-governance.md#authority-to-instruct-merges) | Agrees on authority. **"Landers" has no defining home** ([C8](#c8-landers-are-practised-but-not-defined)); **merge method differs by repository** ([C4](#c4-merge-method-is-per-repository)) | Unchanged: each repository's governance and landing guide; SAD points to them |
| **4. Releases go to GitHub, never to PyPI** | Core `CLAUDE.md`, Release: "nothing new is published to PyPI" (Core ADR `2026-12-15-1`); Core `RELEASE_CHECKLIST.md` | Core only ([C9](#c9-release-target-scope)) | Core, for Core; question [Q5](#8-questions-for-the-architect) for the ecosystem |
| **4. No push to `main` or to others' branches** | MWS, SAD, `cloud-session-dispatch`, Core `CLAUDE.md` ("Never push to `main`") | Agrees on `main`; "others' branches" is implicit | SAD step, by pointer |
| **4. Relayed clearance is information, not consent** | Wayfinder [organisational domain](../../architecture/domain/organisational-domain.md#decision-authority) ("Referral is not approval", "A record is not a grant", "Saying where one stands confers nothing"); Wayfinder's convention for relayed approvals; pull request 425's `orient-on-entering-work` ("relayed or second-hand instructions"), unmerged | Principle present in Wayfinder; **no operational home** ([C10](#c10-relayed-clearance-has-no-operational-home)) | SAD step for the runner; `commission-by-reference` for the dispatcher |
| **5. "Model disciplined"** | `model-task-routing`; Core charter, Agent Operating Discipline | Agrees | Unchanged |
| **5. "Lightweight" review squad** | `adversarial-squad-deployment` ("distinct lenses over headcount"); Charter: review "proportionate to their risk" | Agrees; the runbook's "does not replace any mandatory review" matches Charter's `PROJECT_001` | Unchanged |
| **5. Bookkeeping commits** | No definition; closest is the clean-history tactic | Partial ([C3](#c3-bookkeeping-kept-apart-or-folded-in)) | MWS compaction step |

**[Interpretation]** Section 3 should not be recorded a second time. MWS
says it is "the single owner of the delivery rules" and that other
procedures "point at these steps rather than restating them"; a copy in
Wayfinder or an orientation would be a second home that has, in its
order, already drifted ([C5](#c5-order-of-the-changelog-and-the-review)).

## 3. The four distinctions mapped

The homes are **[Observation]**; "Standing" is **[Interpretation]**.

| Distinction | Conceptual home (Wayfinder) | Operational home (Open Packs, Core) | Standing |
|---|---|---|---|
| **Authorisation to undertake commissioned work** | [Decision authority](../../architecture/domain/organisational-domain.md#decision-authority): "whether their own delegated authority covers it"; "an authorisation is one exercise of it, bound to the decision and scope that were understood" (Candidate) | SAD entry condition (implicit in the hand-over); `commission-by-reference` (pull request 425): what the performer "may decide" and "must ask for" | **Gap** operationally |
| **Discretion within that undertaking** | [Ways of working](../../operations/ways-of-working.md#authority-and-participation), "Delegated decision-making"; [delegating to specialists](../../handbook/delegating-to-specialists.md): "let the specialist settle ordinary engineering questions" | SAD: "autonomous inside the agreed scope"; `cloud-session-dispatch` point (8): work on a recommendation "must be reversible" | Covered, not named |
| **Consultation on consequential decisions, uncertainties and inconsistencies** | Decision authority: "which decisions require consultation or referral"; "not established" is referred, never answered "by proceeding" (Candidate) | SAD pause-and-escalate classes (a) to (f); `OPERATOR_SIGNAL_CONTRACT`; anti-patterns `deciding-silently`, `decision-drip`, `full-auto-drift`; Core `CLAUDE.md`: escalate "consequential ambiguity" | **Well covered** |
| **Actions requiring separate authorisation** | Decision authority: "Some decisions are reserved to humans"; "Authorities are specific"; Wayfinder [authority to instruct merges](../../operations/repository-governance.md#authority-to-instruct-merges) | `agent-merges-the-mainline`; `landing-a-draft-pr-without-asking`; MWS (no merge, auto-merge or CI-pause removal); `cloud-session-dispatch` (no push to `main`, no tags); `CLOUD_SESSION_ORCHESTRATION` (no sibling writes); Charter `PROJECT_001` (operator approval for contract, architecture and domain changes) | Covered, **scattered**; no single list |

**[Interpretation]** The distinctions need no new Wayfinder concept: the
organisational domain already separates delegated authority, consultation
and referral, and reserved decisions. What is missing is the operational
sentence a runner reads at the start of its run, saying which of its
actions fall under which. The Operator's note, "It clarifies what has
already been authorised", is that sentence's purpose: to state an
existing authorisation, not to widen it.

## 4. Conflicts and gaps

### C1. The instrument serves an older close-out

**[Observation]** In Wayfinder and in Core's checkout, `spec-kitty charter
context --include procedure:mission-wrap-up-sequence` (RC9) returns a
version with nine steps, ending "Open a draft pull request and run a
pre-merge squad" and "Hand off to the operator". Its exit condition is "a
draft pull request is open and handed to the operator". Open Packs' `main`
has thirteen steps, adding the changelog, the docs, the PR-body contract, CI
to green and the flip to ready for review. The runbook follows `main`.

**[Observation]** The same command finds no procedure for
`cloud-session-dispatch`, `semi-auto-delivery`, `landing-contributor-prs`,
`issue-to-mission-delivery` or `op-or-mission-lifecycle` ("No procedure
found for selector"). It does find `adversarial-squad-deployment` and the
`model-task-routing` tactic.

**[Observation]** `cloud-session-dispatch` tells the runner to "load
`spec-kitty charter context --include procedure:semi-auto-delivery` and
follow it". Under RC9 that command fails, so the dispatcher's binding by
reference delivers nothing unless the runner reads the file in Open Packs.

**[Observation]** Core no longer loads the internal pack (Core `CLAUDE.md`,
Operation Saving Grace, 17 December 2026), yet Core's charter still names
`mission-wrap-up-sequence` "(active)" in its DIRECTIVE_046 section. The
procedure resolves there only because RC9 vendors an older copy.

**[Interpretation]** A session that does as its orientation says, loading
guidance through the instrument, receives a close-out that stops one step
before the runbook's and the pack's. This is the strongest finding: it is
a delivery failure of the kind the standing-orientation research names,
"guidance that arrives … late or not at all", not missing text.

### C2. The dispatcher's procedures are reachable only by path

**[Observation]** The Lab's orientation names `cloud-session-dispatch` and
says to read it in `open-kitty/open-packs` `packs/`. Nothing it names leads
to `mission-wrap-up-sequence` or `semi-auto-delivery`. The Front Door
research met the same limit ("`cloud-session-dispatch` cannot be resolved
by selector outside its pack";
[design, section 10](../operation-front-door-2026-12/design.md#10-commissioning-the-counterpart)).
**[Relayed, the discoverability delegate]** In Core, the route to
`mission-wrap-up-sequence` runs through `docs/development/README.md` and an
onboarding page; Core's agent files do not name it.

### C3. Bookkeeping kept apart, or folded in

**[Observation]** Three texts:

- The runbook: bookkeeping commits are "status events, Op and Mission
  records, and other tool-written files", kept in commits apart from
  functional changes, and squashed together.
- Core's `CONTRIBUTING.md`: "compress your own bookkeeping commits
  (fixups, 'wip', formatting-only) into the related work".
- Core's `pr-landing.md`, for contributor pull requests: compress
  "bookkeeping/admin commits — planning notes, fixups, 'wip',
  formatting-only, mission-scaffolding, revert-of-own-typo — into the
  related work commit they belong to".

The clean-history tactic bunches "administrative and bookkeeping noise
together behind one boundary", which is closer to the runbook.

**[Interpretation]** For author noise (fixups, "wip") the texts differ in
sense only: it belongs with the change it fixes. For Mission records they
conflict: Core's landing guide folds "planning notes" and
"mission-scaffolding" into the work commit; the runbook keeps such records
apart. This is a real conflict to settle ([Q3](#8-questions-for-the-architect)),
not a difference of words. **[Proposal]** Once settled, MWS's compaction
step states the treatment of each kind, and Core's two texts point to it.

### C4. Merge method is per repository

**[Observation]** The runbook names "rebase merge". Wayfinder's pull
requests are rebase-merged (Living Blueprint, section 4), and Core's merge
queue rebase-merges (`pr-landing.md`, step 11). But Core's
`RELEASE_CHECKLIST.md` requires `gh pr merge --squash` for release pull
requests and says not to use `--rebase` until the protection workflow
changes.

**[Interpretation]** The merge method belongs to each repository's
landing guide, as `landing-contributor-prs` already says ("with the merge
method the repository uses"). The runbook's rule is right as a default and
wrong as a universal. Since landing is outside an implementing session's
clearance anyway, the implementing session only needs a pointer.

### C5. Order of the changelog and the review

**[Observation]** MWS: rebase, changelog, docs, then the pre-PR review and
its folds. Runbook: rebase, review, remediation, then the changelog.
**[Interpretation]** MWS's order lets reviewers see the changelog entry and
the docs. The difference looks unintended; whether it is is
[Q3](#8-questions-for-the-architect).

### C6. Hand-off to the dispatching session

**[Observation]** MWS hands off "to the operator"; `cloud-session-dispatch`
relays runner reports through the dispatcher. The runbook says to tell the
dispatching session, or the Operator if there is none. **[Proposal]** One
clause in MWS's hand-off step.

### C7. A blanket clearance and the gates it does not lift

**[Observation]** SAD's pause-and-escalate classes (a) to (f) still stop
a run. Charter's `PROJECT_001`
makes "a contract, architecture or domain change that merges without both
squad passes and an operator approval on record" non-compliant.
**[Interpretation]** The runbook's clearance is about starting and
continuing work, not about these decisions, and the Operator's note keeps
"the Operator's preference for erring on the side of consultation". A
standing home for the clearance must say so, or "the entire Mission may
run" will be read as "decide what comes up".

### C8. Landers are practised but not defined

**[Observation]** No repository read defines or appoints a Lander. The
practice is recorded only as evidence: Landers merge by rebase "through
the operator's account under the operator's ruleset exception", after a
claim comment and assignment to the operator
([Living Blueprint, sections 3 to 5](../operation-living-blueprint-2026-12/README.md)).
`landing-contributor-prs` describes the maintainer who lands, and says
"the maintainer is NOT the operator for merge purposes". The runbook's
"defer to anyone else who pushes" matches its advice to cherry-pick
unseen commits rather than overwrite them.
**[Interpretation]** The authority of a Lander is the question Living
Blueprint already left open: keeping apart "the operator's authorisation,
the Lander's execution and the authenticated GitHub identity".

### C9. Release target scope

**[Observation]** "GitHub, never PyPI" is stated in Core, for Core
(`CLAUDE.md`, Release; ADR `2026-12-15-1`). Open Packs states Core's release channel
as a fact ("Spec Kitty is released through GitHub Releases and the release
index", `cloud-session-dispatch`), not as a rule for the ecosystem; its RC9 install fallback keeps PyPI as an
extra index for installing dependencies, which is not releasing.
**[Interpretation]** Whether the rule is Core's or the ecosystem's is
[Q5](#8-questions-for-the-architect).

### C10. Relayed clearance has no operational home

**[Observation]** The principle is in Wayfinder's organisational domain
and in Wayfinder's convention for relayed approvals, which records them as
relayed and asks the Operator in the recording session to confirm
([Living Blueprint commission](../../context/architect-commission-2026-12-18-living-blueprint.md)).
The only operational text is in the unmerged `orient-on-entering-work`,
which asks what the environment and repository say "about relayed or
second-hand instructions".
**[Interpretation]** The runbook's section 1 and section 4 do not
contradict each other: section 1 says the session asks **the Operator**
once, and section 4 says a dispatcher's relay of that clearance is not
the Operator's answer where the environment requires consent in the acting
session. A commission may carry the clearance as information; the acting
session still obtains it as its environment requires.

## 5. Proposed homes

All **[Proposal]**. One home per rule; Wayfinder keeps rationale and
evidence, Open Packs keeps reusable practice, each repository keeps its
own facts, and an orientation keeps pointers.

### P1. Authorisation in the runner-side standing orders

Add one step to the runner-side standing orders, for their owners to word,
**in Open Packs' foundation pack**, as the Operator's relayed answer to Q7
places the practice ([section 8](#8-questions-for-the-architect)). Today
those standing orders are `semi-auto-delivery`, which already holds
"autonomous inside the agreed scope, pausing to escalate", but which sits
in `packs/internal/`. Which foundation artefact carries the step (a moved
or split `semi-auto-delivery`, or an existing foundation procedure) is
not settled here ([Q8](#8-questions-for-the-architect)). In substance:

- **Authorisation.** A Mission run starts on one clearance from the
  Operator, obtained as the environment requires (in the acting session
  where its safeguards need consent there). It covers every commissioned
  work package, the review subagents the run deploys, and pushes to the
  run's own topic branches.
- **Discretion.** Inside it, the runner settles ordinary engineering
  questions without asking (the existing "work autonomously" step).
- **Consultation.** The pause-and-escalate classes and the charter's
  mandatory reviews still stop the run; the clearance does not lift them.
- **Separate authorisation.** Merging, arming auto-merge, releasing and
  tagging, changing repository settings or protections, pushing to `main`
  or to others' branches, and sibling-repository writes, each by pointer
  to its existing home (MWS, `landing-contributor-prs`,
  `CLOUD_SESSION_ORCHESTRATION`, the repository's governance).
- **Relay.** Clearance relayed through another session is information,
  not consent.

**[Interpretation]** Why there and not a directive: SAD is mode-agnostic
runner conduct, `cloud-session-dispatch` already binds it by reference,
and the Operator asked to "prefer improving existing applicable guidance
over adding another overlapping directive". The opposed delegate argued
that consent is the harness's, not doctrine's; the step therefore states
what one clearance covers and defers to the environment on how it is
given, rather than claiming to grant or lift a safeguard.

**[Interpretation]** The first draft noted two limits of SAD as the home:
it is in the internal pack, which Core no longer loads and RC9 does not
serve, and the internal pack is the Spec Kitty organisation's own while
the runbook is meant for "any engineering environment". The Operator's
answer to Q7 removes the second. The first, reach, remains in another form:
the foundation pack reaches every consumer only through a release that
vendors it, and RC9 vendors an older foundation
([C1](#c1-the-instrument-serves-an-older-close-out); P3).

**[Proposal]** Two pointers on the commissioning side, not restatements:
`cloud-session-dispatch`'s "Settle conventions" step says the brief states
the clearance's scope and where it was given; `commission-by-reference`
(pull request 425, itself proposed for the foundation pack) already asks
for what the performer "may decide" and "must ask for", and needs only to
name the new step as the source.

### P2. Three amendments to `mission-wrap-up-sequence`

1. The compaction step states how author noise and Mission records are each treated, once Q3 is answered ([C3](#c3-bookkeeping-kept-apart-or-folded-in)).
2. The review-and-fold step says fixes may be delegated to profile-loaded
   subagents under model routing, by pointer to the squad procedure's
   dispatch step.
3. The hand-off step reports to the dispatching session where there is
   one ([C6](#c6-hand-off-to-the-dispatching-session)).

### P3. Close the reach gap the instrument opens

Settle how a session in each environment reaches the practice it is told
to follow ([C1](#c1-the-instrument-serves-an-older-close-out),
[C2](#c2-the-dispatchers-procedures-are-reachable-only-by-path)): the
current `mission-wrap-up-sequence`, and SAD, which `cloud-session-dispatch`
binds by a selector RC9 cannot resolve. Candidates, for Core's and Open
Packs' owners: the next release vendors the current texts; the dispatch
procedure binds by repository path and revision instead of by selector;
or Core's charter stops calling the close-out "active" while it is served
only from an older copy, or says which text applies. Until then, a
commission that binds the close-out names the procedure at a pinned Open
Packs revision. **[Interpretation]** That is a selection that keeps its
provenance, which the Front Door research reads as compatible with D4
([design, section 10](../operation-front-door-2026-12/design.md#10-commissioning-the-counterpart));
D4 itself rules on native representations.

### P4. Leave the rest where it is

Merge authority: each repository's governance. Merge method and landing
mechanics: `landing-contributor-prs` and each repository's landing guide.
Release target: Core, unless the Architect rules otherwise ([Q5](#8-questions-for-the-architect)).
Model routing and squads: the existing tactic and procedure. Wayfinder adds
no rule.

### P5. Interim home

Until P1 merges, the [source record](../../context/architect-direction-2026-12-19-implementing-sessions.md)
is the only written home of sections 1 and 2. It is relayed, and the
Operator has confirmed the runbook as his practice
([Q1](#8-questions-for-the-architect)). A commission could cite it as the
Operator's confirmed practice; it still grants no clearance by itself, and
a session obtains its clearance from the Operator as its environment
requires ([C10](#c10-relayed-clearance-has-no-operational-home)).

## 6. What orientations should point to

**[Interpretation]** The standing-orientation research holds that an
orientation carries "how to start" and points rather than rules, because
"a pointer cannot drift from its target the way a digest can"
([standing orientation](../standing-orientation-2026-12/README.md#two-kinds-of-context)).
That holds here.

**[Proposal]** For the Lab's and Cloud Kitty's standing orientations, which
their setup scripts write and which this session has not changed, add at
most three pointers to the existing "Choose the unit first" and
"Coordinating sessions" lines:

1. **Implementing a Mission:** conduct by Open Packs `semi-auto-delivery`,
   close-out by `mission-wrap-up-sequence`, both read in `packs/internal/procedures/`
   because the released instrument does not serve the current text
   ([C1](#c1-the-instrument-serves-an-older-close-out)).
2. **What a clearance covers and what stays separate:** the foundation
   step proposed in P1, once merged; until then, the source record (P5),
   pointed to as the Operator's confirmed practice, relayed.
3. **Landing:** `landing-contributor-prs` and the repository's own landing
   guide; landing is outside an implementing session's clearance.

For bootstrap qualification, Cloud Kitty can test one journey: a fresh
implementing session, given only the orientation and a commission that
points, finds the clearance's scope and the current close-out within a few
reads, and still asks the Operator where its environment requires consent
in the acting session.

## 7. Front Door: what an orienting aid should and should not do

**[Observation]** Front Door concluded on 19 December 2026 without a
Receptionist skill; what stands is the commissioning counterpart, the use
of existing artefact kinds, and the orientation, rehydration and
commissioning procedures proposed in Open Packs
([design, note](../operation-front-door-2026-12/design.md)). The
Receptionist's sixth question, "who may decide what, and which actions
need someone else", is proposed, in unmerged Open Packs pull request 425,
to live in `orient-on-entering-work`'s step "Find the decision
boundaries".

**[Proposal]** Whatever carries that question, it:

- **does** point to where authorisation and its limits are stated (SAD's
  step once it exists, the repository's governance, the source record while
  it is the only text), with each source's standing (relayed or
  first-hand, confirmed or not) reported as it is; and it reports each matter as
  present, absent or not established;
- **does** keep "not established" apart from "no one may", as the
  organisational domain asks;
- **does not** grant authority, relay a clearance as consent, answer a
  consent prompt, administer permissions or environment settings, or rank
  which source applies.

The Operator's request says the same of the Receptionist; with no
Receptionist, it applies to `orient-on-entering-work` and to any
environment orientation.

## 8. Questions for the Architect

Constraint questions, not patches.

- **Q1. Confirmation.** The runbook reached Wayfinder by relay. Does the
  Architect confirm it, first-hand, as the standing practice to place,
  before any of P1 to P3 goes to Open Packs' or Core's owners?
  **[Decision, the Operator's, relayed]** Answered at about 10:10 UTC on
  19 December 2026. In the dispatcher's session the dispatcher asked "Do
  you confirm the relayed implementer runbook first-hand?" and the
  Operator replied "yes". The dispatcher relayed the exchange to this
  session; the answer was not given here. Recorded in the
  [source record](../../context/architect-direction-2026-12-19-implementing-sessions.md#confirmation).
- **Q2. Home of the clearance.** Should the scope of one Mission clearance
  live in Open Packs' runner-side standing orders (P1), as recommended, or
  in each commission only, as the opposed delegate argued, with no
  standing text at all?
- **Q3. Order and bookkeeping.** Is the runbook's order, review before the
  changelog, intended, or does `mission-wrap-up-sequence`'s order stand?
  And are Mission records (status events, planning notes, scaffolding)
  kept apart from functional commits, as the runbook says, or folded into
  them, as Core's landing guide says ([C3](#c3-bookkeeping-kept-apart-or-folded-in))?
- **Q4. Landers.** Is "Lander" a role to define, and where is a Lander's
  appointment recorded for each repository, given that Wayfinder records
  who may instruct merges only for Wayfinder?
- **Q5. Release target.** Is "GitHub, never PyPI" Core's rule or the
  ecosystem's? If the ecosystem's, which artefact holds it?
- **Q6. Ops.** The runbook excludes read-only Ops. Does its clearance
  cover a governed Op that changes content and closes through
  `mission-wrap-up-sequence` (an Op enters it at its compaction step)?
- **Q7. Pack layer.** Is this practice the Spec Kitty organisation's own
  (internal pack, as P1 first proposed) or the ecosystem's (a foundation
  procedure, reachable wherever Open Packs' foundation is loaded)?
  **[Decision, the Operator's, relayed]** Answered at about 07:30 UTC on
  19 December 2026: "Foundation pack". The Operator gave the answer to the
  dispatcher of the Custodian Lab, which relayed it to this session as the
  practice belonging "in the foundation pack (built-in, shipped to every
  consumer), not the internal pack", quoting the answer verbatim as
  "Foundation pack". It was not given in this session. P1 is adjusted to
  it.
- **Q8. Placement consequences.** With the practice in the foundation
  pack, and `semi-auto-delivery` in the internal pack today: does
  `semi-auto-delivery` move to the foundation whole, or split, its
  ecosystem-neutral conduct (orientation, grounding, pause-and-escalate,
  the clearance step) going to the foundation and its Spec Kitty specifics
  (the RC9 install route, the internal directives it binds) staying
  internal; or does the step go into an existing or proposed foundation
  procedure instead? Do `mission-wrap-up-sequence` and
  `cloud-session-dispatch`, also internal and bound to it, follow? And
  does the foundation version reach Core, which no longer loads the
  internal pack, only once a release vendors it (P3)? **[Interpretation]**
  These are Open Packs' owners' to settle, within the Operator's answer;
  this page does not settle them.

## 9. How this was done, and its limits

- **[Observation]** One session, as a governed Op on a topic branch,
  surveyed the decisive sources itself and started three delegates on a
  lighter model, each with its profile loaded: a cartographer (rule by
  rule, all four repositories), an opposed reviewer (the case for
  recording nothing new) and an analyst (a fresh session's
  discoverability). Their findings were checked first-hand where this page
  relies on them: the older RC9 close-out and the unresolved selectors
  (run), the release-PR merge method, Core's bookkeeping wording,
  `PROJECT_001`, `orient-on-entering-work`'s relay clause and the `land-pr`
  refusal line (read).
- **[Observation]** The opposed delegate's claim that the runbook pushes
  before review, where MWS does not, was not upheld: MWS's rebase step also
  force-pushes. Its argument against standing consent rules shaped P1 and
  is put as Q2.
- **[Observation]** A pre-PR review by one further delegate (reviewer
  profile, stronger model) spot-checked 24 quotes and observations against
  the sources and found them accurate. It raised four major findings, all
  folded: the reach failure of SAD itself, Core's landing guide on
  bookkeeping, observations mislabelled in the short answer, and proposals
  resting on an unconfirmed relay (now Q1).
- **Limits.** The delegates were started by this session and are not
  independent of it. No fresh session was run; discoverability was traced
  by reading. Cloud Kitty's own orientation was not read, only the Lab's.
  Nothing in Open Packs, Core, Charter or any environment was changed.
