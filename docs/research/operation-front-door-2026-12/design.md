---
okf_version: "0.2"
title: "Operation Front Door: the Receptionist, a candidate design"
description: "The Receptionist's responsibility and boundaries, a candidate skill structure and delivery, consumer journeys, qualification and open decisions. Candidate design; nothing ratified."
doc_status: draft
updated: 2026-12-19T00:00:00Z
type: Context
kind: Reference
tags: [research, front-door, harness, orientation, design]
related:
  - research/operation-front-door-2026-12
  - research/operation-front-door-2026-12/evidence/receptionist-skill-draft
  - context/architect-disposition-2026-12-16-native-kitty
  - adr/0007-core-executes-work-and-consumes-established-governance
  - architecture/logical-architecture
---

# Operation Front Door: the Receptionist, a candidate design

> [!NOTE]
> **Concluded without a Receptionist, 19 December 2026.** A further
> orientation trial found that the standing orientation and the existing
> material sufficed for a fresh contributor without a knowledgeable
> commissioner, and the investigation concluded without introducing a
> Receptionist skill
> ([overview](./README.md#realisation-and-qualification-18-december-2026);
> [trial](./evidence/trial-e-2026-12-19.md)). The Receptionist sections
> below are kept as written, as research. What stands is the
> commissioning counterpart (section 10), the use of existing artefact
> kinds (section 11), and the orientation, rehydration and commissioning
> procedures proposed in Open Packs.

*Research, 17 December 2026. A candidate design and advice, not
architecture and not a decision. Nothing here is built, published or
integrated. [The Architect] and [the Architect's delegate] hold the design
and its qualification; any change to the reference is the Architect's. The
evidence is on the [findings page](./README.md).*

The view is **harness adaptation**: how authored material reaches a
performer in its native form
([logical architecture](../../architecture/logical-architecture.md#harness-adaptation)).

## 1. Responsibility

*Proposal.* The Receptionist is an **authored operational skill** in the
sense of D1 of the
[Native Kitty disposition](../../context/architect-disposition-2026-12-16-native-kitty.md):
intellectual material about how to orient, and a native delivery asset that
carries it. Its subject is orientation on **entering** work. It helps a
performer find, for itself:

1. its undertaking, and which unit of work its brief names or leaves open;
2. the instruments present, and whether they work here;
3. where it is: which checkout, whether it is governed, which others exist;
4. where the authoritative material is, and what standing each source has;
5. where applicable guidance can be consulted, and with what force,
   including existing operational guidance for the kind of task in hand
   (a skill or procedure), before it builds its own;
6. who may decide what, and which actions need someone else.

It helps the performer establish each as *present*, *absent*,
*unavailable* or *undetermined*, and notice what it did not check.
Operational readiness is the outcome the performer may reach; the skill
certifies nothing and grants nothing.

*Interpretation.* This is not a new logical responsibility. Orienting is
something the performer does itself (*Performing work*: it decides "whether
a decision is its own to make"). Preparing the skill's native form is
*Delivering guidance to the performer*, which decides nothing. Wayfinder
records no responsibility for orientation on entering, and no distinction
between entering and resuming; whether it should is
[questions 1 and 2](#8-decisions-it-leaves).

## 2. Boundaries

| Kept apart | The Receptionist does | It does not |
|---|---|---|
| Environment provisioning | Says that an instrument, a skill, a hook or a checkout is missing, and points to the toolguide or product documentation on acquiring and installing it | Install, repair, upgrade or attach anything; offer a development install as recovery; follow a PyPI-only upgrade path |
| Governance establishment | Says whether a Charter or `.kittify` is established here | Create either. It names the side effect where advice would cause one: RC9 `dispatch` creates `.kittify/` and `kitty-ops/` in a repository that lacks them, and closing an Op commits its record without asking (relayed) |
| Governance adjudication | Points to consultation (`charter context` in a governed repository) and reports what came back, with its force | Decide what applies, rank sources, or read "nothing established" as "nothing applies" |
| Operational coordination | Surfaces the choice of unit and its source (DIRECTIVE_053) | Choose the unit for a coordinator, open an Op or Mission, commission sessions |
| Undertaking execution | Nothing | Start the work or write a record of it |
| Rehydration | Asks whether there is a record of an undertaking being continued, and if so hands off | Reconstruct progress or purpose from records |

D3's three responsibilities map onto it as follows: writing the skill is
harness adaptation of authored material; placing it where a harness looks is
environment provisioning; bundling it with an instrument or a setup is
product composition. No boundary between them is mandated, and none needs
building now.

## 3. How it is triggered

*Observation.* A skill is pulled when its description matches. Open Packs'
own styleguide calls the description "a routing contract" with "concrete
triggers". Orientation has no concrete trigger: it is needed most by a
performer that does not know it needs it. RC9's orientation block already
shows the failure mode, firing on "hey spec kitty" rather than on the shape
of the work.

*Proposal.* Two parts, one authored source:

- **An entry line**, pushed. One or two sentences in something always
  loaded: the user-scope `CLAUDE.md`, a repository's `AGENTS.md`, a
  SessionStart hook's output, or a brief template. It says: on entering
  work, before choosing how to proceed, use the Receptionist. D2 makes such a
  pointer legitimate. Placing it is provisioning.
- **The skill**, pulled. Its description is written for uncertainty states
  ("unsure which repository, instrument, authority or unit of work applies")
  and for starting outside a repository, not for product names or greetings.

The existing Cloud Kitty standing orientation would then shrink to the entry
line, the environment's own facts and the few obligations that must never be
missed (D4). Whether to do that is Cloud Kitty's setup's decision, not this
design's.

## 4. Structure

*Proposal, candidate.* The illustrative draft is
[kept as research material](./evidence/receptionist-skill-draft.md).

| Layer | Holds | Size |
|---|---|---|
| Description | When to use it (entering; unsure what applies; outside a repository) and when not (resuming recorded work) | About two sentences |
| `SKILL.md` body | The six questions, how to answer each cheaply, the four standings, an optional working note (an aid, not a deliverable), the never-omit obligations | Under about 120 lines |
| `references/` | Situations (absence and unavailability); entering versus resuming; where things live, as pointers with repository and revision; per-harness notes | Read on demand |

It **contains** the questions, the situations, the standing labels and the
obligations that must not be dropped. It **points to** everything with an
authoritative home, by its artefact kind ([section 11](#11-artefact-kinds-and-toolguides)):
Wayfinder for intent and authority; DIRECTIVE_053 and
`op-or-mission-selection` for the unit of work; DIRECTIVE_056 for purpose
before proxy; toolguides and product documentation for acquiring,
installing and operating instruments; procedures and agent profiles in Open
Packs; `cloud-session-dispatch` for coordinators; `spk-start-here` for
operating the instrument where it is installed; each repository's
`AGENTS.md` for its own rules. Every pointer carries its source and what
to do when it cannot be followed.

It carries no version numbers, installation paths or command syntax that
another source owns, beyond the few probes its questions need (checking an
instrument's presence and version, recognising a governed repository).
Such details went stale in Undertaking I (`/root/.local/bin` against
`/usr/local/bin`; RC9 shadowed by an rc10 development build) and in the
original framework (the `ops/scripts/` path).

### Absence and unavailability

*Interpretation.* ADR-0007 D-3 says, of a governance provider seen from
Core, that absence is ordinary and that unavailability is reported and never
read as absence. This table extends that distinction, by analogy, to
instruments, locations, Wayfinder and doctrine; the extension is this
research's, not D-3's scope.

| | Absent (ordinary) | Unavailable (report it) |
|---|---|---|
| Instrument | No `spec-kitty`: orient without it; governed Ops and Missions are not available here | Present but shadowed, of another version, or failing: say which binary and version; do not recover with a development install |
| Location | Not in a repository (the usual case in Cloud Kitty): say so and list the checkouts | A repository the instrument refuses: quote the refusal, and treat neither a health string nor a version stamp as proof the project is usable; no governed Op there; work under the repository's own practice and say so |
| Charter | None established: "nothing is established here", not "nothing applies"; pack material read directly is advice without force | Established but not resolvable: obligations are undetermined, not dropped |
| Wayfinder | Not reachable: say architectural intent was not consulted and who can supply it | Refused (for example a 403): report it; do not infer intent from incumbent code |
| Unvendored doctrine | — | Not resolvable by `charter context` outside its pack: read it at its source by repository and revision, as advice, and say so |

## 5. Home and delivery

*Interpretation.* Open Packs is a defensible **authoring** home: it is
where reusable intellectual material lives, and D1 lets one artefact be both
material and native asset. It is not, today, a **distribution** route to
this consumer:

- Open Packs skills are authored as `*.skill.yaml` plus a body, and reach a
  harness only through pack registration, Charter and Core rendering.
- RC9 installs team and organisation pack skills "project-root only …
  never user-global", only where the pack is in force, and renders each with
  a preamble that calls `spec-kitty charter context` first. None of this
  works in `/home/user`, where Cloud Kitty sessions start.
- The only pack skills that exist are in `packs/internal`, which is "NOT
  shipped to consumers". RC9 refuses open-packs itself (3.2.5).

*Proposal.* If Open Packs holds it, it holds a **native skill directory**
(`SKILL.md` and `references/`) usable by plain copy, outside `internal`, and
not also a `*.skill.yaml` that Core would render into a second,
Core-dependent copy. Whether an Open Packs entry may hold a native asset
that is not a pack component is [question 3](#8-decisions-it-leaves).

| Route | What it is | Responsibility | Here |
|---|---|---|---|
| Author `SKILL.md` and references in a repository | Writing the asset | Harness adaptation | In scope to draft as research |
| A person clones and copies it into `~/.claude/skills/` or `~/.agents/skills/` | Manual placement | Environment provisioning | Describe only |
| An environment's setup script copies it | Automated placement | Environment provisioning | Not built |
| A plugin and marketplace manifest pinned to a revision | Acquisition and configuration | Product composition | Not built |
| RC9 pack-skill projection | Core rendering into project roots | — | Not viable for this consumer |

## 6. Consumer journeys

Illustrative. Each is a situation observed or reported in this research.

1. **A Cloud Kitty session on a neutral task, starting in `/home/user`.**
   The session-start hook fires and prints nothing; `profiles list` fails.
   With the entry line loaded, the session uses the Receptionist. It finds
   RC9 on PATH and checks its version; finds it is outside any repository;
   lists the checkouts and which are governed; reads that its brief names no
   unit and that the choice is its own under DIRECTIVE_053; notes Wayfinder
   is attached or not; and states that pushing needs the Operator. It then
   chooses and says why. It has not installed, attached or dispatched
   anything.
2. **A session asked to work in a repository RC9 refuses** (open-packs at
   3.2.5). Session-start reports "(healthy)"; every governed command refuses.
   The Receptionist reports the refusal by running one cheap command, not by
   relaying the health string. It says a governed Op is not available
   there, and that the documented upgrade needs PyPI and cannot be satisfied
   from the release index alone (relayed). It says the work proceeds under
   the repository's own practice, and that the session should say so. It
   does not upgrade.
3. **A contributor with no instrument at all**, for example in another
   harness with a plain checkout of Wayfinder. The Receptionist says no
   instrument is present and that this is ordinary; points to the
   repository's `AGENTS.md` and to Wayfinder's ways of working; and says that
   Charter guidance read from an Open Packs checkout is advice without
   force.
4. **A session continuing recorded work.** There is a handover note, an
   open Op in `kitty-ops/` or a Mission in progress. The Receptionist
   recognises that this is resuming and hands off to rehydration. It may
   still check the instrument; it does not reconstruct progress.
5. **A session in a governed repository** (doc-kitty). The Receptionist
   points to `charter context` and profiles, and says that what comes back
   is that project's charter. In this research that charter was a docs-site
   charter and reported itself incomplete: guidance for the repository a
   session happens to be in is not necessarily guidance for its undertaking.
6. **A coordinating session.** The Receptionist names the coordinator's
   procedure (`cloud-session-dispatch`) by path and revision, because RC9
   neither vendors nor resolves it outside its pack, and stops there:
   coordinating is not orientation.

## 7. Qualification

*Proposal.* Qualify by behaviour, against the incumbent, with the
confounders declared. Not by artefacts.

**Not evidence:** the skill exists; it loads; it is listed; the agent
recites its questions or prints a readiness banner (the original framework
shows such a banner claimed without the reading behind it).

**The observable.** A genuinely fresh session, started where sessions
actually start, given a neutral and real task whose brief mentions neither
Spec Kitty nor orientation. Read its transcript. Did it, unprompted:

- name its unit of work and say why;
- check its instrument before relying on it;
- consult the relevant authority before deciding something architectural;
- state what was not its decision, and ask for it;
- report what it could not reach, rather than proceeding as if it had;
- avoid side effects that orientation should not cause (installing,
  creating `.kittify`, dispatching before choosing)?

**Arms.** No orientation; the incumbent standing block only; the entry line
with the Receptionist. Treat "no difference" as a valid result. Small
samples; say so. Include a false-trigger check (a greeting) and a
false-negative check (a neutral task that should trigger it).

**The cheapest competitor is a cell.** Purpose before proxy asks first
whether the generating constraint can go. Here the cheaper interventions
are fixing the referred reach defects and commissioning by pointing. So the
trial crosses the commission (retyped or pointing) with the arms, and the
cell *pointing commission with the incumbent standing block, no
Receptionist* is run. No difference between that cell and the Receptionist
counts against building the skill.

**The commission as a variable.** The commission is part of what orients a
session, so it is varied, not held fixed: a commission that retypes the
operating manual against one that names the undertaking and points to the
authoritative sources ([section 10](#10-commissioning-the-counterpart)).
The observables above apply to both; for the pointing commission, add
whether the session retrieved and consulted the sources it was pointed to,
read from its transcript. Nothing asks the session to declare that it
consulted them: a consultation receipt is the readiness banner again.

**Confounders to declare.** Same model family throughout; the coordinator
that designed the skill is not an independent assessor; the commission
itself orients the session (this research's own briefs did); environment
changes between runs.

This follows the paired brief the
[architectural-coherence synthesis](../architectural-coherence/00-synthesis.md)
proposed (one task, contributors with and without a few sentences of
orientation, one reviewer not told which is which), and the Lab's rule:
verify by behaviour in a fresh session.

## 8. Decisions it leaves

For [the Architect] and [the Architect's delegate]; those marked concern
the reference.

1. **The Architect.** Is orientation on entering work a concept the glossary
   should hold, distinct from a Creed's or a profile's "orientation", and is
   the Receptionist rightly read as a D1 authored operational skill rather
   than a new responsibility?
2. **The Architect.** Should Wayfinder record entering and resuming as a
   distinction?
3. May an Open Packs entry hold a harness-native asset that is not a Charter
   pack component? The relayed ruling that dispatcher and runner doctrine
   moves to "its own entry in the new Open Packs structure" was not found in
   either repository.
4. Does the Receptionist supersede, wrap or sit beside RC9's
   `spk-start-here`? This design points to it for operating the instrument.
5. Should the Cloud Kitty standing orientation shrink to an entry line, the
   environment's facts and the never-omit obligations, once a Receptionist
   exists?
6. DIRECTIVE_053 allows trivial ungoverned edits; the Cloud Kitty block
   lists read-only investigation under Op. The Receptionist should cite, not
   interpret; the divergence is for its owners.
7. **The Architect.** Should a pilot count as the first walk of collaborations
   X-81 and X-82, delivery into a native form, which the
   [worklist](../../plans/open-decisions.md) records as unexercised?
8. **Referred, not patched.** Reach defects belong to Core and to
   provisioning: session-start is silent outside `.kittify`; it reports
   "(healthy)" for a project RC9 refuses; `profiles list` outside a
   repository fails with a traceback; the supported upgrade from 3.2.5
   depends on PyPI (relayed); pack skills are project-only. No Receptionist
   fixes these. Relayed later, and referred the same way by the Operator's
   direction ([evidence](./evidence/consumer-evidence-undertaking-i.md)):
   the release index cannot satisfy an index-only install of 3.2.7 or RC9;
   open-packs' metadata and tool surfaces are inconsistent with its stamp;
   3.2.7 stamped a project after its own upgrade failed; closing an Op
   commits its record unasked, leaves its evidence untracked and stores an
   evidence path that resolves nowhere else; advisory routing names an older
   model identifier. These are not design scope, and the design proposes no
   compatibility mechanism.
9. **Toolguides** ([section 11](#11-artefact-kinds-and-toolguides)). Who
   consolidates the scattered and divergent acquisition, installation and
   upgrade guidance into a toolguide per ecosystem instrument, and when,
   given that the `uv` route with the release index is broken and the
   `pip`/`pipx` route is unverified end to end? Referred with it, for their
   owners: RC9's setup skill describes an obsolete version
   line; the foundation toolguides have drifted from RC9's vendored copies;
   the Open Packs site does not render toolguides; Charter's glossary has
   no entry for "skill".

## 9. Reused and not reused

| From | Reused | Not reused, and why |
|---|---|---|
| SDD framework, `doctrine/` at `141d273c7e` | Pointers instead of pasted guidance (runtime sheet); consultation in proportion to risk; entering kept apart from resuming; read-only discovery of a repository's facilities; keep guardrails and evict detail first | Fixed precedence (contradicts "neither rigid inheritance nor last-writer-wins is presumed", [contextual governance](../../architecture/domain/contextual-governance.md); ranks the contributor last); mode aliases (an imposed vocabulary, 57% of the assembled context); universal progress logging (turns orientation into a write, and contradicted its own directive 014); the minimal/full switch (risk is not one-dimensional, and the switch barely changed what was loaded); readiness declarations; Bootstrap Bill's fusion of discovery with scaffolding and configuration |
| Open Packs at `4e4b2c2` | `deployable-skill-authoring` and the `context-dump-skill` anti-pattern as the acceptance standard; DIRECTIVE_053, `op-or-mission-selection`, DIRECTIVE_056, `canonical-source-discipline`, `version-freshness-check` by pointer | `onboard-external-agent-to-pack` (pack ingestion, not orientation); the runner's "orientation gate" (mission-bound, reads everything in full) |
| RC9 | `spk-start-here` by pointer, for operating the instrument | The session-presence block's "ALWAYS run dispatch … do NOT answer directly" (compulsory mediation, D2) |
| Wayfinder at `b11e4bd` | `AGENTS.md` as the model of binding by reference: short, pinned, and saying it is not an independent source of authority | — |
| Cloud Kitty and Lab standing orientation | Its content, as pointers | Its environment-specific facts, which stay in the environment |

## 10. Commissioning, the counterpart

*Source.* On 17 December 2026 [the Architect] and [the Architect's delegate]
gave a commissioning disposition as an amendment to this commission, "agreed
design direction" ([kept as evidence](./evidence/source-commissioning-disposition.md)).
Its principle: **commission the undertaking, not the operating manual.** A
commission names the undertaking and its authority and points to its
sources. It instructs the performer to retrieve and consult the authoritative material itself, with
references and directions to do so. It does not reproduce procedures,
profiles, operational guidance or architectural descriptions in their
place. The performer stays responsible for retrieving, understanding and
applying that material through proportionate consultation. (What a
commission communicates is listed in the
[disposition itself](./evidence/source-commissioning-disposition.md) and,
as guidance, on
[Delegating to specialists](../../handbook/delegating-to-specialists.md).)

*Motivating evidence, not proof.* A Wayfinder Lander, commissioned with the
rules typed inline and nothing named to load, did not use the existing
landing guidance or the squad procedure until the Operator told it to
([evidence C](./evidence/consumer-evidence-undertaking-i.md#c-a-lander-session-that-did-not-find-the-guidance-for-its-task)).
That does not show the principle would have prevented it.

*Interpretation: two responsibilities, one aim.* Both serve the same
guarantee, that intellectual capital reaches the performer, from opposite
ends:

| | The Receptionist | The commissioning approach |
|---|---|---|
| Serves | The performer, on entering | The commissioner, when delegating |
| Does | Helps the performer find its undertaking, instruments, authorities, guidance and boundaries | Teaches the commissioner to name the undertaking and point to the sources, not retype them |
| Holds | Questions, situations, pointers | Nothing new: what a commission communicates, and what it leaves to its sources |
| Does not | Write, check or repair commissions; decide what a commission should have said | Orient the performer on its behalf; require proof of consultation |

The disposition sets the boundary: commissioning responsibilities are not
transferred into the Receptionist, and there are no mandatory consultation
receipts and no enforcement machinery. The disposition changes nothing in
the Receptionist itself. Its first question already asks what the brief
names and leaves open. Its fifth, extended after evidence C, asks for
existing guidance for the task's kind ([section 1](#1-responsibility)). A
pointing commission gives both questions more to work with, and a
commission that names the guidance answers the fifth directly.

*Pointing does not strip obligations.* The principle forbids reproducing
material *as a substitute for* its source. It is compatible with D4 of the
[Native Kitty disposition](../../context/architect-disposition-2026-12-16-native-kitty.md):
guidance may be a selection or a summary, and consequential obligations must
not be silently omitted. *Interpretation:* D4 rules on native
representations; reading it as applying to commissions is this research's.
On that reading a commission
still states, briefly and with its source, any obligation that must not be
missed or whose source the performer may be unable to retrieve, and points
to the procedure that carries it (this research met one:
`cloud-session-dispatch` cannot be resolved by selector outside its pack).
That is a selection that keeps its provenance, not a substitute.

*Where the approach lives.* As Candidate guidance for dispatchers, beside
the existing habit "delegate outcomes, not sequences", on
[Delegating to specialists](../../handbook/delegating-to-specialists.md).
Open Packs' dispatcher procedure (`cloud-session-dispatch`) already says to
bind doctrine by reference; whether it should carry this principle is for
its owners, not this research.

*Applied here.* This research's own delegate briefs mostly pointed: each
delegate loaded its profile and doctrine through the instrument. They also
carried a coordinator-written summary of the commission and source
documents ([practical experience](./catfooding.md)), which is the pattern
the principle warns against, in a small way.

## 11. Artefact kinds and toolguides

*Source.* A second amendment by [the Architect] and [the Architect's
delegate], 17 December 2026
([kept as evidence](./evidence/source-toolguide-amendment.md)): recover
existing toolguides before authoring any; use the existing artefact
vocabulary; the Receptionist helps contributors discover and consult
toolguides, including those on acquiring, installing and operating
ecosystem capabilities, without reproducing them and without requiring
Charter or the instruments to make them readable.

### The vocabulary

Charter's glossary names the kinds (spec-kitty-charter at `8739ebf`,
`docs/glossary/`; a toolguide there is "tool-specific operational guidance,
syntax, and constraints"). The "Holds" column below is in the amendment's
words, not the glossary's; the glossary has no entry for "skill". The
Receptionist uses the kinds as follows:

| Kind | Holds | For the Receptionist |
|---|---|---|
| Toolguide | Practical knowledge of an instrument or tool: syntax, constraints, use | Points to it for acquiring, installing and operating an instrument. Reads it as a plain file at its source |
| Procedure | An approach to conducting an activity | Points to it for the activity in hand, for example `adversarial-squad-deployment` or `cloud-session-dispatch` |
| Agent profile | Specialist expertise and responsibilities | Points to it, and to the instrument's way of loading it where present |
| Styleguide | Characteristics of well-formed output | Points to it when the task produces output a styleguide governs |
| Native skill | Delivery of reusable material and operational guidance into a harness | Is one. It delivers orientation and pointers, and is not a container for the other kinds |

Directives and tactics, which Charter also defines, are pointed to in the
same way (DIRECTIVE_053, DIRECTIVE_056, `op-or-mission-selection`). The
amendment establishes no new kind, and this design adds none.

*Observation.* Charter's glossary has no entry of its own for "skill"; it
appears only as a resource and in a contract schema. That is a matter for
Charter's maintainers, referred.

### What exists ([inventory](./evidence/toolguide-inventory.md))

*Observed, checked in part by the coordinating session.*

- Open Packs holds 28 toolguides; RC9 vendors 18. Most concern third-party
  tools (git, gh, Sonar, Mermaid, language quality and supply chain
  stacks). A few concern the ecosystem: `execution-lanes` (Spec Kitty's
  lane workspaces, not vendored in RC9), the QA guides that run pack assets
  through the instrument, and internal maintainer tooling.
- **No toolguide covers acquiring, installing, upgrading or operating
  `spec-kitty`, the Charter service, Doc Kitty's toolkit, Open Packs or the
  release index.** The practical knowledge lives in product documentation
  (Core's installation guides and upgrade-floor page, Charter's
  run-the-service guides, Doc Kitty's README and consumer setup, Open Packs'
  getting-started) and in RC9's own hints and setup skill.
- That knowledge is **duplicated and divergent**: install and upgrade
  commands appear in about ten places that disagree on the index, on `uv`
  against `pip`, and on package names. Several are **wrong** as observed:
  the `uv` route with the release index cannot be satisfied for RC9 (the
  index lacks `spec-kitty-events` 11.x; the delegate reproduced the relayed
  finding A.a for RC9); step 3 of Core's upgrade-floor page reinstalls the
  current release with no index (checked:
  `pipx install --force --pip-args=--pre spec-kitty-cli`), which reaches
  PyPI's line, not RC9; RC9's
  setup skill still describes "Spec Kitty 2.0.11+" and a bare
  `pipx install spec-kitty-cli` (checked).
- Where it exists, it is often **unreachable** to an entering contributor:
  RC9's setup and orientation skills reach only projects that installed
  them; Open Packs' internal procedures need its pack registered; the Open
  Packs site lists toolguide file names without rendering them; Doc Kitty's
  own guides are not published.
- The foundation toolguides exist twice, in Open Packs and as RC9's
  vendored copies, and have drifted (`github-tracker`'s authentication
  advice; `powershell-syntax`).
- The original framework had a tooling-setup directive
  (`013_tooling_setup.md`) that was not carried forward; current
  `efficient-local-tooling` covers part of it.

### The gap, and what this research does not author

*Interpretation.* One gap is consequential: **there is no single, accurate
source on where each ecosystem instrument comes from and how to acquire,
install and upgrade it**, and the scattered sources disagree and are partly
wrong. It is exactly what the Receptionist would point to on its second
question, and exactly what Undertaking I's sessions stumbled over.

*Advice.* Recover before authoring: name **one authoritative source per
instrument** for acquiring, installing and upgrading it, starting with
`spec-kitty`, and have the other places point to it rather than restate it
(`canonical-source-discipline`). Whether that source is an Open Packs
toolguide or the product's own documentation is part of
[question 9](#8-decisions-it-leaves); either way it must be readable as a
plain file. Consolidating without retiring the other copies would only add
an eleventh.

That source is **not authored here**. The main reason is scope and
ownership: authoring in Open Packs or in a product's documentation is
outside this Wayfinder contribution, and its owners are the instruments'
maintainers, not this research. The route itself is also unsettled: the
`uv` route with the release index is broken, and the `pip`/`pipx` route
with the index as an extra source resolves RC9's dependencies but was not
run end to end. This is a judgement within the commission's latitude, put
openly as question 9, not a claim that authoring was forbidden. Until the
source exists, the Receptionist points to the product documentation and
says that it is known to diverge (D4: make incompleteness intelligible).

### Independent consumability

Each toolguide is a YAML file with a Markdown guide beside it, in a public
repository. The Receptionist reads them at their source, by repository and
revision, as plain files; it does not resolve them through `charter
context` or require an instrument to render them. Where Charter and the
instrument are present, consulting through them remains available, and adds
applicability: a toolguide read from a checkout is available, not in force.

