---
okf_version: "0.2"
title: "Operation Front Door: the Receptionist, a candidate design"
description: "The Receptionist's responsibility and boundaries, a candidate skill structure and delivery, consumer journeys, qualification and open decisions. Candidate design; nothing ratified."
doc_status: draft
updated: 2026-12-17T00:00:00Z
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

*Research, 17 December 2026. A candidate design and advice, not
architecture and not a decision. Nothing here is built, published or
integrated. The Captain and K4::Navigator hold the design and its
qualification; the Architect holds any change to the reference. The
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

It reports each as *present*, *absent*, *unavailable* or *undetermined*,
and says what it did not check. Operational readiness is the outcome the
performer may reach; the skill certifies nothing and grants nothing.

*Interpretation.* This is not a new logical responsibility. Orienting is
something the performer does itself (*Performing work*: it decides "whether
a decision is its own to make"). Preparing the skill's native form is
*Delivering guidance to the performer*, which decides nothing. Wayfinder
records no responsibility for orientation on entering, and no distinction
between entering and resuming; whether it should is
[question 1 and 2](#8-decisions-it-leaves).

## 2. Boundaries

| Kept apart | The Receptionist does | It does not |
|---|---|---|
| Environment provisioning | Says that an instrument, a skill, a hook or a checkout is missing, and where provisioning is described | Install, repair, upgrade or attach anything; offer a development install as recovery; follow a PyPI-only upgrade path |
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
| `SKILL.md` body | The six questions, how to answer each cheaply, the four standings, the output note, the never-omit obligations | Under about 120 lines |
| `references/` | Situations (absence and unavailability); entering versus resuming; where things live, as pointers with repository and revision; per-harness notes | Read on demand |

It **contains** the questions, the situations, the standing labels and the
obligations that must not be dropped. It **points to** everything with an
authoritative home: Wayfinder for intent and authority, DIRECTIVE_053 and
`op-or-mission-selection` for the unit of work, DIRECTIVE_056 for purpose
before proxy, profiles and procedures in Open Packs, `cloud-session-dispatch`
for coordinators, `spk-start-here` for operating the instrument, each
repository's `AGENTS.md` for its own rules. Every pointer carries its source
and what to do when it cannot be followed. It carries no version numbers,
installation paths or command syntax that another source owns: those went
stale in Undertaking I (`/root/.local/bin` against `/usr/local/bin`; RC9
shadowed by an rc10 development build) and in the original framework (the
`ops/scripts/` path).

### Absence and unavailability

After ADR-0007 D-3: absence is ordinary; unavailability is reported and is
never read as absence.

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
   relaying the health string; says a governed Op is not available there
   and that the documented upgrade needs PyPI and cannot be satisfied from the release index alone (relayed); and says the work proceeds
   under the repository's own practice, to be said so. It does not upgrade.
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

For the Captain and K4::Navigator, and where marked, the Architect.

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
   depends on PyPI; pack skills are project-only. No Receptionist fixes
   these. Relayed later, and referred the same way by the Operator's
   direction ([evidence](./evidence/consumer-evidence-undertaking-i.md)):
   the release index cannot satisfy an index-only install of 3.2.7 or RC9;
   open-packs' metadata and tool surfaces are inconsistent with its stamp;
   3.2.7 stamped a project after its own upgrade failed; closing an Op
   commits its record unasked, leaves its evidence untracked and stores an
   evidence path that resolves nowhere else; advisory routing names an older
   model identifier. These are not design scope, and the design proposes no
   compatibility mechanism.

## 9. Reused and not reused

| From | Reused | Not reused, and why |
|---|---|---|
| SDD framework, `doctrine/` at `141d273c7e` | Pointers instead of pasted guidance (runtime sheet); consultation in proportion to risk; entering kept apart from resuming; read-only discovery of a repository's facilities; keep guardrails and evict detail first | Fixed precedence (contradicts "neither rigid inheritance nor last-writer-wins is presumed"; ranks the contributor last); mode aliases (an imposed vocabulary, 57% of the assembled context); universal progress logging (turns orientation into a write, and contradicted its own directive 014); the minimal/full switch (risk is not one-dimensional, and the switch barely changed what was loaded); readiness declarations; Bootstrap Bill's fusion of discovery with scaffolding and configuration |
| Open Packs at `4e4b2c2` | `deployable-skill-authoring` and the `context-dump-skill` anti-pattern as the acceptance standard; DIRECTIVE_053, `op-or-mission-selection`, DIRECTIVE_056, `canonical-source-discipline`, `version-freshness-check` by pointer | `onboard-external-agent-to-pack` (pack ingestion, not orientation); the runner's "orientation gate" (mission-bound, reads everything in full) |
| RC9 | `spk-start-here` by pointer, for operating the instrument | The session-presence block's "ALWAYS run dispatch … do NOT answer directly" (compulsory mediation, D2) |
| Wayfinder at `b11e4bd` | `AGENTS.md` as the model of binding by reference: short, pinned, and saying it is not an independent source of authority | — |
| Cloud Kitty and Lab standing orientation | Its content, as pointers | Its environment-specific facts, which stay in the environment |
