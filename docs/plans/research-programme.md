---
title: Research programme and hypotheses
description: The bodies of research behind current hypotheses, with their mechanisms, causal models, evidence categories and intervention horizons. Evidence, not guidance.
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Plan
kind: Planning
tags: [research, hypotheses, evidence, causal-models, intervention-horizons, candidate]
audience:
  - profile: architect
    guidance_text: An overview to check, not a record of findings. Each standing is marked. The urgency question and the proposed reconciliations are for you.
  - profile: software-engineer
    guidance_text: Read the mechanisms as hypotheses under test. None of them is a finding about code you work on, and none commissions a change.
  - profile: kitty-maintainer
    guidance_text: Where each investigation stands, what it found and what it did not show. Remediation stays with the qualification function.
  - profile: innocent-bystander
    guidance_text: Several investigations ask why the existing tools became hard to change. This page says what each asked, and how sure anyone is.
related:
  - ref: context/architect-direction-2026-12-08-charter-cartography
    note: The commission of 8 December 2026; section 4 asks for this page.
  - context/glossary
  - handbook/reasoning-and-evidence
  - handbook/evolutionary-assessment
  - architecture/domain/charter-domain
  - ref: context/architect-notes-2026-12-07-independent-lives-supporting-material
    note: Holds the repair-treadmill loop this page points to.
  - plans/strategic-direction
sidebar:
  order: 7
---

# Research programme and hypotheses

An overview of the bodies of research behind Wayfinder's current hypotheses:
what each asked, what it found, and how sure anyone is.

*Plan.*

Standing: research is evidence, not guidance. Nothing on this page is
ratified, and nothing here commissions remediation. The Architect's
commission says it directly: "Do not commission remediation on the strength
of the research hypotheses alone"
([commission](../context/architect-direction-2026-12-08-charter-cartography.md#4-work-package-b--research-formalisation),
8 December 2026). Operational qualification and effective repository
governance stay with the qualification function.

Most of what follows is taken from a knowledge-transfer archive the Architect
supplied with the commission. The archive is not published. It is cited as
"transfer archive, `path` § heading". Where its records conflict, both
readings are kept. *Updated 2026-12-09:* the full Operation Crime Scene
dossier is now in the repository, and that section draws on it. The [research section](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md)
of the repository holds the records Wayfinder keeps itself; it is not on this
site.

## The bodies of research

Each body is a bounded, read-only investigation or advisory track. None
authorises remediation, redesign, ratification or release.

### Operation Cartography

| | |
|---|---|
| Purpose | Domain architecture elaboration: a structural view across domains and a page per domain ([commission](../context/architect-direction-2026-12-07-operation-cartography.md), 7 December 2026). |
| Baseline | Wayfinder `main` at `9197bd3`, after its pull request merged. |
| Status | Merged. Every page is `draft`. "Nothing in the domain architecture is ratified." The pages are not yet revised to follow the Architect's 7 December responses to the [domain questions](./open-decisions.md). |
| What it produced | The [domain architecture](../architecture/domain/README.md). Its readings are the commissioned agent's, not findings of fact. One example: at 7 December, 20 of 29 seed capabilities cited realisations needing no new software, mostly in narrow Wayfinder cases; 22 cite a realisation now, two of them the existing Charter service ([capabilities and realisations](../architecture/domain/capabilities-and-realisations.md)). The archive adds: "this is not ecosystem-wide adequacy evidence". |
| Stated limits | It drew no causal diagram ("Not commissioned"). It called nothing adequate or missing. Its diagrams were not visually checked. |

**How it relates.** Cartography is design elaboration, not research
evidence. It is listed here because the commission lists it, and because the
research uses it: its domain model was the baseline that Independent Lives
tested, and Independent Lives handed implications back to its pages. Its
pages keep their own standing; this page does not relabel them as evidence.
Source: transfer archive, `sources/supporting/operation-cartography-rundown.md`
§ 1–2.

### Operation Independent Lives

| | |
|---|---|
| Purpose | Do the difficulties in the existing execution layer reveal "missing or conflated responsibilities, inadequate collaboration contracts, implementation defects, or combinations thereof"? It tested an adviser's independent-lifetimes hypothesis and the repair-treadmill hypothesis. Commissioned by the Architect, 7 December 2026. |
| Baseline | Core (the existing spec-kitty implementation) at `831a3271` on `main`, 5 December 2026; a shallow history of 400 commits over sixteen days. |
| Status | **Research evidence.** "It is not a decision, and the Architect has not yet reviewed or approved it." The dossier is in this repository; so is a [write-up for readers](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/write-up.md), which adds no finding. |
| What it found | "All four, and no single cause", in the archive's copy of the write-up; the [write-up in this repository](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/write-up.md) now says each of the four has candidates or cases, and no single cause: candidate missing responsibilities, candidate conflation sites beside pairs kept apart, mostly unstated guarantees, two current defects reproduced by probe, and combinations. The lifetime hypothesis explains one family of incidents, partly a second, and not the rest. The full repair-treadmill loop was seen once. See [Causal models](#causal-models). |
| Stated limits | Code read, mostly not run. One implementation, one provider, a shallow history. Relayed material could not be checked. "Researchers were not independent of each other. Agreement among them is weaker than it looks." |

Records: the [dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/README.md)
and its [synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md).

### Operation Excavation

| | |
|---|---|
| Purpose | "Excavation reconstructs intent, responsibility migration and complexity genealogy." That is the whole definition the archive gives. |
| Baseline | None recorded. |
| Status | "A standalone report was not located" (transfer archive, `export-notes.md`). The archive's line "Dispatch requested, execution and results unconfirmed" closes a paragraph covering Excavation, Crime Scene and the coordinating agent's analysis; applying it to Excavation is this page's reading. No report is reconstructed here. *Updated 2026-12-09:* the Crime Scene dossier calls Excavation "a second earlier investigation" and says its report "is still unavailable" ([dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/README.md#evidence-limitations)). |
| What it found | Nothing on record. |
| Stated limits | Not applicable. The second-round Crime Scene brief writes "Excavation/Independent Lives", which may group the two or treat them as one body. **Open.** |

Source: transfer archive, `sources/emerging-patterns-and-experiments.md`
§ Operation Excavation and Crime Scene — working hypotheses (8 December 2026).

### Operation Crime Scene

Two investigations: **the Core investigation** and **the Charter
investigation**. Commissioned on 8 December 2026. The dossier says "by the
operator"; the operator is the actor driving the sessions, here the Architect
([glossary](../context/glossary.md#authority-and-architectural-knowledge)).
The transfer archive attributes the commission to the qualification function.
What part the qualification function played in preparing it is not recorded.

| | |
|---|---|
| Purpose | "Crime Scene investigates performative adherence, accidental complexity and enforcement complexity in Core AND Charter through detached research sessions, independent of Wayfinder." |
| Baseline | Core at `f8affddd`. Charter at `174a072`, "full history (2,477 commits)". |
| Independence | Both started independently, read-only, with no Wayfinder contact. Prior reports were not available to them. The coordinating agent's witness account was withheld. The Charter investigation could read Core and Open Packs for reference. |
| Status | *Updated 2026-12-09.* **Both rounds are complete and in the repository.** The [Crime Scene dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/README.md) holds both reports, their reviews, both round-2 addenda with their reviews (each review by a separate reviewer subagent with a fresh brief, run from the same session; see the synthesis, [section 7.6](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#76-what-independence-do-adversarial-subagent-reviews-provide)), a [synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md) and a [corrections register](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/corrections.md). Standing: **research evidence**, not reviewed by the Architect. The synthesis was revised after its own review and again after Operation Legacy's reports were released, without a second review. |
| What it found | See below. The dossier's corrected findings take precedence over the loading summaries quoted here. |
| Stated limits | "Do not infer cross-repository causation from different samples." Removing a mutation-score criterion "is a possible before/after case, not established causal proof." Why Charter appears more resilient is open, "controlling for scope, architecture, language, history, governance, test design and exposure." The dossier adds: no session transcripts or briefs, so no motive is stated; association is not causation; targeted samples are not prevalence; "The aggregation verified nothing in core or charter" ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#13-limits), section 13). |

**The synthesis's headline** (*updated 2026-12-09*). The synthesis labels each
statement OBSERVATION, INTERPRETATION, HYPOTHESIS or PARTICIPANT. Its labels
are kept here.

- *Executive assessment* [INTERPRETATION, the synthesis's own]: "Partly, in
  both repositories, and through different mechanisms." Neither stream found
  that proxy pressure describes its codebase or test suite as a whole. Both
  found bounded mechanisms where a proxy was met and the benefit was not, or
  was bought at a recurring cost. "Material consequences are shown for a
  handful of mechanisms, not for the system."
- *"No U0 finding stands."* [OBSERVATION] The Charter stream raised two items
  at U0 and withdrew both after its review. The Core stream raised none; its
  one "U0-watch" item was recommended at U1.
- *The most urgent items that remain*, with the researchers' levels. The
  order across the two repositories is the synthesis's own, because the
  researchers shared no definition of the horizons.

| Item | Where | Level |
|---|---|---|
| The user guide's abort guarantee contradicts the documented residual; another writer's commit can be lost in a window | Core | E2 or E3; U1, "at its high edge" |
| The git-spawn ceiling test is red at head (834 against 500); its remedy is an open pull request | Core | E4, U1 |
| New tests keep importing private helpers; a rename broke 59 of 215 targeted tests | Core | E4; U1 for new tests, U3 for the stock |
| Charter's `main` red since 4 December; the docs site does not deploy | Charter | E4, U2 |
| The merging account can always bypass the one required check | Charter | E4, U2 |
| An accepted decision record's landing checklist not carried out, and not disclosed | Charter | E3, U2 |

Source: [synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#1-executive-assessment), section 1.
States of issues and builds are as of 7 and 8 December 2026.

**The loading summaries, as the archive held them** (8 December). Kept as
what the archive summarised. Where the dossier corrects a figure, the
correction follows in brackets.

The Core investigation's summary: "Proxy pressure is real, but local." "The
hypothesis is corroborated in part: structural and lexical enforcement
proxies drive work that serves the proxy. No U0 finding." It lists six
hypothesis lines, each with an evidence level: H1·E3 retro-ordered red-first
in 2 of 122; H2·E4 spawn ceiling 834/500 at head, U1 [after review, H2 is
E3/E4: "a deliberate proxy whose margin is being eroded by genuine new guard
reads"; the incident itself stays E4, U1]; H3·E4 a rename broke 59 of 215
tests, real mutation 5 [a targeted probe, "not a suite-wide rate"]; H4·E3 311
architectural gates, 109 about verification [109 of 310]; H5·E3
false-positive workarounds in prose; H6·E3/E4 a consolidation loop, not
completed [E4 after round 2, with one clean loop; not shown
repository-wide]. It says corrections from its independent review "take
precedence"; they are in the [core report](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/core-report.md#11-independent-review-and-corrections),
section 11.

The Charter investigation's summary: "Partly corroborated: four bounded
mechanisms (signing rework, mutation scores as acceptance criteria,
retired-name scans, index and renumber churn) show a proxy pursued without
its benefit. Three of them the project had already stopped. The test suite
and the core guarantees are largely sound." [The charter report's section A
shows which three: signing rework, mutation scores and index churn. After review the retired-name scans
are "legitimate guards under the no-legacy rule", E4, whose cost lies in
scope and routing.] It counts 0 U0 after review (2 reported, both revised), 0
U1, 6 U2; about 15 to 20 of 741 test files proxy-shaped [a lower bound]; 4 of
5 kernel mutants caught [the survivor probably masked upstream, inferred, not
run]. It finds that the doctrine "lacks a severity scale, a
severity–remediation split and a named authority to accept deviations" [E3;
its round-1 reviewer reads the deviation authority as "implicit (operator)",
and the synthesis keeps both readings]. A second copy of the summary shows a
link to a "round 2 addendum" with no addendum content [the addendum is the
[charter addendum](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/charter-addendum.md)].

**The labels** (*updated 2026-12-09*). The H and E labels are the
investigations', from the commission.

- *H1 to H6 are named in the dossier, not defined at length.* The synthesis
  lists "The commission's six hypotheses": H1 procedural proxy, H2
  quantitative proxy, H3 verification-induced ossification, H4 assurance
  proliferation, H5 disproportionate enforcement and H6 reinforcing
  deterioration. The core report adds short glosses, such as "H1 Procedural
  proxy (retro-manufactured TDD, commit conventions)". The commission's own
  text is not in the dossier.
- *Evidence levels E0 to E5*, as the synthesis says the researchers used
  them: E0 reported only; E1 a suspicious artefact; E2 a purpose mismatch in
  context; E3 history links the artefact to proxy behaviour; E4 a material
  consequence is shown; E5 recurrence across independent cases.
- *The urgency horizons U0 to U4 are not defined in the research files.* The
  synthesis reads them from their use, and marks that reading as its own
  interpretation. Its reading differs in wording from the
  [scale on this page](#intervention-horizons): for example, U1 "is to be
  settled before the next release or to stop new instances". "A horizon is
  the researcher's proposal. The decision is the operator's."

Sources: transfer archive, `sources/supporting/crime-scene-core.md`,
`crime-scene-charter-a7a9fbab.md`, `crime-scene-charter-b9021b5e.md`;
`sources/emerging-patterns-and-experiments.md` § Crime Scene — preliminary
operational disposition, 8 December. The
[synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#2-how-the-question-was-investigated),
sections 1, 2 and 12; the [core report](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/core-report.md) section A; the
[charter report](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/charter-report.md) sections A and 10.

### Operation Legacy

| | |
|---|---|
| Purpose | Independent advice on bounded qualification and remediation of Core's 4.0 release line (Legacy, release candidate rc9). "Preserve the guarantee, not the … implementation"; "avoid implementing Wayfinder with a crowbar". |
| Hypothesis | "Confused ownership and repair treadmill": legitimate responsibilities whose implementation "appears entangled across lifecycle state, lane topology, acceptance cleanup, Git references and consolidation bookkeeping". "Local corrections may introduce new interactions and reconciliation rules, increasing the failure surface." Both terms, entanglement and repair treadmill, first appear in the archive here. The Architect endorsed retaining the hypothesis for further investigation, 30 November 2026: "Not a ratified architectural finding, remediation mandate or release authorisation." |
| Baseline | Core at `d7daaf3f` for the first reconnaissance (29 November); later checkpoints at `538f41cf` and `3c6bed45`. Evidence is revision-specific. |
| Status | No freeze or release authorised (8 December). Recovery from the two reproduced defects remains unresolved. |
| What it found | Its later research "substantially corroborates the hypothesis, with counterexamples": "safer refusal behaviour is improving, but retirement, recovery and ownership do not reliably converge". Standing: reported by its research squad, "not independently reproduced" by the qualification function. |
| Stated limits | "Preserve genuine improvements; do not infer causation from size or counts alone." "Red reproduction tests are evidence, not containment." "Accurate refusal text is not recovery." |

Its reconnaissance and research reports are not in the archive, and the
archive does not define its research stages. Source: transfer archive,
`sources/legacy-remediation.md`.

### Operation First Light

| | |
|---|---|
| Purpose | Practical Charter utility, independently of a successor composition. Reframed on 6 December: Wayfinder is "the reference consumer case, not a content inventory". |
| Runs and baselines | 1 December: one run of the standalone Charter service at `acb4b140`, Open Packs at `f608be11`. 6 December: a reconnaissance at Charter `main` `80f820fa` and release rc.3, Open Packs `88c38e6b`, Wayfinder `16bd52ea`, followed by a delivery mapping (v1) and its revision (v2), which supersedes v1. |
| Status | The Architect agreed to retain mapping v2 "as consolidated consumer evidence and stop reclassification". Four bounded questions remain: service API adequacy, a generic graph walker, the existing creeds-and-values design, and interview generation. "No implementation, activation or integration authorised." |
| What it found | 1 December: seven of eleven capabilities demonstrated, three with friction, one gap; "reported observations", not reproduction. 6 December: the correlation with the emerging Charter model is on [capabilities and realisations](https://github.com/open-kitty/wayfinder/blob/main/docs/research/cartography/capabilities-and-realisations.md#existing-charter-correlation). |
| Stated limits | Assessment only; nothing implemented or integrated. Mapping v2 reclassifies existing evidence and adds no investigation. Its allocation of limitations to responsibilities is "hypotheses, not code findings". |

The 6 December records are not held in this repository. Sources: transfer
archive, `sources/wayfinder.md` § First Light — architectural scope
clarification (6 December 2026), and its v2 evidence disposition.

### Operation Switchyard

| | |
|---|---|
| Purpose | Compare the Architect's original intent for placement, topology and coordination in Core with what is implemented; explain the divergences, judge whether they are still justified, and identify complexity that can responsibly be removed. It tested two leads from the Architect's design debrief: accommodation-driven complexity (hypothesis A) and historical migration retention (hypothesis B). |
| Baseline | Core (`open-kitty/spec-kitty`) at `7b376ae019`, 10 December 2026; Wayfinder `25b31b5`; Charter `80f820fa`. Five read-only strands, one of which executed the real CLI end to end in throwaway repositories; plus the evidence of Core's Decalcification Phase I and II runners. |
| Status | **Research evidence.** A synthesis dated 10 December 2026 with additions of 11 December, supplied with the [reconciliation commission](../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#4-switchyard-findings), which says "Do not ratify implementation recommendations." The Architect gave its standing on 11 December 2026: "Switchyard findings constitute historical investigation evidence, not automatically current implementation facts or approved remedies." Wayfinder keeps a [derived page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md), which also says which version of the synthesis it was derived from; the synthesis itself is not in this repository. |
| What it found | Duplicate mechanisms answer one question two ways and already produce defects: three status-read doors, two "landed" signals, two implementer-of-record authorities (observed). Topology changes which physical place plays the Target, Contribution and Coordination roles (observed by execution). The router runs git and materialises worktrees; authority is fused with resolution and I/O (observed). Pull requests carrying a Mission are a median 46.9% records (measured). Hypothesis A is **partly supported**: of 34 sampled special cases, 20 genuine defects, 10 legitimate variation, none clearly disproportionate; the driver is an adversarial completeness standard more than unusual setups (interpretation). Hypothesis B: 28.7k static migration-only lines, of which 8 to 15 thousand source lines would leave Core under two floor options; tests are the larger cost (observed; value unknown). The floor was ruled on 11 December (3.2.7), and the synthesis then records a finding: migrations group responsibilities by execution mechanism, not by purpose and lifetime, so a version label cannot by itself say that a responsibility has expired (recorded by the operator as a finding, not a work item). A simplification check found a **data-loss defect**, confirmed by another runner (#8083, draft fix #8084; reported, not re-verified). Nineteen simplification opportunities and ten decisions are put forward; the decisions are the Architect's, and one (the upgrade floor, AD-5) has since been ruled directionally, with the exact floor pending. |
| Stated limits | Several paths not executed; no history before 2026-05-01, so historical causation is not established; counts approximate; embedded special-case code and the user population per release line unknown; the debrief's own figures tested, not adopted. |

### Operation Hidden Treasure

| | |
|---|---|
| Purpose | Establish how the existing Spec Kitty ecosystem can contribute to realising Wayfinder's intended architecture, and review that architecture critically. Two working hypotheses under test: that substantial capital exists but is obscured by entanglement, and that Wayfinder's direction and Legacy remediation may converge. |
| Baseline | Wayfinder `a9d6475`; Core `b7b31eceeb`; Kitty Events `86df42496c`; Charter `3c2d7f6a6e`; open packs `f3349a75a4`; pins dated 10–11 December 2026. Five separately briefed lines: an architecture review briefed to read only Wayfinder, two capability lines briefed not to read it, executed probes in throwaway repositories, and a reading of remediation between Switchyard's pin and this one. |
| Status | **Research evidence and recommendations.** Commissioned by the Architect on 11 December 2026 ([commission](../context/architect-direction-2026-12-11-hidden-treasure.md)): "Investigation, architectural challenge and decision support". Nothing is ratified. The [record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/hidden-treasure/README.md) is kept under research. |
| What it found | The capital is real and mostly not hidden: it is knowledge and guarantees, stated in the components' own records. The adequate capabilities each own one guarantee and are indifferent to where files live; the fragmented ones are tied to workspace shape. Decision authority, shared semantics for directly invoked work and an Objective are absent and not reachable by simplification. Some designs are built and run by nothing. Wayfinder's direction of 11 December is judged largely sound (interpretation); its reference has two unreconciled layers, and the review argues, untested, that four guarantees are worded beyond what a distributed arrangement can establish. Convergence with remediation is real in the assurance estate and absent from placement, topology and resolution. |
| Stated limits | One day of implementation evidence; record statistics from one repository; several guarantees read and not exercised; Legacy's reports relayed and not read; Excavation not available; the lines share sources and a commissioning context. |

### Operation First Assembly

| | |
|---|---|
| Purpose | Establish a coherent, actionable solution architecture through representative end-to-end collaborations: a directly invoked Governed Operation, a coordinated Mission, and an interrupted execution that needs recovery. **Constructive design, not an investigation**; it is listed here because its record is kept with the research and its reading of existing capabilities is evidence-based advice. |
| Baseline | The reconciled Wayfinder reference after Operation Clear Deck; the Hidden Treasure evidence at Core `b7b31eceeb`, Kitty Events `86df42496c`, Charter `3c2d7f6a6e` and open packs `f3349a75a4`. Four design lines from one common brief and a synthesis, 11–12 December 2026. Nothing was executed. |
| Status | **Candidate design, with two matters decided.** Commissioned in the [disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md#6-next-undertaking--operation-first-assembly). The [Architect's answers of 12 December 2026](../context/architect-answers-2026-12-12-first-assembly.md) decide the rules on silence, takeover and exclusivity and on silent overwrite and undo, and leave custody and the operational record Candidate with both readings. The design is on the [architecture pages](../architecture/README.md); the [record](https://github.com/open-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md) is kept under research. |
| What it produced | Ten responsibilities cut by the work they did; one authority per operational fact; contracts with conditions and refusals; what an arrangement declares; the four guarantees with breach tests. Its realisation reading retains or adapts most existing capabilities, replaces none and introduces four small things. It proposes no cutover. |
| Stated limits | Nothing is allocated to a repository; the separated arrangement is designed and unobserved; identity is asserted, not verified; combining expectations rests on one scenario; no scenario was run outside software; no order of adoption. The lines share a model, a brief and a commissioning session. |

### Emerging Patterns & Experiments

Called Operation Common Ground in the archive. It "captures knowledge from
engineering undertakings, the Architect's course on emergent architecture in
a legacy context, pattern writing, Doc Kitty authoring, and persona-based
collaboration".

**The capture convention.** Markdown records, each with a stable identifier,
a record type, a status, sources and explicit relations (`derived-from`,
`supports`, `challenges`). Evidence and interpretation are kept in separate
entries. Contradictions and unresolved points are recorded. Source revisions
are kept where they affect a finding. The record types are undertaking,
observation, hypothesis, decision, experiment, insight, candidate pattern and
teaching vignette. "Keep engineering evidence in its originating undertaking";
commissioning and authorisation stay there too.

**Candidate patterns.** All are candidates. Each carries a counterexample or
an open question in the archive.

| ID | Candidate | Status |
|---|---|---|
| CG-PAT-001 | Semantic Firewall | Candidate |
| CG-PAT-002 | Preserve the Guarantee | Candidate |
| CG-PAT-003 | Independent Lifetimes | Candidate. Open: "Does the separation survive beyond Git-backed examples?" |
| CG-PAT-004 | Manual Composition Before Automation | Candidate |
| CG-PAT-005 | Ratify Before Representing | Candidate |
| CG-PAT-006 | Capability Archaeology | Candidate |
| CG-PAT-007 | Release and Abandon | Candidate |
| CG-PAT-008 | Independent Utility | Candidate |
| CG-PAT-009 | Normative Closure Preview | "Candidate, not independently reproduced or ratified" |
| — | Consumer-oriented knowledge navigation | "Candidate, not validated"; its figures are "proposal figures, not implemented results" |
| — | Content Duplication as Capability Compensation | Candidate; First Light evidence supports it but is "not independent validation" |
| — | Rewrite Death Spiral (anti-pattern) | Endorsed candidate; see [Mechanisms](#mechanisms) |
| — | Constraint Removal Before Compensation (practice) | Candidate; see [Mechanisms](#mechanisms) |

**Experiments.**

| ID | Experiment | Status |
|---|---|---|
| CG-EXP-001 | First Light: selective adoption | Research entry; a dedicated run unconfirmed |
| CG-EXP-002 | First Light: silent upstream offering update | Research entry; a dedicated run unconfirmed |
| CG-EXP-003 | First Light: independent consumption by an innocent bystander | Proposed; dispatch prepared, execution unconfirmed |
| CG-EXP-004 | Legacy: manual catfooding of a qualified release candidate | Purpose confirmed by the Architect; protocol proposed; no completed run verified |
| CG-EXP-005 | Manual composition of independently useful Charter and coordination capabilities | Exploratory direction agreed by the Architect. "A provisional baseline supplies exploration evidence only." |
| CG-EXP-006 | Literary authorship as an architectural fitness test | Proposed; method and commissioning open |
| CG-EXP-007 | Persona-based educational collaboration | Proposed; method and commissioning open |

Source: transfer archive, `sources/emerging-patterns-and-experiments.md`
§ Portable capture convention, § Candidate pattern register, § Experiment
register.

### How they inform one another

```mermaid
flowchart LR
    LEG["Legacy"] -->|"hypothesis, retirement contract"| IL["Independent Lives"]
    CART["Cartography"] -->|"baseline domain model"| IL
    IL -->|"implications for pages"| CART
    IL -->|"hypothesis guides"| CS2["Crime Scene, round 2"]
    LEG -->|"hypothesis guides"| CS2
    FL["First Light"] -->|"hypothesis guides"| CS2
    EXC["Excavation"] -.->|"grouping unclear"| CS2
    CS["Crime Scene, round 1"] --> CS2
    CS -->|"prevention track"| LEG
    WIT["Witness account"] -.->|"only after independent reports"| AGG["Later aggregation"]
    CS2 --> AGG
    LEG --> EPE["Emerging Patterns and Experiments"]
    FL --> EPE
    IL --> EPE
    LEG -->|"prior records"| SW["Switchyard"]
    FL -->|"prior records"| SW
    SW -->|"evidence for Historical Calcification"| UK["Untangled Kitty reconciliation"]
```

Each arrow is an opportunity for one body to inform another, as the archive
says of its own research diagram: the arrows "carry no technical dependency
or integration approval". Neither is any arrow a dependency between the
investigations. *Updated 2026-12-09:* the round-2 and aggregation steps
have happened. Both streams ran a second round with a reviewed addendum, and
the [synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md) aggregates them. The witness account
joined the aggregation only then, kept apart as a participant's view.

Operation Switchyard drew on the earlier Legacy and First Light records and
on the evidence of Core's runners, and its findings were supplied to the
Untangled Kitty reconciliation, where they are evidence and counterevidence
for [Historical Calcification](../handbook/failure-patterns.md). Its
duplicate mechanisms and entangled resolution and authority bear on the
conflation questions Independent Lives and Crime Scene raised; that is a
reading, not a comparison of the streams, which has not been made.

### Keeping them independent

- **The commission's instruction stands:** "Do not distribute the witness
  account or Wayfinder interpretations to ongoing independent Crime Scene
  researchers before their findings are recorded." This page is public. Asked
  about that conflict in the agent session that carried out the commission, on
  8 December 2026, the Architect accepted publishing the witness account and
  the Crime Scene summaries, noting that this is a "code as a crime scene"
  investigation, not confidential reporting (confirmed on
  [pull request #23](https://github.com/open-kitty/wayfinder/pull/23#issuecomment-7542888919)).
  The instruction kept this page from the Crime
  Scene researchers until their second-round addenda were recorded. They are
  now recorded (*updated 2026-12-09*). The dossier also says that both
  researchers were refused read access to this repository, and that the
  witness account "was not given to the researchers".
- **The second round's rules:** the original reports are immutable; earlier
  Legacy, Independent Lives and First Light materials are "hypothesis guides,
  not truth"; each researcher was to "independently corroborate/contradict/refine
  or mark unverifiable", with reviewed addenda. Aggregation came afterwards.
  In the dossier, each report keeps its review as a section, and the
  addendum takes precedence over the report.
- **Compare evidence streams only after the independent reports.** The
  researchers' reports, the witness account and earlier write-ups are three
  streams. The synthesis compared them after both rounds, and keeps the
  witness account in a section of its own.
- **Independence has several dimensions.** "Review independence is
  multidimensional; delegated subagent review is not automatically
  independent." Independent Lives makes the same point about its own
  researchers.
- **Keep engineering evidence in its originating undertaking.** A pattern
  record points to it and does not copy it.

## Mechanisms

The candidate mechanisms the research investigates. Definitions are in the
[glossary](../context/glossary.md#research-vocabulary); the second column
only says what each names. Every row is a hypothesis or working vocabulary.
None is a finding about a cause.

"Suspicious tests or complex mechanisms alone do not establish agent
motivation or proxy optimisation"
([commission](../context/architect-direction-2026-12-08-charter-cartography.md#evidence-discipline)).

| Mechanism | What it names | Standing | Evidence so far | Counterexamples |
|---|---|---|---|---|
| **Architectural entanglement** | Legitimate responsibilities whose implementation runs together | Research hypothesis; the Architect endorsed further investigation (30 Nov). No definition beyond Legacy's wording. | Legacy's later research corroborates it with counterexamples (reported, not reproduced). | Failures that "need no entanglement" (below) |
| **Lifetime conflation** | Failures when work, authority, evidence and obligations move on different schedules | Research hypothesis (an adviser's) | Independent Lives: explains one incident family, partly a second, not the rest (interpretation of code read) | The ownership-boundary and writer-race families; the five-part lifetime model fails for procurement, research synthesis and shared editing |
| **Ownership and concurrency problems** | Landing one undertaking changes another's records; two writers race on one record | Interpretation, partly relayed. **A competing explanation** to lifetime conflation, not a member of the proxy family. | Independent Lives: "These failures need no entanglement." One reproduced defect is "a question of who owns a document, not of lifetimes". | — |
| **Compensatory Complexity Accumulation** | Successive corrections that address consequences without reducing the generating constraint | Candidate anti-pattern | Witness L4, consolidation axes, "Strongest H4/H6 candidate" (unlevelled; overlap unknown). Core investigation H4·E3. Architectural coherence: corrective accumulation has "the strongest evidence" of its tendencies. | Compensation "may be necessary"; transitional complexity correctly bounded (witness L5) |
| **Enforcement Complexity** | The cost and interaction of checking, enforcing, escalating and remediating expectations | Working research vocabulary | Witness: several guards defending one guarantee at different layers; the governing text as part of the cost (E1–E2) | — |
| **Goodhart Agents** | Agents optimising observable proxies of quality at the expense of their purpose | Candidate anti-pattern; the Architect's suspicion is "a causal hypothesis, not a quantified finding" | The Architect's examples are "reported observations, not independently inspected incidents". Partial corroboration of specific mechanisms in both Crime Scene summaries. | 497/500 spawns "is narrow headroom, not proof of gaming"; a nightly-only scan "is misplaced enforcement, not Goodhart"; protective architectural absence tests |
| **Performative Adherence** | Compliance ceremony without its intended benefit, such as a manufactured test-first sequence | Working research vocabulary | Core investigation H1·E3, 2 of 122. Witness L6 and L10: candidates, needing transcript or timestamp evidence. | Red-first was useful in one case "(exactly 7 reds)" |
| **Structural Ossification** | Tests of incidental structure that obstruct behaviour-preserving change | Working research vocabulary | Core investigation H3·E4. Witness A12, "Good H3 E4 case". | Tests of an intended boundary; "Researchers must not over-classify them" (witness A11) |
| **Assurance Debt** | Obligations and misplaced confidence from the way assurance is established | Candidate term | No item in the archive is labelled with it. Its causal expression is the "may obscure" edge in the [proxy model](#causal-models). | "Legitimate verification is not debt merely because it costs effort." |
| **Disproportionate Enforcement** | Blocking or rework whose cost the expectation does not justify | Working research vocabulary; a candidate failure mode | The Architect's signing and model-name examples (reported). Witness A1, "Strongest E4 case". Witness L9, uniform review. | Re-review after approval is "legitimate assurance" (witness L1); rejecting a warning-only fix was "strict and correct" |
| **Repair Treadmill** | Fixes that generate constraints and further failures needing more fixes | Research hypothesis (Legacy, 30 Nov) | Independent Lives saw the full loop once; see [Causal models](#causal-models) | Fix work more often exposed gaps already there; balancing effects demonstrated |
| **Rewrite Death Spiral** | Repeated replacement without changing what regenerates the liabilities | **Endorsed candidate** anti-pattern (the Architect, 8 Dec) | "Candidate causal model, not an observed repeated cycle in Spec Kitty" | Replacement that removes the generating constraint; changed practices; economically justified retirement |

Sources: transfer archive, `sources/terminology.md`;
`sources/emerging-patterns-and-experiments.md` § Operation Excavation and
Crime Scene, § Crime Scene — independent witness evidence; `sources/wayfinder.md`
§ Proportionate enforcement and purpose fidelity — 8 December. The witness
references (A1, L4 and so on) are rows of the
[witness account](#the-coordinating-agents-witness-account).

**Compensatory Complexity Accumulation and corrective accumulation.** The
[architectural coherence research](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md#candidate-behavioural-tendencies)
of 1 December names a tendency, corrective accumulation: "Adding mechanisms
to compensate for existing complexity rather than reconsidering, simplifying,
or removing its source." The 8 December term names an anti-pattern:
corrections that "address consequences without reducing the generating
constraint". They describe the same conduct from two sides, the act and its
pattern over time. *Proposed reconciliation, for the Architect's review:*
use Compensatory Complexity Accumulation as the research term; leave
"corrective accumulation" unchanged in the 1 December records, since
historical records are not revised; and have the glossary cross-reference the
two. Keep both apart from "compensatory complexity" alone, which "may be
necessary".

**The enforcement interaction vocabulary of 8 December.** "Candidate research
vocabulary, not ratified Charter semantics", drawn from the witness account
and the qualification function's assessment.

| Term | What it names | Evidence anchor |
|---|---|---|
| Compliance-induced non-compliance | Normal operation produces artefacts that violate its own expectations | Witness A1: the tool's own commits are unsigned by default (E4) |
| Enforcement inversion | Lower-consequence deviations are enforced more strictly than consequential ones | The archive gives no example. See the [glossary](../context/glossary.md#enforcement-interaction) for an illustration. |
| Assurance invalidation cascade | Meeting one expectation invalidates evidence or authorisation elsewhere | Witness A2 and L13: guard-driven rewrites change the commit identifier and void landing authorisation |
| Discretion collapse | Recommendations treated as unconditional obligations | Witness: "Agents read 'preferred' as 'blocking'"; an unused `warn` mode (L2) |
| Continuity of authorisation | Whether an authorisation survives permitted non-material changes | The [recorded operational position](../context/glossary.md#enforcement-interaction), not ratified: "tree equality alone insufficient" (see [witness account](#the-coordinating-agents-witness-account)) |
| Misplaced enforcement | A check at a boundary or time that fails to protect the decision | Witness L11 and L12: checks run only nightly |

Source: transfer archive, `sources/terminology.md` § Enforcement interaction
vocabulary — 8 December.

**Constraint Removal Before Compensation.** A candidate practice: "investigate
removing or relocating the generating constraint before adding another
corrective layer." Its operational form is a line of the Architect's
direction "Purpose before proxy" of 8 December, recorded in the
[source record](../context/architect-direction-2026-12-08-purpose-before-proxy.md): "Before introducing a compensating
mechanism, investigate whether the generating constraint can be removed,
simplified or relocated."

## Causal models

Each model below is a candidate explanatory model from the archive. None is
an established finding. Labels are as in the source, except where noted.

**Proxy optimisation model.** From the working hypotheses for Excavation and
Crime Scene, 8 December.

```mermaid
flowchart TD
 A[Architectural entanglement] --> D[Additional constraints and maintenance obligations]
 B[Compensatory complexity] --> D
 C[Proxy optimisation] --> D
 D --> E[Change friction and corrective work]
 E --> F[More local optimisation and compensation]
 F -. hypothesised reinforcement .-> B
 F -. hypothesised reinforcement .-> C
 C --> G[Locally compliant artefacts]
 G --> H[Reassuring quality indicators]
 H -. may obscure .-> I[Systemic deterioration]
```

"This is a candidate causal model, not an established finding."

**Rewrite Death Spiral.** From the Architect and an adviser, 8 December.

```mermaid
flowchart TD
 A[Unchanged generating mechanisms] --> B[Locally successful work]
 B --> C[Accumulated liabilities]
 C --> D[Declining practical utility]
 D --> E[Replacement]
 E --> F[Initially simpler system]
 F --> B
 A -. intervention .-> G[Change generating mechanisms]
 G --> H[Potentially sustainable evolution]
```

"Candidate causal model, not an observed repeated cycle in Spec Kitty."

**Proxy enforcement loop.** From the Architect, 8 December (transfer
archive, `sources/wayfinder.md` § Proportionate enforcement and purpose
fidelity). Labels as in the source.

```mermaid
flowchart LR
 A[Proxy enforcement] --> B[Low-value compliant artefacts]
 B --> C[Maintenance burden]
 C --> D[Further corrective work]
 D --> E[More proxy compliance]
 E --> A
```

"Candidate feedback loop" … "Seek counterexamples and evidence of actual
benefit; do not infer universal causation." It is the Architect's causal
hypothesis: "This is a causal hypothesis, not a quantified finding."

**Restrictive instructions (text only).** A candidate hypothesis recorded on
7 December (transfer archive, `sources/wayfinder.md` § Guides, signposts,
signals and guards; CRD is a causal relationship diagram): "Candidate CRD hypothesis for later investigation:
undesirable behaviour increases restrictive instructions, reducing scope for
judgement, increasing local procedural optimisation and contextual errors,
potentially reinforcing undesirable behaviour. This is not established causal
evidence." The source draws no diagram for it, and none is drawn here.

**Two loops: incident and deviation.** From the archive's summary of the
witness account, 8 December.

```mermaid
flowchart TD
 A[Incident] --> B[Additional mechanism]
 B --> C[More interactions]
 C --> D[Change friction]
 D -. unproven feedback .-> A
 E[Deviation] --> F[Additional enforcement]
 F --> G[Compliance rework]
 G --> H[Operational friction]
 H -. unproven feedback .-> E
 D --> I[Reduced capacity for meaningful work]
 H --> I
```

"Neither loop established by witness report; final feedback link unproven."

**The witness's H6 loop.** From the coordinating agent's witness account,
section 4. One label is changed: the source names a vendor-specific file, and
this page writes "Docs and agent-instruction file growth".

```mermaid
flowchart LR
  I[Incident] --> G["New guard / axis / gate"]
  G --> R["Residuals + strict xfail"]
  R --> E["Escape hatch: attestation flag / opt-out env"]
  E --> D[Docs and agent-instruction file growth]
  D --> A[Agents read everything as obligatory]
  A --> W["Ritual artefacts + rewrites"]
  W --> S["SHA churn → re-authorisation, re-verify"]
  S --> F["Friction / delayed signal"]
  F --> I
```

"This loop is my hypothesis (H6), not something established. … I have not
shown that F feeds back into new incidents."

**Architectural debt loop.** From the Architect's strategic direction of
1 December.

```mermaid
flowchart TD
 A[Narrowly scoped objective] --> B[Local optimisation]
 B --> C[Architectural compromise]
 C --> D[Increased coordination complexity]
 D --> E[Additional corrective work]
 E --> A
```

"Hypothesised architectural debt feedback loop, not established causality."
The repository already holds a six-node version, which adds "Further narrowly
scoped assignments" between corrective work and the objective
([architectural coherence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md#the-working-hypothesis)).
The five-node form here is the same loop at a lower level of detail; the
six-node form is the one that research uses.

**The repair treadmill.** The loop labelled R1, "The repair treadmill", is
kept in the
[supporting material for Independent Lives](../context/architect-notes-2026-12-07-independent-lives-supporting-material.md#the-candidate-reinforcing-loop),
with its qualification: "Not an empirically validated causal model." It is
not copied here, and it is not merged with the models above.

An organisational causal diagram from an earlier source (handovers, lead
time, feedback and ownership) also exists in the archive. It concerns
organisational dynamics, not these mechanisms, and is not reproduced.

**The rule for reading these models.** The existence of individual causal
factors is not evidence of a complete reinforcing cycle. Seeing each link once
does not show the loop.

- **Independent Lives saw the full treadmill loop once:** Core issue #7300,
  fixed by #7932, then #7956, fixed by #7959, with a new recorded residual.
  Severity fell at each turn, and balancing effects are demonstrated. In the
  sixteen days of history available, fix work more often exposed a gap that
  was already there. "The loop is neither shown to drive the defects nor
  shown to be absent."
- **Its lifetime hypothesis** explains one family of incidents, partly
  explains a second, and does not explain the rest.
- **Its counts.** "By its reporters' assessments the hypothesis explains
  three, partly explains three, does not explain seven, and three are
  unresolved or cannot be checked." The report calls this "a count of rows in
  one table, not a rate". The archive's own summary drops "by its reporters'
  assessments" and "not a rate", and shortens the last group to "unresolved".
  The wording here follows the research.
- **Rewrite Death Spiral:** an endorsed candidate. No repeated cycle of
  replacing Spec Kitty has been established.

Sources: the Independent Lives
[synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md);
transfer archive, `sources/supporting/independent-lives-writeup.md` § What the
evidence supports.

## Evidence discipline

The commission asks for nine categories of evidence. The archive does not use
them as one list. Each source has its own scheme, and the mapping below is
**proposed here**, not stated by any source. It extends the
[seven kinds of statement](../handbook/reasoning-and-evidence.md#seven-kinds-of-statement)
and does not replace them.

| Category (commission) | Witness account | First Light tags | Independent Lives labels | Elsewhere in the archive |
|---|---|---|---|---|
| Reported experiential observations | — | — | RELAYED, for material it could not check | "reported observations, not independently inspected incidents" (the Architect's examples) |
| Directly inspected artefacts | E1: "artefacts I saw" | SRC (source-supported); DOC (documented intent) | OBSERVATION, where code was read | — |
| Reproduced behaviour | — | OBS: "observed (executed here)" | OBSERVATION, where a probe was run | "141/162 sampled findings exactly reproduced" (earlier reconnaissance) |
| Inferred purpose mismatches | E2: "purpose mismatches I inferred in context" | INF (inference, of any kind) | INTERPRETATION | "Evidence of a purpose mismatch is not evidence of motivation" |
| Demonstrated consequences | E4: "rework or delay actually incurred" | — | — | — |
| Candidate causal explanations | H1 to H6 (named in the Crime Scene dossier; see below) | HYP (unresolved hypothesis) | HYPOTHESIS | "candidate causal model, not an established finding" |
| Independently corroborated findings | — | — | Claims tested against code by an independent review | "partly corroborated" (Crime Scene); "substantially corroborates … with counterexamples" (Legacy) |
| Counterexamples | Section 5, "Where strictness helped" | — | The counterevidence, kept beside each finding | The last column of the candidate pattern register |
| Unresolved questions | — | HYP | Questions handed back to the Architect | The archive's unresolved-questions index |

**The E scale** (*updated 2026-12-09*). The archive used E3 without defining
it; the witness account defines E1, E2 and E4 only. The Crime Scene
synthesis now gives the whole scale as the researchers used it, E0 to E5
(see [Operation Crime Scene](#operation-crime-scene)). It says the
commission supplied the scale; the commission's own text is not in the
dossier. This page reads the witness account's three definitions as
agreeing with the synthesis's in substance. The scale grades the research's own findings. It does not
replace the commission's nine categories above, and the mapping in the table
is still this page's proposal.

The rules the archive attaches:

- "Evidence should connect artefact, applicable expectation, incentive,
  conduct and consequence."
- "Sample stable areas as well as hotspots." Corroborate recent evidence
  against longitudinal history and stable subsystems.
- "Evidence of a purpose mismatch is not evidence of motivation; churn is not
  causation."
- A Goodhart claim "requires evidence connecting conduct to incentive, not
  merely suspicious code".
- "Review independence is multidimensional; delegated subagent review is not
  automatically independent."
- "Do not infer cross-repository causation from different samples."

Sources: transfer archive, `sources/terminology.md` § Research discipline;
`sources/emerging-patterns-and-experiments.md` § Operation Excavation and
Crime Scene, § Crime Scene — preliminary operational disposition, 8 December.

## The coordinating agent's witness account

**Standing.** An account written by the coordinating agent, the agent session
that dispatched the work it describes, at the Architect's request. It calls
itself "my own analysis". The commission calls it "an independent witness
source": independent of the Crime Scene investigations, which did not see
it. It is not independent of the work it describes.

*Updated 2026-12-09.* A version of the account is now in the Crime Scene
dossier as the [participant analysis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/participant-analysis.md). It adds a
list of "Corrections since writing" drawn from the research. This section
still cites the archive's copy.

**Basis.** What the coordinating agent observed while dispatching Core,
Events, Charter and Open Packs work, "roughly the last three weeks". It
checked individual facts on GitHub when it reported them.

**Evidence levels.** "Mostly E1–E2 (artefacts I saw, purpose mismatches I
inferred in context). A few cases reach E4 (rework or delay actually
incurred)." "I have **not** measured frequencies, so nothing below is a
prevalence claim."

**Main observations.** Levels are given only where the account assigns one.

| Ref. | Observation | Level |
|---|---|---|
| A1 | The tool's own operation-closing commits are unsigned by default. Re-signing them needs force-push approval in each session. Two pull requests still merged with unsigned or unverified commits; one of them was auto-merged. | "**Strongest E4 case.**" |
| A12 | Tests encoded Git internals rather than behaviour, broke on a correct change and kept the nightly build red for days. | "**Good H3 E4 case.**" |
| A6 | A 90% diff-coverage gate encourages narrow helpers and focused tests. | "H2 candidate … **E1 at best**" |
| A2 | One runner rewrote six commits only to change a trailer naming a model, changing every commit identifier. | Unlevelled. The archive calls A1 and A2 together the strongest chain. |
| L4 | At least six consolidation reconciliation axes, each added after an incident, each with residuals and escape hatches. "Whether the axes overlap is unknown." | "Strongest H4/H6 candidate" (unlevelled) |
| L11, L12 | A spawn ceiling and a security scan ran only nightly. The ceiling caught a real regression; the scan let advisories reach `main`. | Unlevelled. "Under-enforcement at the PR boundary, not over-enforcement." |

**Counterexamples it records (section 5).** The spawn ceiling caught a 67%
regression. Origin and compare-and-swap discipline prevented a class of
silent overwrites. Holding a stacked pull request avoided landing stale
commits. Rejecting a warning-only fix ("a warning alone is not containment")
was "strict and correct".

**Its own caveats (section 7).** The author is a participant: "I enforced
several of these rules myself … That biases me toward noticing their cost."
It has no frequency data; its sample is the pull requests it dispatched. It
knows runners' motives only from their reports.

**Its recommendations,** "for operator consideration (not dispatched)":

Recorded as the witness's view; no horizon here is Wayfinder's assessment or a plan.

| # | Horizon | Recommendation, shortened |
|---|---|---|
| 1 | U1 | Sign at source, or exempt tool commits; decide signing at merge time |
| 2 | U1 | Fix the default commit trailer |
| 3 | U1 | State *must / should / may*, the remediation and who may waive, for each governance rule |
| 4 | U1 | Content-based landing authorisation: "Authorise a tree or a `range-diff`-equivalent head" |
| 5 | U2 | Move nightly-only checks to the pull-request boundary |
| 6 | U2 | Fix or silence checks that are red for broken reasons |
| 7 | U3 | Inventory the consolidation axes: "the most likely place for compensatory complexity accumulation" |
| 8 | U4 | Reduce the agent-instruction file to obligations and pointers |

A later record partly takes them up: "signing at source and trailer template
are candidate U1 prevention" (transfer archive, `sources/legacy-remediation.md`
§ 8 December — landing and assurance checkpoint).

**Recommendation 4 conflicts with the recorded operational position.** The
same later record, the qualification function's, says: "SHA authorisation
remains in force pending explicit policy change; tree equality alone
insufficient." That is the
[recorded operational position](../context/glossary.md#enforcement-interaction).
The archive's Charter record says "tree identity alone insufficient". Both are
8 December and later than the account. Neither is ratified policy. Why tree equality is insufficient is not recorded
in the archive, and it is not reconstructed here. **Open.**

Source: transfer archive, `sources/supporting/orchestrator-friction-analysis.md`
§ 1–7.

## Intervention horizons

The qualification function's urgency scale, in the commission's wording:

| Horizon | Meaning |
|---|---|
| U0 | Immediate integrity or qualification concern |
| U1 | Stop ongoing harmful production |
| U2 | Bounded, targeted improvement |
| U3 | Successor architecture or Charter concern |
| U4 | Monitor, tolerate or defer |

*Note on wording.* The archive's earlier form differs slightly: "U0 existing
integrity/qualification concern; … U3 successor/Charter concern; U4 tolerate,
monitor or defer" (transfer archive, `sources/emerging-patterns-and-experiments.md`
§ Operation Excavation and Crime Scene). "Existing" and "Immediate" are not
the same claim: one says the concern exists now, the other that it needs
attention now. This page follows the commission, which is the later
direction.

**Prevention and repayment are separate investment decisions.** Stopping the
production of new liabilities is one decision. Repaying accumulated
liabilities is another. "Historical cleanup and prevention are independent
investment decisions." The Architect endorsed "actor discretion over
retrospective remediation costs unless binding policy requires otherwise"
(8 December). The archive is explicit that the scale authorises nothing: "No
test removal, weaker gates, governance changes or retrospective cleanup
authorised."

**Three operational tracks.** The qualification function's disposition of
8 December sets three tracks: "A prevent new liabilities, B stabilise Legacy,
C selective simplification only where justified". Selective simplification
asks for the "intended guarantee, actual protective value, equivalent checks,
burden, risk, smallest reversible change and regression evidence", and
excludes "bulk deletion, reduction quotas, speculative redesign or new release
gates". These tracks are the qualification function's, not Wayfinder's.
Operational qualification and effective repository governance stay with it.

Sources: transfer archive, `sources/terminology.md` § Research discipline;
`sources/legacy-remediation.md` § Crime Scene — approved operational
direction; `sources/wayfinder.md` § Proportionate enforcement and purpose
fidelity — 8 December.

## Charter urgency: an evidence question

Two assessments of Charter's urgency disagreed. The commission asks for them
to be reconciled "as an evidence question" and forbids adopting the latest
summary or starting remediation. Nothing here does either.

### What the evidence now shows

*Updated 2026-12-09*, from the Crime Scene dossier. Each point is the
dossier's [OBSERVATION] unless it is marked as this page's reading.

- **The gate bypass was one of the Charter stream's two U0 flags.** The
  Charter report called it F1: "the merging account can always bypass the
  required gate". It reported F1 and a second flag, F2, as U0 to the session
  that dispatched the research ([charter report](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/charter-report.md#a-executive-assessment),
  section A, item 8).
- **After review, F1 is U2 at E4.** The reviewer recomputed gate timing for
  all 271 merged pull requests and checked the ruleset's bypass log. 14 of
  about 243 merges since 22 October bypassed the gate: 11 merged before any
  green gate, and 3 had no gate run because CI never started. Only 2 ended
  red, both on spellcheck. None bypassed it after 13 November (90 merges).
  The merge queue a Charter decision record prescribes is not in the
  ruleset. The bypass log is kept for about a month
  ([charter report](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/charter-report.md#10-independent-review-originals-and-corrections),
  section 10, R1 and R10; [round-1 review](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/charter-review-round-1.md)).
  The report records that the dispatching session was told of the
  revision.
- **F2, a gate that once went green with a group skipped, is U3/U4.** The
  project found and fixed it within two days.
- **A proposal was withdrawn at review.** Removing the bypass outright
  "blocks every merge during CI stalls" under single-account operation. The
  remaining option is to state what the gate guarantees, including the
  bypass exception, and to reconcile the merge queue with the ruleset, in
  either direction ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#10-intervention-options),
  section 10, row 11).
- **The round-2 addendum refines this, at U2.** Charter states many of its
  guarantees in advance; the bypass is an "unstated exception"
  ([charter addendum](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/charter-addendum.md)).

**This page's reading.** The two assessments concern the same object:
effective landing control on Charter's `main`, through the always-bypass for
one account. The coordinating agent's "two pull requests merged before
failing gates" on 28 October match the report's #257 and #258, merged on
28 October before their gates failed. What differs is the basis:

| | The bypass concern | The reviewed research finding |
|---|---|---|
| Basis | One observer's check of the settings, at an unrecorded time; further findings relayed but "not rechecked" | A research finding, reviewed by a separate reviewer subagent with a fresh brief, run from the same session ([synthesis, section 7.6](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#76-what-independence-do-adversarial-subagent-reviews-provide)), with merge history recomputed against the ruleset and its bypass log |
| What it weighs | That the bypass exists and was used before failing gates | How often it was used (14 of about 243), how many ended red (2), and that use stopped after 13 November |
| Urgency | U0 recommendation | U2 at E4, the researcher's proposal after review |

The urgency differs because the bases and what they weigh differ, not
because the objects differ. Whether the bypass concern drew on the Charter
stream's own first U0 report is not recorded.

**Neither urgency is adopted here.** A horizon is the researcher's proposal;
"The decision is the operator's"
([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#2-how-the-question-was-investigated),
section 2). The synthesis lists "The charter gate bypass and the merge
queue" among the open decisions for the operator
([section 14](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#14-open-decisions-for-the-operator)).
Operational qualification stays with the qualification function.

**What stays open.**

- The evidence is as at 8 December, at Charter `174a072`. Settings change
  over time. The ruleset's history before about 8 November cannot be
  checked.
- The reviews were run by subagents of the sessions whose work they
  reviewed, and the Architect has not reviewed the dossier.
- The red `main` (Charter #694 and #696) is a separate U2 item, and the
  synthesis ranks it above the bypass.

### The position of 8 December

Kept as it stood before the dossier was available. It drew on the archive's
loading summaries alone.

| | The bypass concern | The Charter investigation's summary |
|---|---|---|
| Source | The coordinating agent's check, recorded in the archive's Charter record (8 December) and echoed by the qualification function's Legacy record as "a separate U0 governance concern" | The Charter investigation, loading summary (two copies) |
| Time | Recorded 8 December; the settings check at an unrecorded time; the merges it cites on 28 October | Report dated 8 December |
| Scope | Effective landing control on Charter's `main`: the protection ruleset "permits [the Architect's] account always-bypass"; two pull requests "merged before failing gates" | Proxy conduct in the Charter repository, over its full history at `174a072` |
| Basis | One observer's direct inspection of settings; further researcher findings relayed but "not rechecked" | A forensic report and its independent review; neither is in the archive |
| Finding | "U0 recommendation: effective ordinary landing control and historical assessment; do not automatically remove human emergency capability." | "0 U0 after review (2 reported, both revised), 0 U1, 6 U2" |
| Standing | Directly inspected, by one observer; not independently corroborated. The witness account itself assigns no U0. | Loading summary of a reviewed report; detail unavailable |

What can and cannot be said:

- **They may concern different objects.** One is about effective governance
  settings; the other about proxy conduct in tests and records. A proxy-conduct
  report without a U0 does not show that no landing-control concern exists.
  The reverse holds too. [*Superseded 2026-12-09:* the dossier shows the
  same object; see above.]
- **Whether the bypass concern was one of the two revised U0 findings is
  unknown.** The full report is not available. [*Answered 2026-12-09:* it
  was F1, revised to U2 at E4.]
- **The later copy of the summary adds nothing of substance.** It shows a link
  to a "round 2 addendum" with no content. It is not adopted as the latest
  word. [*Updated 2026-12-09:* the addendum is now in the dossier.]
- **Settings change over time.** A settings check is evidence for the moment
  it was made.
- **The qualification function's own record** says to "reconcile earlier bypass
  concern rather than assume resolved", and names as priorities the red
  `main` (Charter #694 and #696), actual gate guarantees, and Charter's
  ADR-0047 "vs effective settings".

**A question for the Architect, not an action.** Would the following settle
it: the Charter investigation's reviewed report, including what its two
revised U0 findings were; the round-2 addendum; and evidence of Charter's
effective protection settings at a recorded time, set against what its
decisions require? Gathering any of it is for the qualification function.
Nothing on this page initiates remediation. [*Updated 2026-12-09:* the
reviewed report and the addendum are now available. The reviewer read the
ruleset as it stood at review, last edited on 1 November. Whether that
suffices, and what is decided on it, is not this page's to say.]

Sources: transfer archive, `sources/wayfinder.md` § Charter — enforcement
evidence and research boundary (8 December), § Crime Scene — operational/design
boundary; `sources/legacy-remediation.md` § 8 December — landing and assurance
checkpoint; `sources/supporting/crime-scene-charter-a7a9fbab.md`,
`crime-scene-charter-b9021b5e.md`.

## Gaps

Missing from the archive, and not reconstructed. *Updated 2026-12-09* for
what the Crime Scene dossier now supplies.

- The Excavation report, method and baseline. The dossier confirms that the
  report is still unavailable.
- The Crime Scene commission itself. The dossier names H1 to H6 and gives
  the E0 to E5 scale as the researchers used it; it does not hold the
  commission's text, and it does not define U0 to U4 (see
  [Operation Crime Scene](#operation-crime-scene)).
- Legacy's reconnaissance and research reports. The dossier's
  [Legacy pages](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/legacy/README.md) read seven of them at second hand and
  do not keep the reports.
- The reason tree equality is insufficient for continuity of authorisation.
- An adviser's note on Goodhart agents, cited by the archive as a source.
- The Architect's conjectures on why Charter appears more resilient, "not yet
  recorded". The synthesis offers the research's partial explanations, and
  warns that the two streams' figures are not commensurable
  ([section 7.3](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#73-why-core-and-charter-report-different-degrees-of-proxy-pressure)).

No longer missing: the full Crime Scene reports, their review corrections,
the round-2 addenda and their reviews, and the aggregation.

## Open questions

- Is Excavation a separate body, or grouped with Independent Lives? Was it
  carried out? *Partly answered 2026-12-09:* the Crime Scene dossier treats
  it as a separate earlier investigation whose report is unavailable.
  Whether it was carried out is still unknown.
- Was the Charter bypass concern one of the two revised U0 findings?
  *Answered 2026-12-09:* yes, F1, revised to U2 at E4 (see
  [Charter urgency](#charter-urgency-an-evidence-question)). Still open:
  what the operator decides on it.
- Should Compensatory Complexity Accumulation be the single research term,
  with "corrective accumulation" cross-referenced? The synthesis keeps it a
  candidate: "supported as a description of particular places".
- Does the commission's nine-category list, as mapped above, belong in the
  handbook's kinds of statement, or stay with research?
- Is Independent Lives' handed-back question still open: "Is continued need a
  domain concern, or an artefact of how one Git-hosted realisation stores
  evidence?"
- Does CG-EXP-005 correspond to the
  [composition experiment](./composition-experiment.md)?
- Is the repository's relayed release-assurance investigation, cited by
  Independent Lives, Legacy's later research? The dossier lists Legacy's
  first report as a "release assurance reconnaissance" of 29 November. That
  suggests a link; it does not establish one.
- What does the second round of Crime Scene corroborate, contradict or
  refine? *Answered 2026-12-09:* the
  [synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#9-relationship-to-existing-research),
  section 9, says it for each earlier write-up.

## Traceability

- [Commission](../context/architect-direction-2026-12-08-charter-cartography.md),
  8 December 2026: section 4 (work package B) and section 9 (the urgency
  question).
- [Reconciliation commission](../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#4-switchyard-findings),
  11 December 2026, section 4: Operation Switchyard; the
  [derived research page](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md).
- Transfer archive: `sources/emerging-patterns-and-experiments.md`,
  `sources/legacy-remediation.md`, `sources/terminology.md`,
  `sources/wayfinder.md` (sections cited above);
  `sources/supporting/independent-lives-writeup.md`,
  `orchestrator-friction-analysis.md`, `crime-scene-core.md`,
  `crime-scene-charter-a7a9fbab.md`, `crime-scene-charter-b9021b5e.md`,
  `operation-cartography-rundown.md`,
  `operation-first-light-reconnaissance.md`,
  `operation-first-light-delivery-mapping-v2.md`; the diagrams of the first
  three sources and of the witness account.
- Repository research, on GitHub:
  [Operation Crime Scene](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/README.md) and its
  [synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md) (added 2026-12-09),
  [Independent Lives](https://github.com/open-kitty/wayfinder/blob/main/docs/research/independent-lives/README.md),
  [architectural coherence](https://github.com/open-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md),
  [research hub](https://github.com/open-kitty/wayfinder/blob/main/docs/research/README.md).
- [Supporting material for Independent Lives](../context/architect-notes-2026-12-07-independent-lives-supporting-material.md):
  the R1 loop.
- [Reasoning and evidence](../handbook/reasoning-and-evidence.md): the kinds
  of statement this page extends.
- [Glossary](../context/glossary.md#research-vocabulary): the definitions.
- [Evolutionary assessment](../handbook/evolutionary-assessment.md): how
  retention and replacement are weighed, including the Rewrite Death Spiral.
