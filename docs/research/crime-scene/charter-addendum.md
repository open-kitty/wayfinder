---
title: "Operation Crime Scene: charter addendum (round 2)"
description: The charter researcher's round-2 addendum, which checks three earlier write-ups against charter, with its independent review in section 5.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Reference
tags: [research, crime-scene, research-evidence]
sidebar:
  order: 31
related:
  - research/crime-scene
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The round-2 addendum of the charter research stream. It is kept
> as its researcher wrote it. Where it and its own review section differ, the
> review section takes precedence; where it and the
> [synthesis](./00-synthesis.md) differ on a corrected point, the
> [corrections register](./corrections.md) says which reading stands. Read the
> [evidence limitations](./README.md#evidence-limitations) first.

> [!NOTE]
> **Kept as written, with no marked changes.** The text below is the
> researcher's file `addendum.md` (sha256 `9107034c41e0` before these changes). Only this note and the page metadata are added.
> Paths such as `/home/user/...` and `work/...` are the researcher's own
> session paths and are not available to readers.

# Addendum (round 2): earlier write-ups checked against charter

**Read-only, 2026-12-08.** This addendum to `crime-scene-charter-report.md` (round 1) does not rewrite it. Charter HEAD is
still `174a07290`.

**Inputs.** The operator supplied three earlier write-ups through a private artifact:

1. *Operation Independent Lives: what the research found* (draft; the Architect has not reviewed it);
2. *Wayfinder Cartography closeout handover* (7 Dec);
3. *Operation First Light delivery mapping v2* (6 Dec).

As instructed, they are treated as earlier hypotheses, not as the source of truth. Every claim used here was checked
against charter and labelled **corroborated**, **contradicted**, **refined** or **unverifiable**.

**Method.**

- One subagent checked First Light's L3, L6, L7, L9 and `overrides` in the code, schemas, ADRs and scenarios. Its
  full file is `work/r2-firstlight-verification.md`; it ran no builds.
- I spot-checked three of its citations (`GraphProjection.java:81-84`, `InForceRequest.java:22-24`, `PackPin.yaml:23-25`)
  and did the governance-side checks myself.
- A separate subagent reviewed this addendum independently (§5).

**Limits.**

- `open-kitty/wayfinder` could not be attached: the permission classifier refused the read-only add. The Wayfinder
  dossiers behind the write-ups (synthesis, WP reports, the C1 matrix, reviews) were therefore not read. Claims that
  rest only on them are marked unverifiable.
- The GitHub API is not enabled for `spec-kitty-open-packs`. Open-packs text was read from a local clone at `88c38e6`.

---

## (a) What each input corroborates, contradicts or refines

### First Light delivery mapping v2

| Claim | Verdict against charter | Evidence | Bearing on round 1 |
|---|---|---|---|
| **L3** Edge reasons dropped from the effective graph ("0 of 31 keep one") | **Refined** | Pack edges carry `reason` (504 of 1,061 open-packs edges), and the service reads it (`ClosureViewSession.java:564`). The graph projection refuses words on any edge that is not a tension (`GraphProjection.java:81-84`; schema `EffectiveGraphEdge.yaml`). This is a **stated decision**, ADR-0045 d9, still marked "Open review item". Reasons survive on the suggestion marker (`EffectiveSet.java:369-385`) and in profile governance reads. Only a unit test pins this (`GraphProjectionTest:241-265`); no scenario covers it. The "0 of 31" count needs a run and is unverifiable here. | Not a hidden defect: a deliberate representation decision whose consequence (lost reuse caveats) is unstated. Fits round 1's "ADRs decide; consequences go unrecorded" (ADR-0056, ADR-0016). |
| **L7a** Cascade stores targets as `selected`, so a suggestion becomes binding | **Corroborated** | `CascadeRules.java:64-70,152-163,427-433`. The cascade walks `suggests` and writes into `selected`; the read reason is plain `selected`, and the suggestion marker disappears. A **stated non-guarantee**: `ActivationConfig.yaml:28-29` ("per-entry provenance" out by ruling); scenario `effective-reads.feature:1784` ("Prior selections are not remembered"). | **H5, refined.** Round 1 found that the governance *doctrine* does not separate desirable from obligatory conduct. The *service model* shows the same collapse in data: a desirable link (`suggests`) becomes an obligation (`selected`) and cannot be told apart afterwards. That is a decision on record, not a defect. |
| **L7b** An unmet `requires` is silent | **Refined** | Reads never pull a `requires` target in: stated, ADR-0059 A4. That nothing *reports* the unmet edge is **unstated**. The one signal is at write time, `skippedDeactivated.viaRequires` (`CascadeRules.java:364-372`). | A diagnostic gap, not a broken promise. |
| **L7c** No pre-adoption state | **Refined (partly contradicted)** | An unselected `suggests` target is listed with `suggestion{when,reason}`. This is a stated guarantee, `effective-reads.feature:1712`. A cascade erases it. | — |
| **L9** The pin is a version label and is not honoured | **Corroborated**, with **new drift** | The pin is stored, refused on create when not held (`DocumentRules.java:265-280`), reported as `pinNotHeld`, and never consulted at resolution (`InForceRequest.java:22-24`). The gap is stated in ADR-0085 d2. **But** the javadoc says a pin "decides which packs compose", which no code does. The contract's `PackPin.yaml:23-25` still says "The pack version the activation builds on". ADR-0085 d7 required updating these on landing (accepted 12-05), and neither was done. Only `@WIP` journey-09 scenarios assert an honoured pin. | **New finding N-2 (§c).** A contract description that states behaviour the service does not have touches PROJECT_002 (2). |
| **L6** Applicability and proportionality not structural: `when` is prose; `scope` and `explicitAllowances` unused; three fixed enforcement levels | **Corroborated** | `explicitAllowances` and directive `scope` are stored and served, never read by resolution. The `Enforcement` enum (3 values) is never consulted by the floor. Charter's own `charter.yaml` has `governance.enforcement: {}` (empty). All of this is unstated. | **H5, hardened.** Round 1 found no severity scale, no separation of severity from remediation, and no named deviation authority in charter's governance. The *representation* offers almost nowhere to put them: enforcement levels are carried but not used, the charter's enforcement block is empty, and scope and allowances are inert. So severity, remediation and authority live in prose (charter.md, AGENTS.md, Rule 1) and drift (next row). |
| **L5** No reference to an external authoritative home → forced restatement | **Corroborated in charter's own governance** (not only in Wayfinder's specimen) | Charter carries **16 `how-we-apply-*` tactics** under `.kittify/charter/generated/tactics/`. 12 cover the 12 selected shared directives; 4 cover charter's own (PROJECT_001, PROJECT_002, QA_003, NO_FULL_HEAVY_SUITES_IN_MISSION). They narrow or adapt shared directives by restating them. Example: DIRECTIVE_032 "confirm … with the requester" is restated as "a term not found [in the glossary] is stated back to the requester". `charter.md` is a hand-kept companion to `charter.yaml` ("keep in step"). The fold rule is restated in three files (charter.md, AGENTS.md, `issue-tracker.md`), and the orchestration rule in three (charter.md, AGENTS.md, `cloud-session-setup.md`). | **One contributing mechanism of round 1's doctrine drift.** The clearest copy-drift case is the stale "dropped" in `review-policy-tactic.tactic.yaml:15` (last touched 10-19). "`verifyAll` includes the round trip" in four texts is not re-checked. The fold rule's strengths are *not* copy drift (corrected, §5): each ruling was written to all its copies in one commit (`24121492d` 11-22, aligned by `9f1412a0e`; `8adcd4ffa` 11-25). They are two rulings never reconciled. |
| Bundled directives (044, 045, 003, 029, 032) | **Refined for charter** | Charter *selects* only 003 and 032, and adapts both through restating tactics. 044 and 045 are not selected and not referenced. **029 is not selected, yet it is named by 15 of charter's 18 built-in step contracts.** These are core scaffolding from init (`0beb0a87b`, 10-13), never edited. For example, `implement.step-contract.yaml:49-54`, step `commit`, "Commit changes with co-author attribution", delegates to DIRECTIVE_029 and 033. **DIRECTIVE_029 is the "Agent Commit Signing Policy", `enforcement: required`, intent "agent-authored commits must avoid GPG or SSH signing in unattended workflows"; validation criterion "Agent guidance explicitly states that commit signing is disabled".** | **New finding N-1 (§c)**, a contributing-cause lead for round 1's I-01. Exposure is not shown: only 3 of 152 kitty-ops records surface the id, as "unresolved delegation candidates", and never its text. |
| `overrides` "unresolved on `main`" (P4) | **Contradicted** | An override hides its target (`InForceResolution.java:146-163`) and satisfies a required artifact (`DocumentRules.java:396-409`). This is stated in ADR-0059 R6/R11 and covered by scenarios (`effective-reads.feature:443,518,602,854,3203`; IC-13 in `activation-deny-satisfied.feature`). An applied override does not appear in the graph; that is unstated. | — |
| M4 acceptance gaps ("repeats none of their content" not achievable faithfully) | **Unverifiable** (rests on the C1 matrix in Wayfinder) | Consistent with L1 and L5 as corroborated above. | Round 1 did not cover M4. |

**On the restatement question (is L5's "forced restatement" proxy compliance in round 1's sense?)**

- Mostly **no**; it is **compensatory** for representation limits.
- Charter's `how-we-apply` tactics carry the real project-specific conduct, not just a sign of adoption.
- Restatement does produce two proxy effects:
  1. **Copies drift.** Each restatement becomes an independent assurance text, and the copies diverge: the three fold
     strengths, the "dropped" disposition, the `verifyAll` scope. Readers then rely on a copy that no longer matches
     the rule or the build: misleading assurance.
  2. **Presence becomes the observable.** At least one directive (029; prevalence unmeasured) validates by "guidance explicitly
     states that signing is disabled", accepting the *presence of a statement* as compliance: a possible proxy at the
     doctrine level.
- **Classification:** compensatory complexity, with a proxy side effect: misleading assurance through drift. This is a
  second, concrete charter instance of the proposed **Compensatory Complexity Accumulation** pattern (round 1 §F), in
  doctrine rather than in code.

### Independent Lives write-up (about core, not charter)

| Claim | Verdict for charter | Evidence |
|---|---|---|
| "Most of the guarantees that broke had never been written down before the incident" | **Contradicted for charter's sample** | The gate's silent-skip risk was **stated in advance**: ADR-0023 "Risks", 10-22 (`6294134ba`): "A change-detection miss would skip a group silently. Mitigated by failing closed on a detection error". The faulty `printf | grep -Eq` under pipefail was in the gate's first commit (`186243765`, 10-22). So the stated mitigation **never covered** this failure mode; it was not broken later. #579 was filed 11-15. L3, L7a and L9 are **stated** decisions or non-guarantees. The PackPin drift is a **stated promise the code does not keep**. What charter leaves unstated is **consequences and diagnostics** (lost caveats, silent unmet `requires`, an override invisible in the graph) and the **merger's gate bypass** (neither a guarantee nor a non-guarantee anywhere). |
| Refinement of round 1's "what the gate guarantees" finding | **Refined** | Round 1 recommended stating what the gate guarantees (G1). The input sharpens this: charter does state guarantees, sometimes ahead of incidents. The gaps are (i) the **interaction** of two stated mechanisms (path groups + repository-wide text scans → #694); (ii) an **unstated exception** (the bypass); (iii) a **stated mitigation that never covered its failure mode** (#579). G1 stands, refined to "state the interactions and the exception". |
| "Researchers were not independent; agreement weaker than it looks" | **Corroborated as a method risk here too** | Round 1's review subagent and these workstreams share one coordinating session. Round 1 §10 also notes that charter's own "Independent adversarial review" comments come from subagents of the working session. |
| Repair treadmill: "fix work mostly exposed gaps already there" | **Corroborated in pattern** | #694 → PR #695 (reword + a new `surface-scan` CI job) → #696 open. #579 → PR #589 (fix + guard test). Each fix exposed a pre-existing routing or interaction gap. One small loop, not a driver: consistent with round 1's H6 verdict. |
| Core incidents (#7931, D1/D2, #8009) | **Out of scope** | Core, not charter. |

### Cartography closeout handover

| Claim | Verdict | Evidence |
|---|---|---|
| "History was rewritten" at landing; reported commit ids do not exist on `main` | **Corroborated as cross-repository recurrence** of round 1's O1 ("a history-rewriting landing method voids per-commit properties") | Charter: red-first SHAs off `main` (8 of 9 still on branches); signatures stripped. The Wayfinder evidence itself is unverifiable here. |
| Advisers' designations removed across about 40 pages "on instruction" | **Unverifiable**; parallel noted | Charter's 11-10..13 re-authoring to the maintainer (round 1 F4) is the same shape: metadata rewritten on instruction, disclosed only in PR text. |
| "The navigation check does not catch…" (a check narrower than its name) | **Corroborated as pattern** | Charter equivalents: the docs freshness check, a date proxy that cannot fire yet; the suppression register reading "Size: 0" with 6 inline suppressions. |
| Branch deletion refused for the session | **Corroborated as environment constraint** | This session too was refused `add_repo` for wayfinder. Environment permissions shape what agents can do and record (round 1 CS4-14: amend and force-push refused). |

---

## (b) Changed evidence levels, classifications and urgency

| Item (round 1) | Was | Now | Reason |
|---|---|---|---|
| **I-01 Signing rework** | Proxy-induced → vestigial; E4/E5; U4 (U3 policy input) | **Classification unchanged; one contributing cause added (E1)** | 15 of 18 built-in step contracts name DIRECTIVE_029. 029 is `required` and says agent commits must avoid signing in unattended workflows. Exposure is not shown: the id surfaced in 3 kitty-ops records as an unresolved delegation candidate, never as text, and no commit cites 029. Whether 029's scope covers these cloud sessions is contested; charter's own First Light evidence (`consumer-evidence-details.md:312`) rates the conflict QUALIFIED/partial. The concrete link is mechanical: the CLI commits unsigned, as 029 asks, and collided with the sessions' signing. `claude-runner` resolved this in decision records `DM-01M6XSRS…` and `DM-01M6XY0S…` within seconds; those are not operator rulings, and the brief said "sign them if signing works". |
| **I-02 Trailer flips** | Disproportionate enforcement + transitional; U2/U3 | **Unchanged; one possible source added (E1)** | The `commit` step's title "Commit changes with co-author attribution" is a possible further source beside the briefs and the harness default. Exposure is not shown. |
| **H5 (doctrine does not separate desirable, obligatory, severity, remediation, authority)** | E2–E3, U3 | **E3, U3 (higher priority)** | Corroborated at the representation level: L6 (enforcement unused, `enforcement: {}`, inert scope and allowances) and L7a (`suggests` collapses into `selected`). N-1 is a *possible* case of unresolved layer precedence. The gap is in the **model** as well as the prose, which makes it successor-semantics input (U3): a prose fix alone (G7) can drift again. |
| **Doctrine drift (round 1 §B, G4)** | Living-documentation misses, U2 | **Partly compensatory (restatement under L5/L1) + misleading assurance; U2 for the text, U3 for the mechanism** | Restated copies are one contributing mechanism (e.g. the stale "dropped"). The fold rule's strengths come from two unreconciled rulings, not from copies drifting. A single home with references (First Light P6/AD-3) is the structural option. |
| **G1 (state what the gate guarantees)** | U2 | **U2, refined** | State the interactions and the bypass exception, not only the guarantee (§a, Independent Lives row). |
| **G7 (charter semantics)** | U3 | **U3, broadened** | Add: (i) which layer wins when a step-contract directive and a brief or ruling conflict; if 029 is revisited, narrow it to unattended work rather than drop it, because the CLI's unsigned automation relies on it; (ii) whether a desirable link may become binding by cascade without a trace (L7a); (iii) reconcile the 11-22 "when we can" ruling with the 11-25 "fold every finding" ruling. Decisions for the Architect; no design here. |
| **I-04, I-12 and others** | — | Unchanged | No input bears on them. |

No item moves to U0 or U1.

---

## (c) New findings

| ID | Finding | Evidence | Evidence level | Classification | Urgency |
|---|---|---|---|---|---|
| **N-1** | **A `required` directive charter never selected is named by 15 of its 18 built-in step contracts, and may bear on the signing rework.** DIRECTIVE_029 (avoid signing agent commits in unattended workflows) is delegated by the `commit` step. Charter's `selected_directives` omits it. Sessions re-signed histories (round 1 I-01). The CLI's unsigned commits, which follow 029, collided with that signing. | `.kittify/missions/built_in_step_contracts/*.step-contract.yaml`; open-packs `029-agent-commit-signing-policy.directive.yaml` at `88c38e6`; `DM-01M6XSRS…`, `DM-01M6XY0S…` | **E1** for "conduct ran against 029" (no exposure shown); **E3** for the CLI collision | Unselected obligations imported by scaffolding (First Light N1); layer precedence unstated | **U3** (selection scope of step-contract delegations; precedence) |
| **N-2** | **ADR-0085 d7's landing checklist was not carried out.** d7 asked for a citation of ADR-0085 in `PackPin.yaml` and the JSON schema, and a rewording of journey-09. Neither was done. Landing PR #697 (`80f820fa4`) did not list them under "Not done". "Builds on" itself matches d2's intended model; the gap is that nothing next to it says the pin is not yet honoured (`InForceRequest.java:22-24`; javadoc "a pin decides which packs compose"). | Files cited | **E3** | Living-documentation miss in a contract artefact; misleading assurance; touches PROJECT_002 (2) at description level | **U2** |
| **N-3** | **Validation by presence of a statement** in one directive read (029: "guidance explicitly states…"). Prevalence across packs is unmeasured. | 029 text | E1 | Possible doctrine-level proxy | U3/U4 (measure before acting) |
| **N-4** | **The model encodes the desirable-to-obligatory collapse.** Cascade turns `suggests` into `selected` without provenance, by ruling. Enforcement levels are carried but never consulted. | §a L6, L7a | E3 (stated rulings; consequence for consumers shown only in Wayfinder's unverified specimen) | Deliberate trade-off (stated non-guarantee) with an unstated consequence | U3 |

---

## (d) Open contradictions not resolved

1. **Did sessions ever see DIRECTIVE_029, and does its scope cover cloud sessions?** The signing work followed brief
   wording ("sign them if signing works") and `claude-runner` decisions. 029's text never surfaced in the records.
   Whether 029 applied to these sessions, and which layer should win if it did, cannot be settled without transcripts
   or briefs.
2. **"0 of 31 edges keep a reason"** (First Light L3) vs 504 of 1,061 open-packs edges authoring one. Both can hold:
   authored on the pack, dropped in the graph. The specific count rests on the Wayfinder C1 run and was not reproduced.
3. **Is cascade-as-`selected` a defect or a choice?** Charter states it as a ruling (per-entry provenance out). First
   Light treats it as a limitation that makes suggestions binding. This is a values question for the Architect, not
   resolvable by evidence.
4. **"Most broken guarantees were never stated"** holds for core's sample (per Independent Lives, unverified here) and
   not for charter's. The difference could be real: charter is ADR-heavy, about 85 ADRs in 8 weeks. Or it could be
   sampling: different incident sets and different definitions of "stated". Unresolved.
5. **Whether amending ADRs in place contradicts charter's own tactic.** `how-we-apply-directive-003`: "An accepted ADR
   is superseded by a new one, never edited". In practice ADR-0020 carries 11 amendments and ADR-0059 17, appended in
   place while "the original text stays unchanged" (ADR-0084 D6). Appending may or may not count as "editing". This is
   ambiguity in the rule, not resolved here.

---

## 5. Independent review of this addendum: originals and corrections

A separate subagent with a fresh brief checked this addendum against the primary sources. Its full text is in
`work/r2-review.md`. Corrections were applied in the body above; the originals are kept here.

| # | Original claim | Correction | Status |
|---|---|---|---|
| R2-1 | N-1: 029 reaches missions via `implement` + seven `documentation-*` contracts; signing rework "ran against" a `required` directive; I-01 reclassified as a governance conflict, U3 raised; "operator knowingly overrode 029" as the competing explanation | 15 of 18 contracts name 029: core scaffolding, never edited. There is no evidence sessions saw 029's text (3 of 152 kitty-ops records show the id only; no commit cites it). 029's scope is contested, and charter's own First Light evidence rates the conflict QUALIFIED/partial. The real link is the CLI's unsigned commits colliding with session signing, resolved by `claude-runner`, not by an operator. → E1 for "ran against"; I-01 classification unchanged; contributing cause only | Applied |
| R2-2 | I-02: the step title is an added cause | E1, possible source only | Applied |
| R2-3 | N-2: ADR-0085 d7 required updating PackPin and journey-09; E2 | d7 asked for an ADR citation in PackPin and the schema, plus a journey-09 rewording. "Builds on" matches d2's model. Neither change was made, and #697 did not record it under "Not done". → **E3**, U2 stands | Applied |
| R2-4 | 16 tactics, "one per selected directive" | 12 selected shared directives + 4 charter-own | Applied |
| R2-5 | The fold rule's three strengths are copies that diverged; restatement is "the" mechanism of the doctrine drift | Each ruling was written to all its copies in one commit and aligned the next day; the strengths come from two unreconciled rulings (11-22, 11-25). The real copy-drift case is the review-policy "dropped". → "one contributing mechanism" | Applied |
| R2-6 | #579 "broke" ADR-0023's stated mitigation; filed 11-14 | The faulty pipe was in the gate's first commit (`186243765`, 10-22), so the mitigation never covered it. Filed 11-15 | Applied |
| R2-7 | "Validation criteria such as 029's"; "a concrete case with real cost"; H5 E3/E4 | One directive, prevalence unmeasured; "a possible case"; H5 E3 | Applied |
| R2-8 | (missed) | Caution: the CLI's unsigned automation relies on 029. Any revision should narrow it to unattended work, not drop or globally override it. | Added to G7 |

Re-checked by the reviewer and found correct: `GraphProjection.java:81-84`, `CascadeRules.java:64-70`,
`ClosureViewSession.java:564`, ADR-0023's risk statement (`6294134ba`, 10-22). Not re-checked: "four texts say
`verifyAll` includes the round trip" (round 1, CS5).

**Net effect of round 2 on round 1.**

- No U0 or U1.
- Three items hardened: H5 (now also in the model), N-2 (contract drift, U2), and G1 refined to "state the interactions
  and the exception".
- One lead added, not established: N-1, DIRECTIVE_029 against the signing rework.
- One claim from the inputs contradicted for charter: "most broken guarantees were never stated". Charter's broken
  promises were mostly stated or deliberately stated as non-guarantees; what goes unstated is consequences,
  interactions and the bypass.
