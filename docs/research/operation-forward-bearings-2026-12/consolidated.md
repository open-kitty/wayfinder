---
okf_version: "0.2"
title: "Operation Forward Bearings: the consolidated recommendation, as written"
description: "The dispatcher's consolidated recommendation v1 after opposed review, with the Charter addendum folded in, kept as written at Wayfinder commit 3fc9512."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, forward-bearings, recommendations, historical-record]
related:
  - research
---

# Operation Forward Bearings — consolidated recommendation (v1, after opposed review)

> [!NOTE]
> **Kept as written.** The Custodian Lab dispatcher's consolidated
> recommendation, Op `01MA96N88CATPBWYS4QZTM3R8W`, copied unchanged from
> `kitty-ops/forward-bearings/forward-bearings-consolidated.md` on the
> Wayfinder branch `ops/forward-bearings-dispatch` at `3fc9512`. That
> revision includes the Charter addendum folded in. The only change here is
> this note and the frontmatter.
>
> **Standing.** Candidate recommendations for discussion, not decisions.
> Nothing here is accepted architecture. The Operator and Architect
> answered them in the
> [dispositions of 20 December 2026](../../context/architect-disposition-2026-12-20-forward-bearings.md);
> the [record's overview](./README.md) says where.
>
> **Read with.** "Files: core.md, charter.md, … in this folder" refers to
> the dispatcher's working folder, which was not published; the returns
> themselves are cited by repository, path and commit in the
> [overview](./README.md#the-returns). The independence statements in
> section 7 predate the dispositions' section 9 and are corrected in the
> [overview](./README.md#review-independence-assessed-by-relationship),
> not here.


Date: 2026-12-20. Dispatcher Op 01MA96N88CATPBWYS4QZTM3R8W (Custodian Lab). For discussion with the Operator and the Navigator. Nothing here is authorised work.

Sources: six per-repository returns, each under its own Op (Open Packs ran without one: RC9 refuses that repo), plus Cloud Kitty's RC9 integrity-defect analysis (Op 01MA95B0) and issue-closure counts. Files: core.md, charter.md, events.md, packs.md, dockitty.md, wayfinder.md in this folder; origin branches ops/forward-bearings-<repo>.

## 0. Headline

No repository needs a new large undertaking. 4.0.0 is reachable by finishing what is in flight (Saving Grace; #8334/#8373), qualifying three artefacts as consumers actually receive them, and getting a small number of Architect rulings that otherwise turn into release gates by implication. The single most important cross-repository risk is **sequencing between Core's cut and Open Packs/Charter content**, not missing software.

## 1. Recommended next steps per repository

### Core (spec-kitty)
- C1 Immediate, qualification: land #8334 then #8373; add #8363's install check (Op B); state the qualified Core/client/Charter/Open Packs combination once in the release notes; disclose what is unverified (uv route, CONTRACT_MISMATCH against a real service, implement/review on rc.6, non-linux platforms).
- C2 Candidate findings for Saving Grace's own review (the Mission decides; not new Core undertakings): five preservation inputs: `.kittify/doctrine/**` in the incumbent-paths notice; WP06/T024 refuse symlink/hardlink/device members and place atomically; name org packs in the upgrade notice; WP10 retires projected skill/profile files only with recorded-hash proof; confirm #4893 unreachable. Plus a static "check git history" caveat in the notice (RC9 defects survivor 1).
- C3 Immediate, documentation: one quick-start line in WP11 naming a released Open Packs artefact (v0.2.1 foundation tarball + checksum) and the exact `init --mission-type` line.
- C4 Subsequent, retirement: after Saving Grace merges, rewrite agent-governing text that contradicts A1–C8 (CLAUDE.md, 4.0.0 changelog, charter line 508).
- Nine Charter "Core:" issues (Core and Charter views agree): move none verbatim. #332, #334 (raise terminology enforcement with Wayfinder only if still wanted), #337, #342 close after Saving Grace lands; #338 #339 #340 fold into one fresh, re-authored Core issue on definition-driven lifecycle execution (deferred, reopen when R-1 is ruled), with #340's safety question (executing pack-supplied code) referred to Wayfinder open-decisions first; #341 stays with Events successor work; #343 becomes one fresh post-4.0 Core issue whose input is Charter's effective context. Re-author against current records, label `deferred`, say "not a 4.0.0 prerequisite", name a reopening condition, link the Wayfinder record. Earlier summary line follows for reference: #332 #334 #337 do not move (superseded/absorbed); #342 check at Mission close; #338 #339 #340 #341 #343 are later needs — if moved, only to the successor milestone with a "Depends on:" Wayfinder record and Wayfinder cited as authority for whether/when.

### Charter
- H1 Charter's own work, off the 4.0.0 path: settle the contract (#796: 12 route collisions; the fix retires the generic item read, a breaking change). One check before Core's pin stands: verify in Core's provider source that the generic item read is not called.
- H2 Immediate, qualification: publish and walk Charter's half of the consumer journey (run-the-service guide out of draft; foundation-pack acquisition; Windows; "connect a consumer"; say registration is off by default).
- H3 Immediate defect + later amendment: built-in packs accept piecemeal writes/deletes (no level guard) — fix; then propose ADR-0065 D3 amendment per #773 option 1 (incl. uninstall), after the B5 ruling question below.
- Housekeeping: restate tracker rule 5; #813 ordinary P2; #815 triaged as needs, none a 4.0.0 prerequisite.
- H4 Operator ruling, mutation testing (addendum Op 01MA97GP): narrow, don't retire. No defect has ever come from a weekly run; the one real defect (#386) and 7 of ~8 test strengthenings came from narrowed in-mission runs with survivor triage (banned since 20 Nov). Weekly cost ~260–275 runner-minutes plus maintenance (~3,200 lines of machinery, 14 ADR-0062 amendments); storage alone ~106 min, mutants doubled in six weeks, score 89.6–90.7% vs floor 85. Its only unique value is the sole test-adequacy floor. Proposal: storage to manual dispatch; a cheap weekly backstop on small modules (floor or report-only, Operator's choice); consider restoring on-demand narrowed runs with triage. Evidence from one subagent, spot-checked; PIT reports not opened.

### Events
- E1 Immediate, qualification: run the packaged conformance gate against the built, installed wheel on src/ PRs and at v* release; pair with the #356 vulnerability scan; fix the README's non-existent v13 wheel.
- E2 Immediate, Operator decision: Core 4.0.0 stays on 12.x; does 12.x get a fix branch?
- E3 Housekeeping: refresh/close #337 on current evidence. Services' standing is an Architect question, non-blocking.
- Hold Event Horizon/lifecycle set deferred; charter reconciliation (#273) subsequent.

### Open Packs
- P1 Immediate, Operator ruling: how Open Packs is governed by the released instrument (RC9 refuses it: last upgraded 3.2.5). Same class of gap as Wayfinder having no activated charter.
- P2 Immediate: fix #362 (RealPackDoctor proofs can pass vacuously); pin a final Charter release when one exists and cut the next packs release through the existing gate.
- P3 Implementation, conditional: make software-dev's definition self-sufficient before Core stops reading capabilities from built-in type-id tables (Saving Grace spec.md:185; #8316 may already have landed — relayed, unverified); immediate if the Saving Grace cut removes the tables for 4.0.0, otherwise subsequent (#412 items 1–3); finish F2 in the step prompts; drop the dangling spk-practice-* references.
- P4 Subsequent: an Open Packs Op reads Saving Grace's deletion diff once it merges and picks up material worth keeping. At most, Saving Grace lists deleted paths in its PR body. No classified inventory imposed on the Mission.

### Doc Kitty and .github
- D1 Immediate, security: vite 8.3.4 in the lock is inside a critical RCE advisory range (#506); fix centrally.
- D2 Immediate: review #511/#512 against today's main; split #510's charter amendment into its own Operator decision; then prune ~95 merged branches (Operator UI).
- D3 Immediate: make published facts true (v0.8.4 GitHub Release; README "not verified" install route; old-org links).
- D4 Immediate: name one owner for the Kitty Variation doctrine held twice (#507).
- .github: no intervention.

### Wayfinder
- W1 Immediate, curation: point the three plan pages that still describe the old 4.0/5.0 split at A2.
- W2 The Architect is asked to record ADR-0007 condition 1's status: Wayfinder says "Not met"; Charter #804 recorded it met on rc.6 (see decision 4).
- W3 Subsequent: small retirements (#14, #40, #15, #24; stale register entry; old-org links), each with the Architect's consent.

## 2. Ecosystem-wide priorities and dependencies

1. **Qualify artefacts as consumers receive them.** Three repos independently found the same gap: Events never tests its installed wheel; Open Packs' only Charter proof can pass vacuously (#362); Doc Kitty's published facts lag reality. Core's #8363 install check is the fourth instance. This is one theme, not four tickets: each repo fixes its own, no shared machinery.
2. **Sequencing around Core's cut (the main cross-repo constraint):**
   - Open Packs' software-dev definition must be self-sufficient (P3) before Core stops reading capabilities from type-id tables.
   - Standing compatibility rule, not a date: every Core without the lifecycle transfer (R-1) refuses a pack that declares a lifecycle (FR-013, C-005). Open Packs must not ship one in the artefact users are directed to (C3) until a Core release reads it. No ruling needed.
   - Core's WP11 quick-start (C3) needs a released Open Packs artefact that loads in Core's reader.
3. **Governance-tooling gap (Operator, non-gating):** Open Packs is refused by RC9; Wayfinder has no activated charter, so every Op there (including all landings) runs without charter context. One ruling should cover both.

## 3. Capabilities and guarantees requiring preservation
- Core execution integrity: status fold and single read door, lanes, consolidation's gate-before-mutate, CAS rollback, approval stamps, origin freshness, review independence and attribution (adapted).
- Upgrade safety: incumbent-paths notice incl. `.kittify/doctrine/**`; archive member safety and atomic placement for the new Mission Type definition surface.
- Charter: deterministic resolution and consultation without a Mission; whole-pack registration semantics; empty-catalogue operation with no embedded governance; contract-first clients.
- Events: envelope, schemas, packaged conformance fixtures, record integrity, ordering and attribution; release provenance.
- Open Packs: digest-pinned Charter jar, pack-doctor round trip, release gate; the #432 content guard (extend, don't exempt).
- Moves without an owner: **the charter interview (D-6)** — about 8,900 lines deleted by Saving Grace; the Architect asked for it to be kept; no owner named.
- Moves: glossary pipeline and SPDD guidance to Charter/Open Packs (Wayfinder proposal §2.1 still says Core — contradiction).
- Disappears deliberately: decision inputs (#433 records the need), override tier, built-in pack, regen, macOS natives.

## 4. Can proceed independently now
Doc Kitty D1–D4; Events E1, E3; Charter H1, H2, H3-defect; Open Packs P2, P3 (conditional); Wayfinder W1; Core C1, C3. None of these is a new 4.0.0 gate except C1.

## 5. Should deliberately wait
Event Horizon/lifecycle work and Events 13 adoption; Events services' further investment; the interview successor build (until D-6 is ruled); starter preset (D-4); MCP and portals (Open Reach #97); shared workflows in .github; any milestone rebuild; C4 (after Saving Grace merges); moving the later "Core:" issues.

## 6. Decisions for the Architect / Operator (ranked)
1. **4.0.0 integrity bar, as a class:** is a defect that reports success while losing work a 4.0.0 gate? Core then triages candidates itself (#4963, #5905, #7830, #8238, #3926, #7121). (T043/#8353 is already in Saving Grace.)
2. **D-6 interview successor:** name an owner, or retire for 4.0.0 on the ruling (c) pattern. Time-bound: rule before Saving Grace merges (it deletes ~8,900 lines), or record that git history counts as preservation.
3. **ADR-0007:** does condition 4 gate 4.0.0? Record condition 1's status (Wayfinder vs Charter #804).
4. **B5 vs Charter ADR-0065 D3 — does it gate 4.0.0, yes or no?** Sources disagree (Wayfinder: blocks the standard install journey and through it A2; Charter: not a gate). Then: does foundation stop being built-in-level, or does Charter admit registering it?
5. **Events line (Operator):** 12.x for 4.0.0, with or without a fix branch.
6. **A2 wording:** does "actual released Charter" admit a pinned rc? (Evidence assumes yes.)
7. Operator, non-gating: governance tooling for Open Packs (RC9 refuses it) and Wayfinder (no activated charter).
8. Lower: Events services' standing; ADR-0008/0011 acceptance; Doc Kitty milestones and charter-amendment-in-feature-PR; Clear Bearings G1 record location; Second Nature record location.

## 7. Evidence, limitations, competing recommendations
- Each return used a squad of same-model subagents briefed by one session plus an opposed lens anchored on that session's draft. None is independent; the opposed lenses did materially change drafts (several recommendations cut or narrowed).
- Several sessions were refused GitHub API reads for repos not attached to them, so some cross-repo facts are relayed.
- Clear Bearings left no consolidated report; its conclusions were rebuilt from issue comments. G1 and Second Nature records not found.
- Nine Core issues: Charter's first return said "relocate per #361"; its addendum and Core's analysis then agreed on re-authoring, not transplanting.
- Charter "settle contract before Core pins" vs Core "land #8373 now": reconciled — pin is safe because the read isn't called; state the qualified rc.
- ADR-0089 status conflict: Open Packs return says Accepted 18 Dec; Saving Grace spec says Proposed.
- Wayfinder says B5/D3 blocks A2's install journey; Charter says not a gate (decision 4).
- Opposed review (one same-model subagent, read the draft; low-effort pass, did not load the charter review context) changed: lifecycle sequencing reframed as a standing rule; P3 re-anchored and made conditional; H1 moved off the 4.0.0 path; P4 and C2 no longer impose on Saving Grace; T043 removed from the decisions; governance-tooling moved to the Operator; condition-1 recording given to the Architect; D-6 time pressure stated. Its suggestion to drop the 'Depends on' line for moved Core issues was not taken: it records the Operator's worry, and only applies if issues move.
- No journey other than the Charter rc.6 run was executed in this operation.
