---
title: "Operation Parallax A: is the ecosystem converging on the intended architecture"
description: "Evidence report of 14 December 2026 on Core, Charter, Open-Packs and Events at pinned revisions, read against the direction of that day. Evidence and referrals only."
doc_status: draft
updated: 2026-12-14T00:00:00Z
type: Context
kind: Reference
tags: [research, core, charter, open-packs, events, integration, direction, historical-record]
audience:
  - profile: architect
    guidance_text: Read the summary, the table of findings and the last two sections. Nothing here is decided.
  - profile: kitty-maintainer
    guidance_text: Sections 2 to 5 say what was observed in your repository and what it means for the integration, with paths.
related:
  - research
  - research/direction-check-2026-12-14
  - plans/roadmap
  - context/architect-rulings-2026-12-14-roadmap-and-integration
  - context/sense-making-meta-model
---

# Operation Parallax A: is the ecosystem converging on the intended architecture

This page reports one of three commissions of Operation Parallax, given
on 14 December 2026 by the dispatching session for the Architect and the
Architect's delegate. Commission A asks whether recent work in Core,
Charter and Open-Packs converges on the intended architecture, shows
useful emergent capability, or creates liabilities and misplaced
responsibilities, with Events and Wayfinder considered where their
collaboration semantics matter. It is not a release qualification and it
commissions nothing. It is evidence and advice: nothing in it is an
architectural decision, and nothing in it is approved.

**Labels.** **[O]** read at source by the reporting session at the
pinned revision. **[S]** read by a sub-reader this session briefed;
**[S✔]** where the reporting session re-read the cited lines. **[P]**
a probe a sub-reader ran, with its result. **[T]** relayed by the
dispatching session, not verified. **[M]** from memory of an external
work, not from a repository. **[I]** interpretation. **[R]**
recommendation.

## Summary

**The direction is sound and the repositories are not moving against
it.** Charter represents and retrieves; it executes nothing, holds no
operational events and runs no approval flow. Open-Packs content moved
towards judgement alongside prescription in the last three days. Events
keeps recording apart from authorisation, because it has no
authorisation. Core spent the hours since the direction check on Legacy
repairs and removals, and put no new weight on the machinery Charter is
to replace beyond one user-facing fix.

**One finding changes how the first integration increment should be
described.** The roadmap and the direction check name Core's
`charter.offering.api` as the seam behind which offering reads move to
the service. At Core's head that module has no consumer in the command
line, and its own text forbids one. What Core consumes is about 160
names of live Python objects re-exported by facade modules, and 349
import lines into the activation package. "Replace the backing of one
module" does not describe the work of the first increment.

**Three semantic matters are built one way and directed another**, and
each belongs to the domain discussion, not to the first increment: a
relationship in pack data that is defined as carrying adoption
(`requires`); two selections that Charter computes by score or filter;
and applicability marks that any reader can produce for a facet nobody
established.

**Nothing found asks for new work before the first increment except a
correct statement of its scope.** Several things can be left alone
(section 8).

| # | Finding | Kind | Consequence | When it matters |
|---|---|---|---|---|
| A-1 | The named offering seam is not the consumed surface | Disagreement with the direction check and roadmap | The first increment's scope and completion conditions | Before the first increment is scoped |
| A-2 | No Charter revision a consumer can pin matches `main`; the Python client could not read a body until today | Confirms R-4; adds detail | Baseline selection | Already in hand under R-4 |
| A-3 | Charter owns no execution, events, approval or enforcement | Direction holds | None | — |
| A-4 | Charter computes two selections: agent profile and model recommendation | Unresolved semantic allocation | A ruling on whether retrieval includes deterministic selection | Domain discussion; before consultation is integrated |
| A-5 | A reader's own stated fact can mark a required directive inapplicable where the composer pinned nothing | Direction holds at Charter; a consumer obligation follows | A guarantee the consultation increment must state | The consultation increment |
| A-6 | `requires` in Open-Packs is defined as "activating the source pulls the target in" | Conflict with the direction on intellectual relationships | Relationship semantics | Domain discussion; before establishment is integrated |
| A-7 | Open-Packs content now supports judgement as well as prescription | Direction holds; healthy | None | — |
| A-8 | Events' decision-point "authority policy" checks fields the producer wrote | Recording that reads like authorisation | Wording in the reference; no code consequence now | When decision moments are described |
| A-9 | Lane legality is held in three hand-kept copies; Core's is the working authority | Known open question, with evidence | None now; Events integration is deferred | Events integration |
| A-10 | Part of what stays with the consumer lives inside Core's outgoing charter package | Placement | What "retire superseded mechanisms" can mean per increment | Consultation and establishment increments |

## 1. Sources, revisions and limits

### Revisions

| Repository | Revision | Committed | Against |
|---|---|---|---|
| [spec-kitty/spec-kitty](https://github.com/spec-kitty/spec-kitty/tree/55a30704515e71ce613df58826d13754aef7ccee) (Core) | `55a30704515e` | 14 Dec 2026, 11:57 UTC | The direction check's `4b9b2852379b`: 58 commits, 188 files, +3,332 / −2,966 [O] |
| [spec-kitty/spec-kitty-charter](https://github.com/spec-kitty/spec-kitty-charter/tree/0d08a187a71093e9760aeee81e12eaf6552f7d51) (Charter) | `0d08a187a710` | 14 Dec 2026, 11:56 UTC | The direction check's `b03865580a35`: 2 pull requests (#770, #771), 49 files [O] |
| [spec-kitty/spec-kitty-open-packs](https://github.com/spec-kitty/spec-kitty-open-packs/tree/fbc03a45e9cbad0a26779f30c42131fe9e9ef5ee) | `fbc03a45e9cb` | 13 Dec 2026, 22:11 UTC | Not in the direction check; read whole, with pull requests #383 to #402 |
| [spec-kitty/spec-kitty-events](https://github.com/spec-kitty/spec-kitty-events/tree/86df42496c945afbc9cf9c55063edcb431db72ed) | `86df42496c94` | 10 Dec 2026 | Not in the direction check; decision-point and admissibility semantics only |
| spec-kitty/wayfinder | `c390458e21f4` | 14 Dec 2026, 12:03 UTC | — |

**Landing status checked** [O]. Wayfinder pull request 49 (the
[direction check](../direction-check-2026-12-14.md)) merged at 07:59 UTC
as `0f5bf19c`; pull request 50 (the [roadmap](../../plans/roadmap.md))
merged at 12:03 UTC as `c390458e`. The
[rulings R-1 to R-6](../../context/architect-rulings-2026-12-14-roadmap-and-integration.md)
are on `main`.

**The conceptual direction of 14 December** was read from the commission
and from the brief and two supplementary steers of Operation
Cartographer's Compass, as recorded verbatim by the dispatching session
at Wayfinder commit `b3f7b159`, file
`dispatch/2026-12-14-operation-cartographers-compass.md`, on a branch
that is not `main` [O]. That operation had pushed no page when this was
written. Its direction is therefore read here as the Architect's
conceptual direction relayed in a commission, **not yet reconciled into
Wayfinder's canonical pages**; where this page says "the direction", it
means that text and the rulings, and says which.

### How the reading was done

Four sub-readers, one per repository, briefed from this session with
the same yardstick. They are not independent of it or of each other.
The reporting session then re-read the lines behind each finding in the
table above; those are marked [S✔] or [O]. Other sub-reader statements
are [S].

### What was run

- **Core** [P]: `uv sync --frozen`, then the charter boundary, layering,
  facade, kind-vocabulary and egress gates and the #7908 test: 345
  passed, 2 declared strict expected failures. Then layer rules,
  mission-type parity, status import and lane derivation: 159 passed.
  The full suite and the whole `tests/architectural` directory were not
  run.
- **Charter** [P]: `ResolverDeterminismTest`, `LayerMergeTest`,
  `PrecedenceTest`, `InForceResolutionPropertyTest`: 59 tests, none
  failing. `:deployable:bootJar` built.
  `scripts/usability/quickstart.sh --path both` passed (first effective
  read in 6.0 s and 6.8 s). `scripts/usability/book-project-demo.sh`
  passed 15 of 15 checks.
- **Open-Packs, Events:** nothing run.

### Limits

- **Charter's tracker was not readable.** `gh api` answered 403 for
  spec-kitty/spec-kitty-charter. Epic 768 is known here only as the
  dispatching session relayed it after these findings were formed,
  "near verbatim", fetched by it at 12:15 UTC on 14 December [T]: open,
  with sub-issues 13, 73, 76, 127, 128, 130, 133, 452 and 724. The
  state of Charter issues 127 and 452 is otherwise as Charter's
  documents describe it.
- **Core's pull request metadata was not readable** by its sub-reader.
  Pull request numbers come from commit messages; #8190 and #8213 are
  matched by content.
- **Not run:** Charter's generated-client check (needs CPython 3.12;
  the machine had 3.13), the Open Book C scenarios on real Open-Packs
  content, and four of Charter's determinism and property test classes.
  Statements about those are from source.
- **Fidelity to external sources is from memory** wherever a work is
  not in a repository, and is marked [M].
- **The laboratory findings of the Architect's delegate were not consulted.** They were
  requested from the dispatching session after these findings were
  formed and had not arrived when this page was committed. The
  comparison is left to the synthesis.
- **No effort was measured.** The cost of migrating callers is not
  estimated anywhere on this page.
- A sub-reader's probe left an ignored `.venv` in a scratch clone. No
  repository was changed.

## 2. Core as the first consumer

### What landed since the direction check

[S] Of 58 commits, none is successor or integration architecture.
Nothing changed under `src/specify_cli/services`, `pins/` or
`src/charter/offering/api.py`.

| Class | What | Evidence |
|---|---|---|
| Legacy repair | Unreadable project metadata (#8152), seed commit placement (#8176), review feedback path (#7907), upgrade previews and dry run (#7993, #8191), seed rows identical across clones | [S] |
| Removal | The inert SaaS propagator, its client seam and policy table (`139adf561`, −1,952 lines), recorded as superseding an earlier decision to keep the seam dormant. The `merge` command names, with no alias (`6073c5b3f`). Gate-local counts in architectural tests | [S] |
| Outgoing machinery | The Policy Summary fix (#7908), about 157 net lines, all in `src/charter/activation` | [S✔] |

[I] This is the Legacy line being repaired, as R-1 allows, and it is
consistent with Core's rule against new shims. The propagator removal
is a precedent worth noting: a dormant integration seam kept "for
later" was judged not worth keeping.

**The #7908 guarantee is stated where an integration can use it.** [O]
[`tests/charter/test_context_policy_summary_complete.py`](https://github.com/spec-kitty/spec-kitty/blob/55a30704515e71ce613df58826d13754aef7ccee/tests/charter/test_context_policy_summary_complete.py)
opens: "The guarantee, stated at the public command surface so it
survives a reimplementation of the rendering: the governance context an
agent receives is complete, or it is visibly marked incomplete, naming
what was left out and where to read it." [S] It is "whole or visibly
marked", not "whole": list items under an authored Policy Summary
heading are delivered; prose, tables and code under it are counted on
an `INCOMPLETE` line; with no heading, eight bullets are shown and
always marked incomplete (`_FALLBACK_BULLET_LIMIT = 8` [O]). [I] The
roadmap's sections 2 and 4 still list this defect as open; it landed at
10:43 UTC, before the roadmap merged. The roadmap's candidate guarantee
in section 3 now has a test that states it independently of the
implementation.

### A-1. The named seam is not the consumed surface

The direction check called `charter.offering.api` "the cleanest place
to cut": "Core's `charter.offering.api` is read-only, isolated and
already described in Core as the seam." The roadmap repeats it (section
2, "The cleanest seam"; step 3, "through `charter.offering.api` and the
generated client").

At `55a30704`:

- [O] The module's own text,
  [`src/charter/offering/api.py`](https://github.com/spec-kitty/spec-kitty/blob/55a30704515e71ce613df58826d13754aef7ccee/src/charter/offering/api.py):
  "`charter/offering/api.py` exists **for the charter facades**, not as
  a runtime door … Runtime code under `src/specify_cli/` must NOT
  `from charter.offering.api import …` directly; the charter facades
  (WP03) re-export these symbols *by object identity* and are the only
  sanctioned importers".
- [O] Its importers are five modules inside `src/charter`. There is
  none in `src/specify_cli`.
- [S] It exports 12 names. The facades take those 12 through it and
  149 more directly from offering internals.
- [O] `src/specify_cli` has 574 import lines from `charter*`, 349 of
  them from `charter.activation.*`. [S] None goes through
  `offering.api`; 22 reach offering internals; 203 go to the top-level
  facades, led by `charter.drg` (76), `charter.bundle` (25) and
  `charter.packs` (21). Of the activation imports, 58 use
  `charter.activation.api` and 291 reach its internals, held as a
  frozen baseline of 227 pairs.
- [O] The same docstring says the module is "an in-process Python
  contract today" whose types are "**transitional**: the seam's return
  types become DTOs generated from the spec-kitty-charter OpenAPI
  contract".

**Supporting the direction check's reading.** [P] The boundary gates
are real: the offering internals are sealed from consumers, and
`src/charter` imports nothing above it (both gates ran and passed, with
planted-violation controls). The intent to replace hand-written types
with generated ones is recorded symbol by symbol. The package is in
good shape for a cut.

**Against it.** [I] The cut is not behind one module. The surface Core
consumes for offering reads is the facade layer: roughly 160 names that
are Python classes and functions guaranteed identical to the internal
objects. That is an in-process contract. A consumer holding a class by
identity cannot have its backing replaced by an HTTP client without the
callers changing. And the heaviest consumption is not the offering at
all but activation, which the roadmap places in later increments and
Core's own roadmap places "post-GA" [O].

**Consequence, for the current integration.** [I] R-3 asks to "transfer
the responsibility and its callers". For offering reads the callers are
the facade consumers, and what must be decided first is which reads
make one "coherent authoritative offering-read capability". That is a
scoping statement for the undertaking under Charter epic 768, not a new
prerequisite and not new work: it replaces an inaccurate description
with an accurate one before completion conditions are written against
it. The direction check's measure, "modules and import lines retired",
still serves.

**The epic, as relayed, is closer to the code than the roadmap is.**
[T] Epic 768 names its first increment without the module: Charter
issue 13, "Core vendors the released contract, generates its client,
and answers CLI offering reads from the service", and issue 76, "remove
the Python charter read paths from core". [I] That wording fits A-1.
What A-1 adds is the size and shape of "the Python charter read paths":
the facade surface, held by object identity, not twelve names.

### Where governance is applied, and what sits in the wrong package

[S] The line between retrieval and application is clean for review
gates: models come from the offering, binding resolution is in
`specify_cli/review/gate_bindings.py`, enforcement in
`specify_cli/review/pre_review_gate.py`. It is not clean at the package
boundary.

**A-10.** [S] `src/charter/activation` (45,580 Python lines) holds
together things the direction allocates differently:

| In Core's `charter.activation` | The direction places it with |
|---|---|
| Resolution of what is in force | Charter |
| The interview, compiler and synthesiser (9,072 lines) that write a project pack to `.kittify/charter-packs/` | Establishment: Charter's, with provisioning open under R-5 |
| Agent-facing rendering, the token budget, first-load state written to `.kittify/charter/context-state.json` | The consumer |

[I] When consultation moves to the service, the rendering, budget and
local state do not move with it; they are Core's own application of
governance and need a home in Core that is not the package being
retired. This is a consequence for the consultation increment, and an
instance of the commission's distinction between legacy obligation and
opportunity: the #7908 guarantee is Core's to keep, wherever the
governance comes from.

**Two placements that bear on R-5.**

- [S] The asset tier order (`charter/offering/resolver.py`, consumed by
  `specify_cli/runtime/resolver.py`) walks the consumer's own
  filesystem: project overrides, organisation roots, the user's home.
  [I] That is evidence for the dispatch's reading that it is "not
  inherently Charter's alone": it is consumer selection over local
  paths, housed in the outgoing package.
- [S] The Mission type key is read in two places held equal by a parity
  test, because importing the status package loaded 170 charter modules
  and opened 51 pack files. [I] A fact Core must read without
  governance loaded reads as Mission identity, not governance. The
  duplicate is a symptom of the key living in the charter package.

### Evidence that challenges the direction

- [S] Core's service scaffolding is per worktree and launches a local
  process that needs a Java runtime. `CHARTER_SERVICE` is recorded with
  `launchable=False`, "Recorded for shape only" [O].
- [S] Offering and governance reads in Core run over consumer-local
  state.
- [O] Core's convergence with Events happened by importing a library,
  including the fold itself (`status/reducer.py` imports
  `spec_kitty_events.diary.reduce_parsed`), in 27 files. The direction
  check described this as six value types.
- [I] None of this argues against Charter as the authority. It does say
  that "unavailability and failure are communicated intelligibly", the
  roadmap's fifth completion condition, has no described arrangement to
  be tested against: nothing in Core says how the command line reaches
  a Charter service, when it is absent, or what a prompt build costs.
  Charter's ADR-0086 leaves the arrangement to the deployer; the first
  increment will need one arrangement chosen for its own use. [T] The
  epic already holds this: issue 73, "stale, slow and unavailable
  service: the seam fails closed, and freshness is fingerprinted", and
  issue 127's move from worktree identity to instance identity. So the
  choice is the undertaking's and is in its plan; the evidence here
  says only that nothing in Core's code anticipates it yet.

## 3. Charter

### A-3. The boundary holds where the direction is firmest

[S] At `0d08a187`:

- No pack content is executed. `ProcessBuilder` appears only for git
  fetch.
- No dependency on Events. ADR-0051: "The charter service sends no
  events". No Mission run state, no approval schema, no event schema in
  the contract.
- `enforcement` is authored directive data, served as it is. [O] The
  contract: "Charter emits no permission"
  ([`EffectiveApplicability.yaml`](https://github.com/spec-kitty/spec-kitty-charter/blob/0d08a187a71093e9760aeee81e12eaf6552f7d51/contracts/charter/schemas/EffectiveApplicability.yaml)).
- Tokens are digests the deployer configures. Scopes name operations,
  not organisational roles. There is no issuer.
- [P] Resolution is deterministic under shuffled inputs and generated
  closures; the tests ran and passed.

[I] On the eight things the supplementary steer says Charter does not
own, six have no trace in contract or code: accountability assignment,
delegation, trust or competence assessment, execution, adherence
verification and the record of occurrences. The remaining two, decision
routing and Mission progression, are touched by A-4 and by the
lifecycle schema below.

**The access and establishment guarantees are Charter's own.** [S] The
guarantee that modify authority cannot undo established choices (#758)
is judged by effect, the writer lock protects integrity, and scopes are
per operation. [I] These are the "access, integrity, revision and
establishment guarantees" the direction keeps with Charter. One thing
to watch, not to act on: the refusal that tells a caller to "ask a
holder of compose" is two tiers of access. It is not an approval
workflow, and should not grow into one.

### A-4. Two selections

[S✔] Charter computes:

- **A model recommendation**: "balanced and cost_first rank by score,
  the weighted sum of the fit, cost, risk and latency desirabilities"
  (`paths/activations_activationId_taskTypes_taskType_model-recommendation.yaml`).
  Advisory; the client chooses.
- **An agent profile selection**, by role and by Mission step
  (`selectAgentProfile`, `selectAgentProfileForStep`), which filters on
  reserved roles, pins, whether the performer is a human or an agent,
  fit and applicability, then orders by tier, depth and priority.

**For.** Both are pure functions of authored content. Neither learns,
and neither is the "intelligent central governance engine" the
direction excludes. [S] The rule that a role reserved for a human stays
with a human is arguably safer computed once than re-derived by each
consumer.

**Against.** [I] Both answer "which one", not "what applies". The
direction says "no automatic scoring"; a weighted sum is a score. "Who
performs this step" sits next to what the steer calls operational
decision routing. And [S] Charter's accepted ADR-0014 rules that "the
creed feeds arithmetic" and ranking, unbuilt, which pulls against the
direction that value assessments "may inform situated decision-making"
and "do not replace it".

**Classification**, in the steer's terms: unresolved semantic
allocation, not leakage. **Consequence:** future design. It needs a
ruling on whether deterministic retrieval includes deterministic
selection, before the consultation increment consumes profile
selection. It does not touch offering reads.

### A-5. Applicability: three facts, and one gap the direction does not cover

[O] Charter's contract separates adoption, force and applicability as
"three facts" (scenario at
[`applicable-environments.feature:165`](https://github.com/spec-kitty/spec-kitty-charter/blob/0d08a187a71093e9760aeee81e12eaf6552f7d51/contracts/charter/scenarios/applicable-environments.feature#L165)):
a required directive reads `state: active`, `enforcement: required`,
`applicability: inapplicable`. "Inapplicability changes neither the
adoption nor the force, and is no exemption." [S] Facts the composer
established cannot be contradicted into inapplicability by a reader: a
contradiction yields `undetermined`.

[I] This is the direction's own distinction, built and tested, and it
is the clearest case in this investigation of an implementation
improving on the reference. Wayfinder's pages can take the vocabulary
from it.

**The gap.** [O] In that same scenario the activation establishes no
facts, and a reader's `?env=activity:analysis` is what marks the
required directive inapplicable. [S] The answer attributes the fact
(`origin: request`). [I] So "declared environment is not self-granted
authority" holds at Charter only in the sense that Charter grants
nothing. Whether a self-declared mark releases an actor from fulfilling
a required directive is decided entirely by the consumer. The direction
says an actor's declaration "must not grant it additional authority";
it does not say what a consumer does with a request-origin
inapplicable mark on a facet nobody pinned.

**Consequence:** a guarantee for the consultation increment to state
(the consumer does not treat a request-origin mark as an exemption, or
says who may). Not a Charter defect, and not a condition of the first
increment.

### Lifecycle and guard definitions

[S] Charter's pack contract defines the `lifecycle` kind (the lane
machine a work package moves through) and the `guard` kind with its
runtime interface. The code is explicit that it represents and does not
run: "The charter declares the machine and checks it is well formed;
the client runs and enforces it" (`Lifecycle.java`). Emits and an event
registry are not built.

[I] In the steer's terms this is legitimate representation with an
unresolved allocation behind it: the schema of Mission progression is
defined in Charter's contract, the working legality is in Core, and a
third statement is in Events (A-9). The roadmap already holds this as
"who owns workflow artefacts (D-M)" and "who holds the legality of a
change of standing". This page adds evidence, not a new question.

### A-2. What a first consumer can attach to

- [O] The latest tags are `contract-charter-v0.2.0-rc.3` and
  `service-v0.1.0-rc.3`. [S] `main` is 365 commits past the contract
  tag. 60 change fragments are pending, 25 of them breaking. rc.3
  predates scoped tokens, applicable environments and body reads.
- [S] No Python client is published; a consumer generates its own. A
  check of the generated client against the built service exists since
  12 December.
- [S] Until #770 landed on 14 December at 11:00 UTC, "Every operation
  that answers an Artifact … raised a pydantic ValidationError". A
  Python consumer could list and compose and could not read the text of
  any directive or tactic through the typed client. The Java client's
  body decoding is asserted by no test.
- [S] ADR-0085 records of its own design: "today a cited fingerprint
  cannot be resolved back to the guidance it named", and version pins
  are not honoured. The revision guarantee is change detection.

[I] This confirms R-4 and adds two details for baseline selection: the
client's body reads are hours old and exercised only on Charter's own
example packs; and "reproducible baseline" cannot yet lean on Charter
to reproduce past governance from a recorded fingerprint. The second is
a future-design matter. It will matter when operational evidence is
expected to cite the governance that applied.

### Independent utility

[P] Real, and exercised here: a built jar served an effective read in
about six seconds from a cold start by two routes, and the book-project
demonstration held 15 of 15 checks, among them the required directive
that is inapplicable while drafting and stays in force. [S] Packaging
is thin: release candidates only, no container image, no published
client. [I] The capability exists and is practically usable by someone
willing to build it; it is not yet something one installs.

## 4. Open-Packs

[S] 19 packs: 267 anti-patterns, 148 tactics, 89 procedures, 63
directives, 41 styleguides, 33 agent profiles, 28 toolguides, 12
paradigms.

### A-7. The content moved towards judgement

| Example | What the content does at `fbc03a45` | Reading |
|---|---|---|
| TDD in writing against code (#400) | [O] The tactic is conditioned on `medium: source-code`. [O] Changelog: "An inapplicable directive is not exempt, and adoption is unchanged." [S] In a writing project it is represented as not pertaining; it is neither forced nor re-cast as an analogue | Matches the direction's "do not confuse genuinely inapplicable guidance with guidance … judged unsuitable" |
| Mandatory application security | [S] DIRECTIVE_050 and 051 carry no conditions. No stated environment makes them inapplicable; only deactivation by the adopter does | Prescription where prescription is right. A counterexample to any reading that everything should become discretionary |
| Proportionate review (#396, #401) | [S] Role separation is "one means of assurance among several, chosen in proportion". No residual mandate for a different session or agent was found. "Proportion" has no stated criteria | Matches the Architect's definition of 13 December; criteria are left to judgement |
| Flexibility against a tactical fix | [S] Six `tension` and six `reconciles_tension` edges, an arbiter directive, and DIRECTIVE_052's split of depth from size. Reconciliation is by fixed precedence, not weighing | The best-modelled area, and close to the Compass worked scenario. Two tensions named in prose have no edge |
| Recovered source guidance (#399) | [S] Considerations were added to three artefacts with no enforcement, rule, condition or edge changed | Shows judgement content can be added without touching force |

[I] No action is indicated. The approach of these pull requests is the
direction, practised.

### A-6. A relationship that carries adoption

[O] The Open-Packs glossary defines `requires`
([`spec-kitty-core.glossary.yaml:859`](https://github.com/spec-kitty/spec-kitty-open-packs/blob/fbc03a45e9cbad0a26779f30c42131fe9e9ef5ee/packs/foundation/glossaries/spec-kitty-core.glossary.yaml#L859)):
"A directional DRG relation marking a mandatory prerequisite … Charter
context resolution for an action follows `requires` edges transitively,
with no hop limit, and activating the source pulls the target in. The
most heavily used relation in the built-in graph." [O] Edges from the
domain-driven design paradigm repeat it in their reasons: "Activating
DDD pulls it in."

The direction: "An intellectual relationship does not inherently
establish normative force", and such statements "must not collapse into
one graph-edge semantic".

**For the present design.** [S] Closure protects coherence: a paradigm
adopted without the directives that realise it may be incoherent. And
`rejects` and `tension` are explicitly non-adopting, so the data
already distinguishes some relations.

**Against.** [I] One edge states three things: that the source cannot
be understood without the target, that context retrieval follows it,
and that adopting the source adopts the target. The first two are
intellectual and retrieval semantics. The third is adoption.

**Not established.** Whether the Charter service treats a `requires`
edge as adoption was not determined. [O] In Charter's contract the
visible uses are the context walk and "what a pack requires or locks",
which is a preset matter. The direction check relays that an absent
kind means "none" in Charter and "all" in Core. The glossary may
describe Core's behaviour and not the service's; if so, the two
consumers disagree on what the edge means.

**Related.** [S✔] Open-Packs' own ADR of 18 November already rules that
"how strictly a directive binds is a property of the adopting project's
charter, not of the directive", and keeps `enforcement` as a
pack-supplied default: 50 directives are `required` [O]. [O] The
built-in `default` preset reads "Every built-in artifact is effective".
[I] Whether an adopter who decides nothing is thereby bound to 50
required directives depends on how Charter applies that preset, and was
not verified.

**Consequence:** future design, in the relationship-semantics
discussion R-6 leaves open. It needs deciding before establishment is
integrated, because that is when "what did this adopter adopt" becomes
Charter's authoritative answer. It needs no change to pack data now.

### Principle, Creed and Axiom in the data

- [S] No `principle`, `axiom`, `value` or `creed` kind exists.
  "Principles" are 393 embedded `{name, description}` items across 52
  artefacts, without identity. [S] Charter's contract has the same
  embedded shape and no occurrence of `axiom` or `creed`.
- [I] **Dropping Axiom as a Charter concept costs nothing in either
  repository.** It exists only in draft notes.
- [S] Evidence for a first-class Principle: "Small changes" and "One
  concept, one place" each recur in three to five artefacts with no
  shared identity. Evidence for its limits: principles on paradigms
  (about 60) read as adoptable propositions; those on styleguides are
  often rules ("f-strings only"). DIRECTIVE_056, the most
  principle-like item, is typed as a required directive.
- [I] This supports the direction as worded: Principle as a first-class
  concept, local expression still legitimate, no compulsory extraction.
  It also says a bulk conversion of the 393 would mis-type most of
  them. [S] A first-class Principle is a breaking change to both
  contracts, which is a reason to settle the semantics before any
  representation, as the direction already says.

### Provenance, fidelity and cost

- [S] No kind has a structured provenance field. The import chain is
  recorded carefully; primary sources are thinner. Candidates for
  missing attribution, all [M]: deep modules (Ousterhout), the Boy
  Scout rule and tidy-first (Martin, Beck), F.I.R.S.T., several
  refactorings from Fowler's catalogue.
- [O] One fidelity error:
  [`secure-design-checklist.tactic.yaml:5`](https://github.com/spec-kitty/spec-kitty-open-packs/blob/fbc03a45e9cbad0a26779f30c42131fe9e9ef5ee/packs/foundation/tactics/secure-design-checklist.tactic.yaml#L5)
  attributes "nine foundational secure design principles" including
  Defense in Depth to Saltzer and Schroeder. [M] Their paper gives
  eight, and Defense in Depth is not one of them.
- [S] Maintenance: one terminology correction (#402) hand-edited about
  18 files; lockstep versions bump several packs for one tactic edit; a
  550-line test pins prompt wording. [I] The integrity machinery is at
  release grade while the semantics it protects are still moving. That
  is a cost to keep in view, not a call for work.

## 5. Events, where its semantics matter

Narrow by commission. Events integration stays deferred and nothing
here proposes otherwise.

**Recording and admissibility are separated on purpose.** [S] The folds
do not refuse; they record anomalies ("Anomalies, not exceptions").
Refusal happens before append, in the Java write service, on shape, log
state and authored Mission facts. **Authorisation is separate because
it is absent**: actors are labels the producer asserts, there is no
check of who may emit what, and `force` with any non-blank actor and
reason bypasses the lane check and guards.

**A-8.** [O] The decision-point reducer has an "authority policy"
([`decisionpoint.py:639`](https://github.com/spec-kitty/spec-kitty-events/blob/86df42496c945afbc9cf9c55063edcb431db72ed/src/spec_kitty_events/decisionpoint.py#L639)):
a resolved or overridden decision "requires actor_type='human',
authority_role='mission_owner', and mission_owner_authority_flag=True".
Every one of those is a field of the event being checked. [I] The
policy verifies that a producer asserted authority, and an event
lacking the assertion is dropped as an anomaly. That is a shape rule on
a record. Its name and effect read like authorisation. [S] Core does
not produce this variant; its decisions use an interview variant with
`actor_type="human"` hard-coded.

[I] The direction says "recording a decision is not granting
authority". The implementation agrees in substance and disagrees in
vocabulary: "authority" in Events means source of truth in some places
and organisational standing in others. **Consequence:** when the
reference describes decision moments, it should not present the
existing decision point as checking authority. No code consequence
while integration is deferred.

**A-9.** [S✔] Lane legality exists in three hand-kept copies. Core's
`wp_state.py` declares itself "the SOLE authority for the transition
edge graph" [O]. Events' Python table calls itself "a read-side mirror"
of Core at an older pin [O]. The Java `LaneMachine` is a port. [P] Core
has 29 edges and the package 30; the difference is one initial edge.
[S] Events' ADR-0002 assigns ownership of the write core to Events.
[I] So the intended owner and the working definition differ today, and
with Charter's `lifecycle` schema (section 3) there is a fourth
statement of the same machine. The roadmap holds this as open and "none
here". This page agrees: it is evidence for that question and asks
nothing of the current integration.

**A point for the direction itself.** [I] The supplementary steer asks
to "distinguish event admissibility, domain legality, actor
authorisation and historical evidence". The evidence says the first
two are partly inherent in recording: a fold has to arbitrate to mean
anything, and a write gate has to refuse what it cannot read back.
Authorisation is the concern that separates cleanly. A reference that
drew four equal boxes would overstate the separation the design can
bear.

## 6. Across the domains

| Relationship | Converging | Contrary or unresolved |
|---|---|---|
| Core and Charter | Core's charter package is layered and sealed; both sides intend generated types; no shadow or shim is being built | No call exists; the named seam is not the consumed surface (A-1); no arrangement for reaching the service (section 2) |
| Charter and Open-Packs | Applicable environments landed on real artefacts within a day of the contract; packs are fetched by pin and digest, not copied | The meaning of `requires` and of the default preset is stated in pack data and realised in the consumer (A-6) |
| Core and Events | Reducer and value types are imported, not copied | Lane legality in three copies (A-9) |
| Charter and Events | No coupling in either direction | Charter cannot reproduce governance from a recorded fingerprint, which later evidence would want (A-2) |
| Charter and organisational authority | No roles, delegation or trust model in Charter | Profile selection decides human or agent for a step (A-4); "who may waive" exists only as prose in directives |
| Plans | The integration is commissioned and the first consumer ruled | [O] Core's roadmap still says the offering "stays in core and is replaced in place"; [S] Charter's milestones still say "4.x cutover"; neither repository's documents mention epic 768. Known to the roadmap's section 6 as obsolete |

## 7. Beneficial emergent capabilities

Things the implementations do that the reference could adopt or lean
on. All [I] over the evidence above.

- **Adoption, force and applicability as three facts.** A tested
  vocabulary for distinctions the direction lists in prose.
- **Established against request facts, with attribution.** A concrete
  form of "distinguish declared context from authoritative
  information".
- **A guarantee stated at the command surface** (#7908). The pattern
  fits every guarantee an increment must preserve: say it where the
  user meets it, so it survives the replacement of what is behind it.
- **Establishment authority judged by effect** (#758). Shows that
  Charter's own guarantees need an internal distinction of authority,
  without any organisational model.
- **Collisions judged per closure.** Independent publication does not
  require compatibility with every other pack.
- **Considerations orthogonal to force** (Open Book B). Judgement
  content can grow without moving any obligation.
- **Explicitly non-adopting relations** (`tension`, `rejects`). A
  precedent for separating the meanings of `requires`.

## 8. Work the evidence does not ask for

- **A bulk extraction of principles**, or any schema work for
  Principle, Creed or Values before their semantics are agreed.
- **Any change for dropping Axiom.**
- **A trust taxonomy or competence model.** None is built; the one
  scenario that names one is unbound.
- **Draining Core's activation package before offering reads move.**
  Core's own roadmap and the Wayfinder roadmap both place it later.
- **Unifying the lane machine now.**
- **A compatibility layer or dormant seam in Core.** The propagator
  removal shows what becomes of one.
- **A further general investigation.** The rulings ask for none, and
  this one found no reason to.

## 9. Referrals to the synthesis, and disagreements with earlier assessments

### Disagreements

| Earlier statement | Where | What this investigation found |
|---|---|---|
| The offering is "read-only behind one module, `charter.offering.api`", "the cleanest place to cut"; step 3 "through `charter.offering.api`" | Direction check, note 5 and roadmap inputs; roadmap sections 2 and 7 | A-1. The module has no command-line consumer and forbids one. The consumed surface is the facades and the activation package |
| Core "imports six value types from the external Events package" | Direction check, cluster E | Core imports the fold itself, evidence types and the transition validator, in 27 files |
| Charter "supplies what an actor needs to judge, and does not judge" | Direction check, meta-model reading | Holds for governance. Qualified by two computed selections (A-4) |
| Core issue 7908 is an open P0 | Roadmap sections 2 and 4 | Landed in Core at 10:43 UTC on 14 December, with a test stating the guarantee |
| Contract fragments: 60, 25 breaking | Direction check | Confirmed at `0d08a187` [O] for the count of 60 |

None of these changes a ruling. The first changes how one accepted
step is described.

### For the roadmap synthesis

1. **Restate step 3.** [R] Describe the first increment by the reads
   and callers it moves, not by the module name, as epic 768 is relayed
   to do. The accurate account of the callers is in section 2.
2. **Keep the #7908 test as the model** for "guarantees preserved" in
   each increment's record. [R]
3. **Carry A-5 and A-10 as notes on the consultation increment**, and
   A-6 on the establishment increment. They are not prerequisites of
   anything earlier. [R]
4. **Do not add** the Events findings to the roadmap. They are evidence
   for a question already held open. [R]
5. **The plan pages in Core and Charter** still describe retired plans;
   the roadmap already lists them as obsolete. No further referral.

### For the Architect's attention

Each is a question the evidence raises. None is urgent in the sense of
blocking work in hand except the first, which is a matter of
description.

1. **What the first increment comprises** (A-1). Whether the Architect
   wishes to say which offering reads make the "coherent authoritative
   offering-read capability" of R-3, or leaves that to the undertaking
   now that the seam is known not to be one module. *Needed before the
   increment's completion conditions are fixed.*
2. **Whether deterministic retrieval includes deterministic selection**
   (A-4): profile selection and model recommendation, and the standing
   of Charter's ADR-0014 on arithmetic over a creed against "no
   automatic scoring". *Needed before consultation consumes
   selection; otherwise the domain discussion.*
3. **What `requires` means** (A-6): intellectual dependence, retrieval
   reach, adoption, or three relations. *Needed before establishment is
   integrated.*
4. **What a consumer may do with an inapplicable mark that rests on its
   own declaration** (A-5). *Needed by the consultation increment.*
5. **No decision is asked** on Axiom, on lane legality, on the
   lifecycle schema's owner, or on Events. The evidence supports the
   direction or the existing open question as it stands.

## 10. After the 14 Dec conceptual-centre dispatch

*Addendum of 14 December 2026, about 15:40 UTC. Sections 1 to 9 are
kept as written at `33b81c18`.* After this report was pushed, the
dispatching session relayed a dispatch from the Architect's delegate,
"Charter's conceptual centre", recorded verbatim at Wayfinder commit
`42b557bd`, file `dispatch/2026-12-14-k4-charters-conceptual-centre.md`
[O]. It defines a Charter as "an established way of working pertaining
to a particular organisational or operational context, made available
as governance and guidance to actors", asks for "equivalent offerings,
not identical implementations", and recommends "a meaningful
fresh-project establishment-and-consultation journey" as the initial
responsibility-transfer increment "rather than replacement of an
operationally insignificant offering interface". The dispatching
session states that R-3 remains the ruling of record [T]. No new
reading of the repositories was done for this addendum; it re-reads the
evidence above.

### Where an assessment changes

| Finding | Earlier assumption | Consequence of the dispatch | Finding and recommendation now |
|---|---|---|---|
| A-1 | The first increment is offering reads (R-3) | If the recommended journey is adopted, the offering seam is no longer the first cut | **Finding stands**, and is evidence for the dispatch's phrase: the named module carries twelve names and has no command-line consumer. It is evidence against the phrase if "offering interface" means the facades, which carry 203 import lines and are not insignificant. **Recommendation changed:** "restate step 3" (section 9) applies only if R-3's offering reads stay first. Architect question 1 becomes: which of the two is the first increment |
| A-10 | Core's activation package is a note for later increments | It becomes the centre of the first one. Establishment and consultation in Core are the interview, compiler and synthesiser, the context rendering and 349 import lines, with 227 internal reaches frozen as a baseline | **Finding stands; its timing moves to the first increment.** The split in section 2's table (what is Charter's, what stays Core's own application) is what such a journey has to draw first |
| A-2 | Offering reads need little of what is unreleased | Establishment and consultation need activation writes, scoped tokens, applicable environments and body reads through the client. All are later than rc.3, and the last is hours old | **Finding stands and weighs more.** The baseline of R-4 has to cover more of the unreleased contract for this journey than for offering reads |
| A-5 | A matter for a later consultation increment | Consultation is in the first increment | **Timing moves earlier.** A fresh project whose composer establishes its facts narrows the gap; the consumer's rule for a self-declared mark still has to be stated |
| A-6 | To be settled before establishment is integrated, later | Establishment is first. The dispatch agrees that "registration and availability … do not automatically establish normative standing" and that registering the foundational pack and establishing a Charter "are distinct acts" | **Finding stands and is sharpened.** Two observed things now contradict agreed direction, not only candidate direction: the glossary's "activating the source pulls the target in", and the built-in `default` preset, "Every built-in artifact is effective". The dispatch also says not to settle the relationship vocabulary on this basis; a first journey can avoid the question by adopting only what is explicitly selected, and saying so |
| A-4 | Needed before consultation consumes selection | Unchanged in substance. The conceptual centre gives no answer: who performs a step can be read as part of a way of working, and computing the choice is still a selection | **Stands.** A first journey need not consume either selection |

A-3, A-7, A-8 and A-9 are unchanged. The dispatch restates the boundary
A-3 found to hold.

### Does the conceptual centre help

**It improves coherence, on this evidence.** [I]

- It explains what Charter already built. Adoption, force and
  applicability as three facts (A-5) are the dispatch's intellectual
  and normative concerns kept apart; Open-Packs' own ruling that force
  is "a property of the adopting project's charter" says the same.
- It names historical constraints the evidence had found one by one:
  the asset tier order over local paths, the layout of the project pack
  Core synthesises (Charter issue 452), the default preset, and the
  `applies_to_languages` filter already removed. "Equivalent offerings"
  releases a fresh-project journey from reproducing them.
- "Project-local intellectual collections use the same Pack concept"
  matches Charter, where organisation and project packs register [S],
  and does not match Core's synthesiser output, which Charter's
  documents say cannot register [S].
- [P] The journey exists on Charter's side today: the quickstart and
  the book-project demonstration are a fresh establishment followed by
  consultation, and both ran here. Nothing comparable exists on Core's
  side.

**What it does not resolve, and one tension it creates.** [I]

- **A fresh-project journey leaves existing projects on Core's Python
  charter.** For a time there are then two sources of governance, by
  kind of project. R-3 says "Transfer the responsibility and its
  callers. Retire superseded mechanisms" and "Do not introduce a
  permanent shadow, competing authority". The rulings also allow
  "justified temporary transition mechanisms". Whether the recommended
  journey is such a mechanism, and what ends it, is not said in the
  dispatch. This is the one point where the recommendation and the
  ruling of record need reconciling by the Architect, and it is a
  better-posed question than A-1's was.
- **"Normative qualification"** (an adopter qualifying an expectation
  without copying the directive) is offered as a candidate. In the
  evidence read here, applicability conditions and allowances are
  authored in the pack, and Charter's conditional overrides replace
  material [S]. Whether an adopter can today qualify a directive's
  force without replacing it was not determined.
- The arrangement by which the command line reaches a service
  (section 2) is as unmade for this journey as for offering reads.
- The lifecycle and guard kinds stay in Charter's pack contract. The
  dispatch's "not an execution governance engine" is consistent with
  how they are built (representation only), and leaves their owner as
  open as before.

### For the synthesis

[R] Carry A-1 as evidence relevant to both candidate first increments,
not as a call to restate step 3. Put the reconciliation of the
dispatch's section 7 with R-3 to the Architect as a single question,
with A-10, A-2 and A-6 as what each answer costs. Nothing here asks
for new work or a further investigation.

## 11. After the source export

*Addendum of 14 December 2026, about 16:30 UTC. Sections 1 to 10 are
kept as written at `7eb8b029`.* The dispatching session supplied the
"Operation Parallax architectural source export, 14 Dec 2026" (below,
"the export"): four page exports and diagrams prepared outside this
repository, received at commit `bb7780f2` of a temporary branch and
not committed here. It is cited by file and section. Its own README
says its statements keep their original status and that it "carries no
authority for ratification".

**What was read.** The README; in `wayfinder.md`, the sections from
"Drawbridge — integration sequencing, 13 December 2026" to the end
("Decision B — single evolving product line"); in `terminology.md`,
the sections from "Environmental forces and suitability — 12 December"
to the end; and searches of all four pages for the terms behind
findings A-1 to A-10. The earlier chronology, `common-ground.md` and
`actual-projects-engineering.md` beyond those searches, and the
diagrams were not read. Everything quoted from the export is relayed
[T]: its repository observations are another party's and were not
re-checked.

### Findings it corroborates or enriches

| Finding | What the export adds | Effect |
|---|---|---|
| A-1 | `wayfinder.md`, "First Contact A–F — [the Architect]'s successor direction, 14 December": a runner that traced Core `b0b36ff5` reports "Existing offering API only three minor reads; 98 files import activation, direct pack scanning bypasses seam", and concludes the offering API is "not meaningful consumer seam" | **Corroborated by a separate reading at an earlier Core revision.** The measures differ: this report counts 12 exports and no command-line importer; the runner counts three reads. They agree on the conclusion. It also settles what section 10 left open about the phrase "operationally insignificant offering interface": it means that module |
| A-6 | Same section: "Fresh default activation returned zero artefacts/empty skipped report vs Core 38 directives". The Architect's direction there: preserve intended intellectual investment, "not absent-means-all or exact 38-directive output" | **Answers what section 4 left unverified**, as reported: in the service an adopter who selects nothing has nothing in force; in Core the same default yields 38 directives. The two consumers do disagree, as section 4 supposed. The glossary's "activating the source pulls the target in" and the preset's "Every built-in artifact is effective" describe the historical consumer |
| A-2 | Same section: "pack revisions mutually incompatible" between the Core, Charter and Open-Packs revisions the runner used; a draft Charter change (#772) repairs retry, write replay and "actual body decoding" | **Enriched.** The baseline of R-4 has to name one Open-Packs revision that all three agree on, and the client's body reads are still being repaired |
| A-10 | `wayfinder.md`, "Release scope and independent lifetimes — 14 December 2026": "Mission record domain semantics do not belong in kernel; generic access/decoding may be reusable there." "Drawbridge": "#8190 shared mechanics not semantic ownership" | **Consistent with section 2, and more precise.** The Mission type key is Mission semantics, and its home is not the kernel either. The tier order reading matches |
| A-8 | `wayfinder.md`, "Concrete collaboration scenario — decision moment during a Mission": the Events decision point is a "reported existing capability, not independently inspected in this discussion" | **Section 5 supplies that inspection.** Its result should reach the reference before the scenario is drawn: the existing decision point checks asserted fields and verifies no authority |
| Limits | `wayfinder.md`, "Drawbridge — integration sequencing, 13 December 2026" holds the Drawbridge disposition, ratified "13 December 20:34 CET" | The roadmap and this report's sources could not follow that reference. It is now readable, outside the repository, and agrees with the roadmap's sections 1 and 7 as written |

### Findings it qualifies

- **Section 5, "a point for the direction itself".** `terminology.md`,
  "Evolutionary Bridge distinctions — 13 December", defines domain
  legality, actor authorisation and event admissibility as "distinct
  semantic responsibilities … not a prescribed service topology". [I]
  That removes most of the caution: the direction did not ask for
  separate boxes. What remains of it is narrower. In the code, the
  write gate decides legality and admissibility in one step and the
  fold arbitrates admissibility again on reading, so a reference
  should not suggest they have separate owners today.
- **A-4.** `terminology.md`, "Environmental forces and suitability —
  12 December": "Charter is purely deterministic, with no AI/reasoning
  component; it resolves explicit rules and relationships". [I] Both
  selections are deterministic and satisfy that sentence. The searches
  found profile selection named twice as a research priority and found
  nothing ruling on it or on the model recommendation. A-4 stands as
  an unresolved allocation, not a breach.
- **Section 10, the tension with R-3.** `wayfinder.md`, "Decision B —
  single evolving product line": "reject separate long-lived successor
  integration branch. Release RC9 and progress to a sufficiently stable
  release first; then explicitly decide whether to incorporate Charter
  service. If adopted, commit to the direction rather than maintain
  parallel long-lived branches." [I] Section 10 asked whether a
  fresh-project journey beside existing projects is a temporary
  transition and what ends it. Decision B answers the part about
  branches: there is no parallel Core line. It does not answer the part
  about projects: the same section records "fresh journey first,
  existing project transition completes transfer" as a recommendation
  "pending explicit operator ratification".

### Contradictions, classed

| Between | And | Class |
|---|---|---|
| Offering reads first (R-3; roadmap step 3) | Establishment and consultation first (`wayfinder.md`, "First Contact: equivalent offerings…": "Earlier offering-read-first assumption superseded as proposed increment") | **Deliberate evolution**, dated and reasoned from the runner's evidence, which A-1 independently supports. In this repository R-3 is still the ruling of record, so the roadmap and the export disagree until one is reconciled |
| Core's default of 38 directives; "pulls the target in" | "Registration makes material available, not automatically binding" (`terminology.md`, "14 December — Pack and establishment clarification") | **Deliberate evolution.** The historical default is named an accidental default, not a successor requirement. What stays inconsistent is only the Open-Packs glossary text, which still states the old meaning as current |
| "Commission the integration undertaking now … Proceed towards meaningful responsibility transfer" (R-2, in this repository) | "then explicitly decide whether to incorporate Charter service", superseding "any implication that commissioning preparation constitutes adoption" (Decision B) | **Not settled by what was read.** They can be read together: preparation is commissioned, adoption is a later explicit decision. But the roadmap's sections 1 and 7 present the transfer as under way, and its step order has no decision point of that kind. Which reading holds is the Architect's to say |
| Axiom in the Sense-making meta model | Axiom dropped from Charter | **Deliberate evolution**, stated as such; section 4 found it costs nothing in either repository |

### What does not change

A-3, A-5, A-7 and A-9 are untouched by what was read. Nothing in the
export contradicts an observation made at source in sections 2 to 5.

### For the synthesis

[R] Two items, neither new work. First, section 9's first question to
the Architect and section 10's single question are both overtaken:
the first increment's shape is already redirected in the export, and
the remaining question is the third row above, whether the roadmap
should show adoption of the service as a decision still to be taken
after a stable Legacy release. Second, the comparison this report
could not make with the laboratory findings of the Architect's delegate (section 1)
is partly made by the first table here: where the two overlap, on the
seam and on default activation, they agree.

## 12. After the First Contact evidence file

*Note of 14 December 2026, about 17:00 UTC. Sections 1 to 11 are kept
as written at `df125feb`.* The dispatching session supplied a relayed
evidence file, "Operation Parallax — First Contact evidence transfer"
(below, "the evidence file"), assembled read-only outside this
repository and not committed here. It holds the First Contact runner's
messages, passages of an earlier integration note ("E7") and of the
laboratory records of the Architect's delegate, and its own interpretation, which it
marks apart from the originals. Read here: its sections 2 to 4, 6 and
7. Its section 5 and appendices were not read. All of it is relayed
[T].

### Corrections to section 11

Section 11 summarised the runner's result from a secondhand line. The
originals say less, and the summary overstated twice.

| Section 11 said | The evidence file records (sections 3.1 and 4.1) | Corrected reading |
|---|---|---|
| A fresh default activation "returned zero artefacts"; "an adopter who selects nothing has nothing in force" | After the `default` preset on a fresh activation, 6 artefacts were in force. The action contexts for specify, implement and review each returned no artefacts and an empty skipped report | Not nothing in force: six. What was empty is the context an actor would be given for an action |
| "in Core the same default yields 38 directives" | The 38 is cited from the run in Core issue 8018, not measured by the runner; it counts directives only, against "artefacts" on the service side | Not like for like, and not measured in the same run. The direction of the difference stands; the figures do not compare |
| The runner "found" the pack revisions mutually incompatible | Core's inability to load current Open-Packs is from the earlier note and a repository instruction file, "not re-run"; no command is recorded for Charter refusing the tree Core pins | Reported, partly from reading. The A-2 enrichment in section 11 is weaker than written |

One conclusion of section 11 holds with the corrected facts and can be
put more exactly. Section 4 left open whether the built-in `default`
preset, described in Open-Packs as "Every built-in artifact is
effective", binds an adopter to everything. On one local run it did
not: six artefacts were in force. The preset's description is
therefore not what the service did.

### A-1: the counts, defined

The evidence file's section 6.1 notes that this report's definitions
were not available to it. They are:

- **"No consumer in the command line"** counts modules that import
  `charter.offering.api` directly, at Core `55a30704`: five, all inside
  `src/charter` [O]. The earlier note records the same five. The
  runner's "three" counts something else: command-line journeys whose
  content is served by those symbols through the facades. Both are
  right under their own definition.
- **349** counts import lines from `charter.activation` in
  `src/specify_cli` [O]. The runner's 98 counts files, at an earlier
  revision. Neither confirms the other.
- **"About 160 names"** is the 12 names the top-level facades take
  through `offering.api` plus 149 they take from offering internals
  [S]. It is not the 80 re-exports of `charter/activation/api.py` that
  the earlier note counts.

No figure here contradicts one there once the units are kept apart.

### A-1: two qualifications

- **The gates see imports, not paths.** Section 2 said the offering
  internals "are sealed from consumers" and cited the boundary gates
  as support. The runner records direct filesystem scans of the pack
  tree and of `src/charter/offering` from several places in Core that
  "no architectural gate sees". Sealed against imports, then, and not
  against reading the files. This was not re-checked here.
- **The module never claimed to be a runtime boundary.** The evidence
  file's section 6.3 makes the point section 2 quoted without drawing:
  the docstring says "not as a runtime door". What overstated the seam
  was the plans that named it, in Core and then in the direction check
  and roadmap. A-1 is a finding about those descriptions, not a defect
  of the module.

### What it adds to other findings

- **A-10.** The runner's prepared journey rendered an implement
  context of 88 items at about 76 KB, against a context budget of
  40 KB in Core today. [I] Rendering and budget stay with the
  consumer, as section 2 said, and the #7908 guarantee, complete or
  marked incomplete, is tested by the first real consultation.
- **A-5, the same kind of obligation.** A Mission type not in force
  answers successfully with no artefacts. The runner's adapter refuses
  that as not established. [I] Like a self-declared inapplicable mark,
  an empty answer is something the consumer must not read as "nothing
  applies".
- **Section 10.** The dispatch's "only the foundational pack is
  registered by default" cannot be done through registration today:
  the service refuses to register a built-in-level pack, which
  agrees with section 3 ("built-in packs do not" register), and the
  runner placed the files instead. That is a contract matter already
  with the undertaking.

### What does not change

The findings of sections 2 to 5 made at source, the table of findings,
and the classification of contradictions in section 11.
