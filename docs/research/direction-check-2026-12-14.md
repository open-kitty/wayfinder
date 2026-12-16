---
title: "WTF landed in 72 hours, and does it point the right way"
description: "Debrief and assessment of the work merged into Core and Charter, 11 to 14 December 2026, read against Wayfinder's direction. Evidence and recommendations only."
doc_status: draft
updated: 2026-12-14T00:00:00Z
type: Context
kind: Reference
tags: [research, core, charter, integration, roadmap, debrief, sense-making, historical-record]
audience:
  - profile: architect
    guidance_text: Read the executive summary, the assessment table and the last two sections. Nothing here is decided.
  - profile: kitty-maintainer
    guidance_text: Part 1 says what landed in your repository. Part 2 says which of it bears on a later Charter integration.
related:
  - research
  - research/evolutionary-bridge-2026-12/debrief
  - plans/roadmap
  - plans/charter-integration-dependencies
  - context/sense-making-meta-model
  - context/design-debrief-2026-12-12-capability-before-integration
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
---

# WTF landed in 72 hours, and does it point the right way

**Spec Kitty · Executive debrief with assessment** (window report, Markdown only)

| AS OF | WINDOW | SCOPE | FOR |
|---|---|---|---|
| 2026-12-14, 06:57Z | 2026-12-11T06:57Z to 2026-12-14T06:57Z | Core `4b9b2852379b`, Charter `b03865580a35`, Wayfinder `ec033e5` | [The Architect] · the dispatching session |

This page reports what was merged into Core (open-kitty/spec-kitty) and
Charter (open-kitty/spec-kitty-charter) in 72 hours, and reads it against
Wayfinder's direction and the
[Sense-making meta model](../context/sense-making-meta-model.md). It was
commissioned by the dispatching session on the Architect's behalf, as input
to an updated plan and roadmap. It is evidence and advice. Nothing in it is
an architectural decision and nothing in it is approved.

> [!NOTE]
> **Historical evidence record.** The investigation finished on 14 December
> 2026. This page is kept as written and is not revised to follow later
> decisions. Its findings, interpretations and recommendations are the
> investigation's own, at the pinned revisions and within the
> [limits](#limits) it states. Rulings made on the strength of it are
> recorded elsewhere, not here.

**Labels.** **[O]** observed in a repository at the pinned commit.
**[S]** read by a sub-reader this session briefed, not re-read here unless
marked ✔. **[T]** relayed by the dispatching session, not verified.
**[I]** interpretation. **[R]** recommendation.

## Executive summary

**Bottom line.** The 72 hours did not move the ecosystem against the
documented direction, and did not move Charter into Core either. The two
repositories advanced in parallel. Charter added capability at speed and
changed its contract freely, which is what the direction of 12 December asks
of an unwired service. Core mostly removed liabilities and repaired its own
landing and upgrade paths. No governance responsibility moved from Core to
Charter. Core still calls no Charter operation, and its own Python charter is
about as large as it was. Little that landed makes integration harder. What
does stand in the way is small and mostly not code: no named baseline, no
integration undertaking with an owner, and three descriptions of the
integration plan that disagree.

| Measure | Core | Charter | Source |
|---|---|---|---|
| Pull requests whose commits reached `main` in the window | 125 | 47 | [O] git, see [limits](#limits) |
| First-parent commits | 346 | 146 | [O] |
| Lines added / removed, all files | 159,182 / 226,193 | 53,278 / 8,349 | [O] |
| Of which three regenerated CI timing files | 264,696 changed | (none) | [O] |
| `src/specify_cli` net | +6,427 / −24,119 | | [S] |
| `tests` net | +14,442 / −61,668 | | [S] |
| Core's Python charter, `src/charter` | +371 / −537; 77,521 Python lines at head | | [S] |
| Import lines from `charter` in `src/specify_cli` | 574 in 132 files (591 in 143 before) | | [S] ✔ at head |
| Calls from Core to the Charter service | 0 | | [S] |
| Contract change fragments added | | 22, of which 11 breaking | [S] ✔ count of 22 |
| Governance responsibilities transferred | 0 | 0 | [I] |

**What we need from [the Architect]** is in
[the last section](#decisions-for-the-architect): six decisions, of which
the first three are enough to start an integration undertaking.

## Part 1. The debrief

### Core: 125 pull requests in seven clusters

| Cluster | Pull requests | Commits | Lines + / − |
|---|---|---|---|
| A. Landing, placement and status integrity | 29 | 126 | 14,345 / 2,067 |
| B. Upgrade floor and migrations | 15 | 64 | 6,483 / 47,436 |
| C. Dead mechanisms removed | 15 | 29 | 796 / 16,198 |
| D. Test suite and gate pruning | 29 | 55 | 1,717 / 25,322 |
| E. Layering and module ownership | 7 | 18 | 1,013 / 809 |
| F. Core's own Python charter | 6 | 16 | 703 / 886 |
| G. CI, release, docs tooling and repository governance | 24 | 38 | 134,125 / 133,475 |

**A. Landing, placement and status integrity.** #8043, #8047, #8048, #8050,
#8052, #8053, #8054, #8066, #8076, #8081, #8084, #8101, #8102, #8111, #8127,
#8138, #8146, #8147, #8148, #8162, #8163, #8164, #8169, #8170, #8187, #8188,
#8210, #8226, #8227. The largest cluster by commits. It closes the defect the
[Evolutionary Bridge debrief](./evolutionary-bridge-2026-12/debrief.md) put
first: a late verdict written where nobody reads it (#8149, fixed by #8162,
20 commits). It also refuses to commit a status log that lost events (#8187),
refuses a write when Mission metadata is absent (#8188), stops a killed
consolidation blocking the next one (#8101), and honours the user's commit
signing setting (#8170). #8043 puts the orchestrator API's
`consolidate-mission` behind an explicit opt-in. [O]

**B. Upgrade floor and migrations.** #8041, #8058, #8088, #8132, #8134,
#8137, #8142, #8145, #8156, #8159, #8165, #8171, #8172, #8180, #8207. Core
now refuses projects below version 3.2.7 and gates mutating commands there.
#8132 alone removes 40,783 lines; 102 migrations and six helpers went with
it. [O] [S]

**C. Dead mechanisms removed.** #8055, #8067, #8077, #8078, #8080, #8082,
#8086, #8090, #8091, #8116, #8131, #8157, #8166, #8203, #8214. An unused
version-control abstraction (#8055), a retrospective gate chain nothing
called (#8082), unread tracker configuration (#8091). #8086 retires the
compatibility shim registry and sets a rule: no new compatibility shims;
callers migrate in one change. [O] [S]

**D. Test suite and gate pruning.** #8042, #8044, #8061, #8062, #8064,
#8069, #8070, #8071, #8072, #8073, #8074, #8075, #8089, #8092, #8093, #8094,
#8105, #8106, #8108, #8112, #8129, #8136, #8141, #8158, #8194, #8196, #8211,
#8215, #8235. Tests that could not fail, duplicates and tests of their own
fixtures were removed. #8092, #8093, #8094 and #8106 remove about 2,780 lines
that pinned the wording of pack content authored in Open Packs. #8215 retires
the central size baseline. [O] [S]

**E. Layering and module ownership.** #8167, #8181, #8182, #8189, #8190,
#8193, #8213. Names and rules move to the package that owns them: the Mission
base location into `kernel` (#8181), refusal types into one module (#8189),
git topology out of the charter package into `kernel` (#8193). #8182 imports
six value types from the external Events package instead of defining them.
#8213 makes the status package import without loading charter activation.
[O] [S]

**F. Core's own Python charter.** #8063, #8065, #8068, #8079, #8104, #8195.
#8063 removes write methods from six artifact repositories, leaving the
offering read-only. #8195 records the three-wheel packaging plan as cancelled
and describes `charter.offering.api` as Core's seam for offering reads.
#8065 and #8068 add a cache and a shared read pass to the in-process
activation. [S]

**G. CI, release, docs tooling and repository governance.** #8039, #8040,
#8049, #8103, #8107, #8109, #8113, #8114, #8126, #8130, #8139, #8150, #8155,
#8168, #8185, #8202, #8206, #8208, #8209, #8212, #8217, #8220, #8223, #8232.
Eleven of these are automated regenerations. #8040 refuses to publish over
different bytes. #8039 rewrites Core's own release gate: the Legacy line
(rc9 to 4.0.0) gates on local integrity and release controls, and Charter and
Events service work moves to a successor milestone. Core's documents say this
awaits the Architect's ratification. [O] [S]

### Charter: 47 pull requests in six clusters

| Cluster | Pull requests | Commits | Lines + / − |
|---|---|---|---|
| H. Applicable environments (I-1) | 8 | 65 | 21,636 / 4,217 |
| J. Authority and composition | 9 | 17 | 13,260 / 2,660 |
| K. Reads and startup for a consumer | 5 | 7 | 4,287 / 640 |
| L. Operation and architecture records | 8 | 24 | 2,464 / 448 |
| M. Design notes and experiments | 7 | 14 | 7,215 / 163 |
| N. Build, supply chain and repository governance | 10 | 19 | 4,416 / 221 |

**H. Applicable environments.** #741 (with #747 stacked in it), #735, #748,
#749, #750, #751, #754, #760. The capability the Architect preferred for
rc.4. Packs declare facets; items carry applicability conditions and
considerations; obligations are applicable, inapplicable or undetermined; a
directive's enforcement is served on every effective read (#754). The
`applies_to_languages` filter is removed, not aliased. #749 demonstrates it
on the book project. #750 cuts a context walk from 57 calls to 26. [O] [S]

**J. Authority and composition.** #714, #726, #733, #736, #744, #745, #746,
#755, #758. Scoped bearer tokens with five scopes (#746, ADR-0087);
collisions judged per closure (#745); additive presets (#755); a guarantee
that modify authority cannot undo established choices (#758); a list of held
activations (#733). [O] [S]

**K. Reads and startup for a consumer.** #737, #742, #753, #765, #767.
Provenance and tags on item reads; a consumer quickstart and diagnosable
errors (#753). [O]

**L. Operation and architecture records.** #705, #711, #718, #719, #730,
#732, #740, #743. ADR-0086: the deployer decides how the service runs. #719
retires the routing proxy, shadow reads and per-operation switch of ADR-0021
as the target architecture, keeping the contract as the seam and a generated
client. ADR-0022 gains a note: no compatibility between candidates while
unwired. One writer per configuration root (#732, #743). [S] ✔ for #719

**M. Design notes and experiments.** #709, #721, #727, #728, #731, #762,
#764. Drafts, none a decision. #721, #727 and #731 work out values, creeds
and principles on the meta model. #764 runs five scenarios on real Open
Packs content. #719's ecosystem note lists the gaps between Charter and
Core's charter journey by journey. [S]

**N. Build, supply chain and repository governance.** #695, #700, #703,
#708, #710, #716, #756, #757, #759, #766. Verified build tool archives; a
generated Python client exercised against the built service in CI (#716);
Purpose before proxy adopted (#700). [O] [S]

## Part 2. The assessment

Progress is judged here by capabilities gained, responsibilities
transferred, liabilities retired and guarantees preserved, as the steer
relayed with this commission asks, and not by the counts above.

| Cluster | Capability | Responsibility moved | Liability retired | Against the direction | For Charter integration |
|---|---|---|---|---|---|
| A | Core lands work without silent loss | None | A confirmed data-loss class | Neutral | Neutral; see note 1 |
| B | Upgrade refuses what it cannot carry | None | 102 migrations | Serves | Eases; see note 2 |
| C | None | None | About 16,000 lines; the shim registry | Serves | Eases, and constrains staging; see note 3 |
| D | None | None | Low-value verification; pins on pack wording | Serves (Purpose before proxy) | Eases |
| E | Packages closer to standing alone | Inside Core only | Cross-package imports | Serves | Eases, with one duplication; see note 4 |
| F | Faster in-process charter | None | Write paths on the offering | Mixed | Mixed; see note 5 |
| G | Safer publication | None | A release gate tied to integration | Serves | Eases; see note 6 |
| H | Context reaches guidance | None | The language filter | Serves | Eases the model, moves the target; see note 7 |
| J | Distinct authorities | None | Unscoped access | Serves | Eases; breaking for any consumer |
| K | An independent consumer can start | None | None | Serves | Eases |
| L | Deployment is the deployer's | None | The proxy and shadow plan | Serves | Eases; leaves stale plans; see note 8 |
| M | None yet | None | None | Serves | Neutral; see [the meta model](#against-the-sense-making-meta-model) |
| N | A checked Python client | None | Unverified build inputs | Serves | Eases |

**Note 1. Core's coordination grew.** [O] Cluster A adds about 12,000 net
lines, 1,159 of them in `mission_runtime`, and registers new refusal codes in
the orchestrator API at 1.39.0. [I] This is Core restoring guarantees it
already owed, in its own domain. It neither pre-empts a Charter
responsibility nor waits on one. It does enlarge a public surface in a
release line that the roadmap treats as a separate undertaking.

**Note 2.** [I] Every migration removed is one that will not need to
understand a project whose governance moved to the service.

**Note 3. No new shims.** [S] #8086 sets the rule that callers migrate in one
change. [I] This agrees with the ruling that retires proxy and shadow (E7-D4)
and with "avoid aliases, dual mechanisms". Its consequence for a roadmap: the
integration cannot be staged behind a compatibility layer in Core, so each
increment has to be a whole capability moved, with its callers.

**Note 4. One duplicate reader.** [S] #8213 stops the status package loading
170 charter modules by adding a Core-local reader of a Mission's type, held
to the charter reader by a parity test. [I] Decoupling landing from
governance is what integration needs. The cost is a second definition of one
fact, and a test that will need a new counterpart when the Python charter
goes.

**Note 5. Core's Python charter.** [S] `src/charter` imports nothing from
`specify_cli`, and an architectural test enforces it ✔. #8063 leaves the
offering read-only behind one module. [I] Those two facts make the offering
the cleanest place to cut. Against that: #8065 and #8068 invest in the
in-process activation that
[Charter's ADR-0084](https://github.com/open-kitty/spec-kitty-charter/blob/b03865580a35b1a1060e1a1a2a45df67940bce2e/docs/adr/0084-the-charter-service-holds-the-authoritative-active-charter.md)
means to replace, and #8190 makes the charter package the owner of the asset
tier order used by Core's runtime resolver. The first is small and useful to
today's users. The second is an ownership question: when the Python charter
is retired, a rule Core's runtime depends on needs a home, and nothing says
whether that home is Charter's.

**Note 6. Core's release gate.** [S] #8039 states that nothing requiring
Charter or Events service integration gates 4.0.0. [I] This matches the
roadmap ("no additional service integration is introduced into it") and the
steer's distinction between what completes a release and what may still
integrate. It is recorded in Core as pending the Architect's ratification.

**Note 7. A moving target, on purpose.** [S] 22 contract fragments landed in
72 hours, 11 breaking; the directory holds 60 fragments, 25 breaking ✔
(the dispatching session relays 61 and 26 [T]). No service release has
followed rc.3. [I] This is the direction being followed, not drift. It also
means that today there is no Charter revision an integration could be
qualified against.

**Note 8. Three accounts of the plan.** [S] Charter's
`docs/plans/milestones.md` still describes the "4.x cutover" ✔. Core's
`docs/plans/4-0-0-milestone-roadmap.md` says the Python offering "stays in
core and is replaced in place" behind `charter.offering.api` ✔. Charter's
delivery plan says the replacement is an integration undertaking for which
no plan exists. [T] The Charter tracker's milestones and epics #6 and #69
describe the retired plan, and there is no integration epic.

### What makes later change harder

- **Duplication that persists.** [S] Core resolves governance with 77,521
  lines of its own Python and calls no service. Each day both evolve, the
  [ecosystem note's](https://github.com/open-kitty/spec-kitty-charter/blob/b03865580a35b1a1060e1a1a2a45df67940bce2e/docs/plans/engineering-notes/charter-ecosystem-journeys-gaps-2026-12-12.md)
  list of semantic differences can grow: an absent kind means "none" in
  Charter and "all" in Core; presets and the floor differ. [I] The window
  closed several such gaps on the Charter side and opened none that this
  reading found.
- **Wrong ownership, latent.** [I] The asset tier order (note 5) and the
  project pack that Core synthesises (Charter #452 [T]) are Core-side
  mechanisms on Charter's side of the line.
- **Scaffolding for a retired arrangement.** [S] Core carries a
  `CHARTER_SERVICE` launch policy scoped per worktree and marked not
  launchable ✔. It was not touched in the window. ADR-0086 makes that
  arrangement one option among several.
- **Vocabulary drift.** [S] Charter's contract kinds are directive, tactic,
  styleguide, toolguide, paradigm, procedure, agent profile and others,
  including `mission_type`, `step_enhancement` and `routing_catalog`, which
  are workflow terms. [I] None is new in the window. They matter for the
  coming domain model: whether a tool that consumes a workflow artefact owns
  it is open (D-M).

### What eases Charter integration

- Core's charter package depends on nothing above it, and its offering is
  read-only behind one module (#8063, #8195).
- Core's tests no longer pin Open Packs wording (#8092, #8093, #8094, #8106).
- Core already consumes one external contract package for shared types
  (#8182), which is the pattern a generated Charter client would follow.
- Charter has a generated Python client checked in CI (#716), a list of
  activations (#733), inline bodies (#750), scoped tokens (#746) and a
  quickstart (#753). Five of the gaps the ecosystem note listed closed in
  the window.
- The proxy and shadow plan is retired on the record (#719), so there is one
  intended shape: HTTP, a generated client, fail closed, one authority.
- Core's release no longer waits on integration, and integration no longer
  waits on Core's release (#8039).

### Against the Sense-making meta model

| Element | In Charter at the pinned commit | Moved in the window |
|---|---|---|
| Current Context | Facets, environment facts, applicability conditions [S] | Yes: cluster H is this element |
| Behaviours (guidelines, practices, procedures) | The activatable kinds; enforcement served on reads [S] | Yes: enforcement and considerations reach the answer |
| Axioms and Fundamental Laws | Principle exists only as a named field on paradigms and styleguides; the value and axiom split is "missing from every Charter record" [S] | Notes only (#721, #762) |
| Values | A `value-scoping` use of facets; tension relations; no value in 729 Open Packs artifacts [S] | Notes and two rulings awaiting an ADR (#721, #727) |
| Creeds | In notes only [S] | Invariants proposed (CR-1 to CR-8) |
| Effects | Absent [S] | No |

[I] The window built the element the model draws as an external driver,
Context, and made Behaviours answer to it. That is the right order for a
deterministic service: it supplies what an actor needs to judge, and does
not judge. Values, Creeds and Axioms stayed in design notes, which agrees
with the roadmap leaving "creeds and values as data" out, and with the model
page: a concept does not require a record type. Effects have no counterpart
anywhere, and the model gives Charter no reason to hold one.

[I] One caution for the domain model. Considerations are served
uninterpreted and attribution is by pack. If creeds and value preferences
later need a carrier, the E4 experiment found pack-level attribution too
coarse. That is a design question for the refinement, not a defect of the
window.

### Prerequisites and improvements

The steer relayed with this commission asks that integration prerequisites
be kept apart from improvements worth doing for their own sake. It gave an
example from the undertaking of the Architect's delegate, recorded here as experiential
evidence [T]: the bounded completion criteria for rc9 were read as barring
ordinary contributions from integrating, and that reading was corrected.
Mandatory release work defines when the release is complete. Qualified
discretionary contributions may still integrate. Being eligible to integrate
does not make a contribution a release prerequisite. Qualification attaches
to the selected baseline. The steer's summary is "freeze obligations, not
opportunities". These are candidate lessons, not rules.

[I] Applied here: an integration increment is complete when its obligations
hold at a named baseline of both sides. Open issues, design questions and
better models may land before, during or after without becoming conditions.

| Item | Class | Reasoning |
|---|---|---|
| Core #7908: `charter context` truncates the policy summary after 8 bullets [T]; the slice is at `src/charter/activation/context_renderers/bootstrap_text.py:194` [O] | Improvement to Core now; a guarantee to preserve later | A defect in the mechanism integration replaces. Fix it for today's users on its merits. For integration it becomes an acceptance check: the consumer does not silently drop guidance. |
| Charter #452: the project pack Core synthesises cannot register [T] | Prerequisite for one later increment only | A read-only first increment does not need it. Moving project-specific governance does, and it first needs an ownership decision. |
| Charter #127: per-worktree start, fingerprint and loopback guard still need breaking changes after #746 [T] | Obligation to settle before the compatibility commitment | Breaking changes are cheap while unwired (ADR-0022 note). They need to land before the baseline is selected, not before design or experiment. |
| Contract rc.4: 61 changes pending, 26 breaking [T] | Not a prerequisite; the baseline is | The count is the direction working. What integration needs is one qualified candidate to attach to. Later changes are versioned opportunities. |
| Retired plan in the Charter tracker; no integration epic [T] | Housekeeping, with one real prerequisite inside | Stale milestones invite work against a retired architecture. The missing epic and owner are the only thing here that blocks commissioning. |
| Values, creeds and axioms as data | Improvement | Off the roadmap by decision. The invariants can be accepted without a representation. |
| Core's remaining rc9 and 4.0.0 work | Independent | Neither side waits on the other. |

## Inputs for a roadmap update

All [R]. The order is evolutionary; a later step builds on an earlier one
and does not wait for a sign-off.

1. **Name the baseline and the undertaking.** One Charter candidate (rc.4 or
   a later qualified one), one Core revision, one integration epic with an
   owner. Mark the "4.x cutover" material in both repositories as historical
   in the same step. This is days of work and removes the main obstacle.
2. **Land Charter's known breaking changes before selecting the baseline.**
   The start interface (M1), the token rename and the items of Charter #127.
   Then make the compatibility commitment ADR-0022 defers.
3. **First increment: offering reads.** Core's `charter.offering.api` is
   read-only, isolated and already described in Core as the seam. Replace
   its backing with the generated client for one journey, with the service
   authoritative and no shadow. Measure by modules and import lines retired,
   not by pull requests.
4. **Second increment: consultation.** `charter context` served from the
   service's effective reads, with enforcement and considerations. The check
   from Core #7908 applies.
5. **Third increment: activation authority.** The activation ledger moves to
   the service (ADR-0084). This is where Charter #452 and the asset tier
   order need their owners decided.
6. **Throughout: remove what each increment makes redundant in the same
   change**, as #8086 already requires, and report responsibilities
   transferred and liabilities retired per increment.
7. **Alongside, not before: the domain model refinement.** Accept the creed
   and value-assessment invariants; defer carriers until a consumer needs
   one.

The roadmap's manual composition experiment is not displaced by this. Open
Book C (#764) and the book-project demonstration (#749) are evidence
towards it from the Charter side.

## Decisions for the Architect

1. **Ratify, amend or reject Core's re-scoped release gate** (#8039), which
   Core records as pending.
2. **Which consumer and which increment come first** (D-14). This page
   recommends Core's offering reads; the direction says assess, not assume.
3. **Which Charter candidate is the integration baseline, and when the
   compatibility commitment is made.**
4. **Who owns the integration undertaking**, and whether it is commissioned
   now or after rc.4.
5. **Ownership of two things on the line:** the project pack Core
   synthesises, and the asset tier order. Related: whether workflow kinds
   stay in Charter's vocabulary (D-M).
6. **Whether the creed and value invariants are accepted now with
   representation deferred**, as Charter's Open Book D package recommends.

## Limits

- **The GitHub API was not available for Core and Charter in this session.**
  The commission asked for counts from the API. They come instead from git:
  each first-parent commit on `main` in the window was matched to a pull
  request head ref by author date and subject. All 346 Core and 146 Charter
  commits matched. Five Core commits matched two pull requests, where a
  maintainer's landing pull request carried a contributor's commits (#8227
  with #7975, #8148 with #8015, #8147 with #7998, #8146 with #7987); they
  are counted under the landing pull request. Charter's #747 is counted
  inside #741, and #732 and #743 share six commits. Merge times, labels,
  reviews and issue states were not read.
- **The executive-debrief styleguide was not read.** Syncing Core's packs
  was not permitted in this session. The layout follows the earlier
  debriefs in this section.
- **Two sub-readers did most of the source reading**, briefed from this
  session and not independent of it. Items marked ✔ were re-read here.
- **Nothing was built or run.** No claim here is about behaviour.
- **Line counts include generated files** and count moves as add and remove.
- **The triage inputs and the release example are relayed.**
- **Clustering is this page's.** A pull request sits in one cluster though
  several touch two.

**Checked at landing** (14 December 2026). Both cited commits exist with
the stated prefixes. A GitHub search for pull requests merged in the
window returns 126 for Core and 46 for Charter, against 125 and 47 here;
the difference is consistent with the counting rules above (stacked pull
requests counted under the one that landed them) and changes no
conclusion.
