---
okf_version: "0.2"
title: "Common Ground catalogue: sources, discrepancies and exclusions"
description: Where the Common Ground research catalogue comes from, how its sources are cited, the discrepancies kept between them and what was left out. Research evidence, not guidance.
doc_status: draft
updated: 2026-12-21T00:00:00Z
type: Context
kind: Reference
tags: [research, common-ground, provenance, evidence, sources]
related:
  - research/common-ground
  - research/common-ground/evidence/excerpts
  - plans/research-programme
  - handbook/reasoning-and-evidence
  - operations/ways-of-working
audience:
  - profile: architect
    guidance_text: Where each entry's evidence comes from, which sources disagree, and what was left out of a public repository and why.
  - profile: software-engineer
    guidance_text: Whether an entry's evidence was seen first-hand, relayed or only reported, and where it comes from.
agent:
  priority: 0.2
---

# Common Ground catalogue: sources, discrepancies and exclusions

*Research catalogue, Operation Common Ground. Evidence and candidate
explanations, not architecture, not guidance and not a decision. See the
[catalogue hub](./README.md#standing) for how to read it.*

## The transfer archive

The catalogue rests on an export prepared by an adviser and supplied by the
Operator on 21 December 2026 for Operation Common Ground.

| | |
|---|---|
| Name | `OPERATION_COMMON_GROUND_RESEARCH_EXPORT_2026-12-21.zip` |
| SHA-256 | `119bc463b08d941378e92d44cf1d02f162a11908d94d7d89eab2ffe78c3c1d8b`, checked on receipt |
| Content | 208 files, about 11 MB: a pattern inventory, research questions, a coverage and discrepancy note, a list of external dependencies, a source index and a manifest; copies of the Common Ground register and its companion pages; library copies of debriefs, triage reports and handovers; copies of 23 Wayfinder pages; historical evidence; correspondence; diagrams |
| In this repository | **No.** It is not committed. It holds private links, personal material and internal correspondence that do not belong in a public repository, and its own README says it is to be kept out of agent instruction bundles. Selected passages are kept as [excerpts](./evidence/excerpts.md) |

The archive describes itself as observations, research hypotheses, proposed
remediations, historical decisions and editorial satire, to be used "as
evidence for consolidation and critique". It says current governance and
authority come from their ratified sources, not from it. The catalogue keeps
that reading.

The research programme cites an earlier archive of 8 December 2026, under
paths such as `sources/emerging-patterns-and-experiments.md`. The register
that archive held is the same record, continued, as
`sources/pages/common-ground.md` in this export.

## How sources are cited

- **Wayfinder pages first.** Where an entry's evidence is in a Wayfinder
  research body, the catalogue links to it and does not repeat it.
- **The archive by path and heading.** Otherwise an entry cites "transfer
  archive, `path` § heading", with the heading as written in the source, as
  the [research programme](../../plans/research-programme.md) does. The
  archive's own links to private stores are not reproduced.
- **Other repositories by name.** Issues and pull requests in Core, Charter,
  Events, Open Packs and Doc Kitty are named (for example Charter #824), as
  the source names them. The catalogue did not re-read them unless the entry
  says so.
- **The register is a dated log.** `sources/pages/common-ground.md` mixes
  reported observations, observations made by others and relayed,
  interpretations and the Operator's endorsements, day by day. An entry that
  cites it carries the standing the log gives, and says when an observation
  was reported rather than seen.

## Which sources, and how far they carry

| Source in the archive | What it is | How the catalogue uses it |
|---|---|---|
| `sources/pages/common-ground.md` | The Common Ground register, 7 to 21 December 2026 | The main record of the entries. A lead to the underlying artefacts, and the record of each entry's standing at source |
| `sources/pages/terminology.md` | Working distinctions | Terms are linked to the [glossary](../../context/glossary.md); where the register's 11 December summary of approved direction differs from what was later decided, the glossary prevails (see [discrepancies](#discrepancies-kept)) |
| `sources/pages/legacy-remediation.md` | Operation Legacy's running record | Leads for CG-PAT-001, CG-PAT-007 and the Late-watch discrepancy |
| `sources/library/` | Debriefs, triage reports, handovers, the original Canary report, integrity findings | Leads. Mostly not pushed anywhere public; "findings, not rulings" |
| `sources/research-2026-12-19/` | Session reports as received, including the relationship-cardinality report and the Second Nature arrangement | Leads; relayed |
| `sources/repository/` | Copies of 23 Wayfinder pages | Not cited. The Wayfinder page is cited instead (see [snapshots](#snapshots-of-wayfinder-pages)) |
| `sources/historical/` | Earlier evidence (First Light, Crime Scene, Cartography and others) | Already cited by the research programme; not re-cited here except where an entry needs it |
| `sources/correspondence/` | Checkpoints between advisers | Leads only, paraphrased |
| Editorial pages (Core Wars, an essay, an intellectual assessment of OCDD) | Editorial development and satire | Never evidence. The OCDD assessment's list of critiques is recorded as hypotheses ([CG-HYP-004](./experiments-and-hypotheses.md)), not as findings |

## Snapshots of Wayfinder pages

Of the archive's 23 copies of Wayfinder pages, 22 are byte-identical to
`main` at `41090ed` (checked before rebasing onto `690ba34`, which changed
none of the 22). The Keystone copy is older. Two library copies of the
Clockwork debriefs are older too. In each case `main` is newer:

| Page | What `main` adds |
|---|---|
| [Keystone dispositions](../keystone-dispositions-2026-12/README.md) | The Architect's rulings of 21 December on the gaps, and the narrowing of what ruling A decides |
| [Clockwork debrief](../operation-clockwork-2026-12/debrief.md) | The Operator's answers, and the later recovery of the original commission |
| [Clockwork archaeology debrief](../operation-clockwork-2026-12/archaeology-debrief.md) | The correction from "all are corrected" to about 95 per cent, with four misses of substance corrected |

The catalogue always cites the page on `main`.

## Discrepancies kept

Where sources disagree, both readings are kept with their standing. The
catalogue does not reconcile them. Where a Wayfinder record of authority has
since decided the point, the entry says so and the discrepancy is kept as
evidence.

- **Canary and Forward Bearings.** [Operation Canary](../operation-canary-2026-12.md)
  contradicts a claim in [Forward Bearings](../operation-forward-bearings-2026-12/README.md)
  about the mutation signal for storage paths. Forward Bearings does not say
  so. Charter #824 then adopted a necessity-focused survivor disposition.
  Adoption does not measure effectiveness.
- **Requirement kinds.** A later Operator comment on Charter #826 (superseding
  #164, no undeclared defaults) and the older issue body with Open Packs #443
  (base-four defaults, other sequencing) give different accounts. Both are
  kept as evidence of drift ([CG-MEC-011](./mechanisms-and-models.md#cg-mec-011-direction-propagation-and-semantic-drift-across-artefacts)).
  [Interpretation] The catalogue reads later records as narrowing the
  question, not settling which account is current. The
  [Architect's answers of 21 December, § 3](../../context/architect-answers-2026-12-21-keystone-reconciliation.md#3-charter-826-is-a-target-not-a-release-condition)
  settle only that #826 is "a target, not a condition" for 4.0.0. That an
  absent requirement kind means none is Charter's ADR-0092, as relayed
  ([Keystone § 14.6](../keystone-dispositions-2026-12/README.md#146-the-handovers-5-methodological-entanglement-and-adr-0092)).
  The divergence remains the evidence.
- **The Configurable Monolith.** The research establishes a fixed
  work-package lifecycle and duplicated edge semantics beside real but partial
  configured behaviour. The specimen of governance tests asserting
  byte-identical artefacts is reported by the Operator; its test path and
  revision were not located. It is not cited as fact
  ([CG-PAT-012](./patterns-and-anti-patterns.md)).
- **Relationship cardinality.** The Operator suspected an implementation
  convenience. The squad that investigated found the rule as then decided
  correctly applied. Both are kept. The Architect's D5 of 21 December has
  since retired the rule
  ([handover](../../context/architect-handover-2026-12-21-keystone-consolidated.md));
  the discrepancy is now historical.
- **False Dawn.** The investigator and its reviewers belonged to the workflow
  they examined, and pull-request bodies were unreadable for most of the
  sample. Later cases of situated judgement are counterexamples to a general
  failure claim; they too are observational.
- **The Doc Kitty closure tally.** The source reports 19 closures and lists 20
  identifiers. Unresolved.
- **Counts of different populations.** Bring Down the House's reduction of
  94,208 lines (all files under `src/`, against 77,975 non-blank Python
  lines), the removal lane's report of 275,716 gross and 270,857 net lines
  deleted across three commits, and Clear Bearings' issue counts (979 to 740)
  measure different things over different windows. They are not added or
  compared.
- **Two different 159s.** First Light's 159 artefacts placed in force by one
  traversal (one run, not reproduced) and a count of 159 prompt items in Bring
  Down the House are unrelated.
- **Two "three fidelities".** The register's artefact, semantic and
  expressive fidelity and the [failure-patterns handbook](../../handbook/failure-patterns.md#three-fidelities)'s
  historical, architectural and purpose fidelity are different triads.
- **Changes since the register.** The register records that the False Dawn
  report was not authorised for publication; it was contributed to Wayfinder
  on 18 December 2026 at the Architect's request
  ([False Dawn](../operation-false-dawn-2026-12/README.md)). The register
  corrects the operation name to "Paw and Claw"; Wayfinder's research body is
  [Operation Pawl and Claw](../pawl-and-claw-2026-12/README.md). Renaming is
  left to the Architect.
- **The register's summary of direction.** The register's table of approved
  direction of 11 December says a Work Package is the "smallest viable
  valuable increment". The [glossary](../../context/glossary.md) records the
  later decided wording, under which its size is not predefined. The register
  is cited only as history on such points.

## People and standing

The archive uses persona designations. The catalogue does not reproduce
them, and does not say which designation stands for which role. It names
persons by role, as Wayfinder does, with these phrases:

| Role phrase | Meaning |
|---|---|
| the Operator | The person who commissions and directs the work, who also holds the Architect role |
| [the Architect] | The same person, where a Wayfinder source record shows architectural direction |
| [the Architect's delegate] | An adviser acting for the Architect |
| the qualification function | The adviser that qualifies work before it is accepted |
| the coordinating agent | A session that commissions and coordinates others |
| an adviser | Any other adviser |

The archive's standing words ("ratified", "approved", "endorsed", "endorsed
for capture") are not Wayfinder's. The catalogue uses its own small set of
standings, given on the [hub](./README.md#how-to-read-an-entry), and links to
the decision record wherever an entry is binding elsewhere.

## Left out, and why

| Left out | Why |
|---|---|
| Private links, library and account identifiers, session identifiers | Private references |
| Names of people, an employer and its programme, personal projects and their paths | Privacy; the source itself asks for the employer's anonymity |
| Personal, experiential and health material, including an experiential comparison between people and agents | Not engineering knowledge, and private |
| How a hosting session handled credentials and fetches | About the session environment, not the product |
| Profanity | Paraphrased, never quoted or marked as removed |
| Satire and editorial drafts (Core Wars and its imagery, an essay, editorial plans) | Editorial, not evidence. Satirical coinages are never cited as evidence |
| Detail of integrity defects not yet fixed | Kept at the level of the mechanism |
| Operational material: the implementer runbook, dispatch queues, pull-request queues, issue-by-issue triage | Operational, not research. Triage reports are cited only as evidence about the backlog |
| Architectural direction in the Keystone and Clockwork handovers | Direction belongs in source records under [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md), not in a research catalogue. Both handovers are now source records: [20 December](../../context/architect-handover-2026-12-20-keystone-clockwork.md) and [21 December](../../context/architect-handover-2026-12-21-keystone-consolidated.md). The catalogue cites the second for its section 5 (candidate research on methodological entanglement), and for its D1, D5, D8, Q1 and Q5 where an entry records direction that bears on it; it does not restate that direction |
| Diagrams not drawn from a cited entry | No missing diagram was reconstructed |

## How the catalogue was made

- **Squad.** Four read-only lenses assessed the archive before any writing:
  coverage and overlap, terminology, evidence quality and publication
  safety, and an opposed lens on whether and where to publish. Each worked
  from an agent profile. All ran as subagents of one coordinating session on
  one model: structured self-checks, not independent review.
- **Drafting.** The entry pages were drafted from one specification, with
  each claim checked against the archive's source file, not its summaries.
- **Review.** An architectural review and an evidence-fidelity review, each
  by a separate subagent of the same session, with the same limit on
  independence. Their findings were applied to the draft; the review
  reports are summarised in the pull request that adds the catalogue, not
  committed.
- **Editorial pass.** A further subagent of the same session, working from
  Open Packs' `comms-cleo` writer profile and Wayfinder's writing rules,
  edited for readability, consistency and descriptive rather than
  instructive language. It changed no claim, standing, figure, quotation or
  citation.
- **Decisions taken by the Operator** for this work, first-hand in the
  authoring session on 21 December 2026 and kept in the
  [commission's source record](../../context/architect-commission-2026-12-21-common-ground.md):
  the register moves out of the research programme into this research body; sensitive material is excluded and
  persons anonymised; selected excerpts are committed; the Operator's
  publication review (the archive's own condition for public use) happens
  on the draft pull request.
- **Not done.** Nothing in the archive was reproduced or re-measured. Issues
  and pull requests in other repositories were not re-read unless an entry
  says so.
