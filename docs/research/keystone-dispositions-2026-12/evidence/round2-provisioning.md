---
okf_version: "0.2"
title: "Keystone dispositions: charter model lens, D5 to D9"
description: "Where Charter states, enforces or assumes one relationship per pair, what can be deleted, and D6 and D9 in the schemas. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, keystone, clockwork]
related:
  - research
  - research/keystone-dispositions-2026-12
---

# Charter model and stewardship lens: D5, D6, D9 (extension of `provisioning`)

*Research evidence, 20 December 2026. The report of one delegate of the
Keystone squad's second round, on D5 to D9 (Charter model lens, D5 to D9, profile java-jenny), kept as it
was returned, except for the front matter and this note. The delegate was
started by the coordinating session with a written brief and is not
independent of it (same session, same model family); four of the five
delegates also carried their first-round context. Paths under `/home/user`
and `/tmp` are in the research container. The coordinating session's
reading, the claims it checked for itself and the disposition of each
finding are on the [findings page](../README.md), Part II.*


Profile `java-jenny`, read-only.

**Pins.**
- Charter `spec-kitty-charter@c1aa2a3bd`, which is `origin/main`. It is 21 commits past round 1's `888043014`, and
  PR #818 has landed.
- Charter `op/relationship-cardinality-investigation@d864b45a0`, the Op 01MA6DP2 branch.
- `open-packs@7965ea64`.
- `wayfinder@6a0f91b` (`origin/main`), and `research/keystone-d1-d4` (the round-1 synthesis).
- Charter issues #808, #452 and #516, read through `gh api`.

## 1. Profile loaded and what I applied

I reloaded both commands from `/home/user/wayfinder`: `agent profile show java-jenny` and
`charter context --action research`.

- **Initialization and boundary.** I am an implementer, and architectural decisions are outside my boundary. So I
  inventory code and record what each constraint does. Decisions go to §5 as questions.
- **DIRECTIVE_010.** Each finding traces to a decision record, or is marked undecided.
- **DIRECTIVE_043.** Where a whole defect class can be removed, I prefer deletion to adding another guard.
- **DIRECTIVE_044.** Where two copies of one rule exist, I name the one canonical authority.
- **DIRECTIVE_024.**
- **DIRECTIVE_056.** I name the guarantee first, then the mechanism.
- **Tactics.** I used acceptance-test-first only as a reading discipline: each guarantee is stated as an observable
  outcome. I wrote no code and applied no test tactics.
- **Constraint.** Core is cited only as evidence. I make no retain, adapt or retire judgements about Core.

## 2. Findings

Each finding is marked **F** (a fact I read myself) or **I** (an interpretation).

### D5. Where "one structural relationship per unordered pair" lives

1. **[HIGH] `charter@c1aa2a3bd:service/kernel/src/main/java/ai/speckitty/charter/kernel/domain/Relationship.java:24-37, 534-575`.**
   - **F.** `equals` and `hashCode` compare an *unordered* pair plus a pair class (`STRUCTURAL` or `TENSION`).
     `samePair` and `sameSlot` are the public forms of that identity. The relation, `when` and `rationale` are not
     part of identity. The class was written as a non-record on purpose, so that component-wise equality could not
     "silently break one relationship per slot".
   - **I.** This is the root identity. Every other copy below inherits from it.
   - **Recommendation.** Delete the overridden `equals` and `hashCode`, `sameSlot` and `PairClass`. Make
     `Relationship` a value whose identity is its authored content: (source, target, relation, `when`, `rationale`,
     qualifiers). This is ADR-0036's "every declared field is part of the value". Keep `samePair` only if some named
     rule needs it.
2. **[HIGH] `…/packs/application/RelationshipMerge.java:25-34`, called at `RelationshipRegistrationService.java:160`; contract `contracts/charter/paths/packs_packId_relationships.yaml:8, 51`.**
   - **F.** `PUT` upserts by slot, last write wins. If `B→A suggests` is sent to a pack whose registered shard holds
     `A→B requires`, the `requires` edge is *replaced*. The contract reports "replaced the one already registered in
     its slot".
   - **I.** Under D5 this is worse than a refusal. It silently discards a different proposition. It is the sharpest
     contradiction with D5.
   - **Recommendation.** Delete the slot upsert.
     - If the helper writes are retired (round-1 R1, synthesis Q2), the operation goes, and nothing replaces it.
     - If they stay, `PUT` adds a proposition, is idempotent on a genuine duplicate (finding 9), and never replaces.
3. **[HIGH] `…/application/RelationshipRemovalService.java:28-38`; contract `packs_packId_relationships.yaml:175-225`.**
   - **F.** `DELETE` takes an unordered pair, with `relation` optional. Without it, the edge of every pair class on
     the pair is removed.
   - **I.** Once multiples are legitimate, "the pair" does not name one proposition.
   - **Recommendation.** This falls with R1. If the helpers stay, a delete must name the proposition: source,
     relation and target at least.
4. **[MEDIUM] `…/kernel/domain/DoctrineGraph.java:17-21, 88-105`.**
   - **F.** `merge` drops an incoming relationship whose slot is already held ("first wins"). Its only callers are in
     `DoctrineGraphTest`: no production code calls it.
   - **Recommendation.** Delete `merge` and its test. This is the "D8 (charter)" referral in 01MA6DP2 §5, settled by
     deletion. Also correct the class doc ("a pair may hold one structural relationship").
5. **[MEDIUM] `RelationshipRegistrationService.java:172-186` (`stored`), `:190-203` (`refuseSecondTension`), `:270-302` (step-enhancement `sameSlot`); `domain/rules/GraphRules.java:57-63, 131` (`TENSION_CONSISTENCY`: `tension_duplicated`, `tension_orientation`).**
   - **F.** A tension is stored in a canonical orientation. A second tension on an unordered pair is refused, both at
     load and on `PUT`.
   - **I.** `tension` is symmetric by meaning (RelationRow `directed: false`). So a reverse tension that repeats the
     same reason is a genuine duplicate, and canonical orientation is a sound storage normalisation. But "at most
     one tension per pair" also refuses a *second, different* tension, for example the same pair in tension under
     two different conditions. D5 calls that a distinct proposition.
   - **Recommendation.**
     - Keep the symmetry: an orientation-insensitive duplicate check.
     - Delete the one-per-pair cap.
     - The step-enhancement check ("exactly one `enhances` edge", R-REL, FR-006) is a cardinality *justified by
       meaning*: an enhancement enhances one step. Keep it, keyed on relation and source rather than on slot.
6. **[MEDIUM] Served taxonomy. `contracts/charter/schemas/RelationRow.yaml:22-32` (`heldAs`, from `Relationship.PairClass`); KindTaxonomy.**
   - **F.** `heldAs` (`relationship` or `tension`) publishes the pair-class slot to consumers. The field
     description says a tension "stands beside the one structural relationship of its pair".
   - **Recommendation.** Retire `heldAs`. `directed` already carries the semantic fact, symmetry. Keep `directed`,
     `derived` and `endpoints`.
7. **[NONE, keep] `…/kernel/domain/EndpointTable.java`.**
   - **F.** It holds the endpoint *kinds* each relation may connect, per ADR-0064 d13. It holds no cardinality.
   - **Recommendation.** Untouched by D5.
8. **[HIGH] The structural half is not enforced anywhere. #808 (`gh api …/issues/808`, open).**
   - **F.** Charter refuses a second structural edge on a pair at no point: not at load, not in pack-check, not on
     registration. Reads already keep every edge.
   - **F.** Open Packs re-implements the rule in `tests/ci/test_graph_edge_identity.py`. Its baseline was emptied by
     curation.
   - **I.** D5 resolves #808 by *removal*. There is nothing left to enforce, so the rule should not be moved into
     Charter.
   - **Recommendation.** Reframe #808 as two pieces of work:
     - retire the residual slot machinery (findings 1–6);
     - retire Open Packs' Python copy.

     The question "producers consume Charter's pack-check" stays valid for the *named* semantic rules.
9. **[MEDIUM] What counts as a genuine duplicate. `pack-validation/…/roundtrip/MeaningComparator.java:209-228` (`duplicateEdges`).**
   - **F.** An existing function reports an edge listed more than once in its canonical form, all fields included,
     "as information". ADR-0036 compares edges as directed triples with all fields.
   - **I.** That is already the "genuine duplicate" test D5 asks for: the same authored content after normalising
     qualifiers, which are provenance. It needs no new validator.
   - **Recommendation.** Adopt it as the one definition. Keep it informational, or collapse such duplicates
     idempotently.
10. **[HIGH] Op 01MA6DP2's proposal (`op/relationship-cardinality-investigation@d864b45a0:.kittify/evidence/01MA6DP2RD7FN3B4ZFT0RN4WPN/evidence.md` §3–4).**
    - **F.** It recommended option (2), "at most one structural relationship per direction", and rejected (3), the
      directed triple. D5 explicitly says "do not replace it with a universal one-per-direction restriction".
    - **I.** D5 supersedes R3 (2) and goes beyond (3). Identity follows meaning, so even the same (source, relation,
      target) with a *different* `when` or reason can be two propositions. Several parts of the Op survive D5:
      - §1, the history: the semantic warrant was refuted on the day the rule was adopted, and "redundant" is
        drafting residue;
      - §2, which separates semantic redundancy, storage duplication and representation;
      - R2, cardinality is never collapsed on compose and never refused on activation;
      - the named-rule approach: `conflicting_relations`, cycle rules.
    - **Recommendation.** Cite it as evidence with its recommendation superseded. Its blocking condition 2
      (respecify PUT/DELETE) becomes moot if R1 is taken.
11. **[MEDIUM] Named semantic rules that already exist.**
    - **F.** `RefusalCode.java:102, 174, 190, 279`: `pack_dependency_cycle`, `enhances_cycle`, `override_cycle`,
      `specialization_cycle`. `RelationRules.java:70-85`: `conflicting_relations`, which refuses enhances+overrides
      from one source to one target.
    - **F.** There is no cycle rule for `requires`, `refines`, `scope` or `reconciles_tension`.
    - **I.** Each existing rule is justified by its meaning:
      - inheritance (`specializes_from`) and replacement (`overrides`) must ground;
      - "both adds to and replaces" is contradictory.

      These are D5's "justified by relationship semantics". Whether `requires` is a strict prerequisite, and so
      acyclic by meaning, is undecided.
    - **Recommendation.** Keep the existing rules. Add none until the meaning of a relation is ruled (Q-D5b). The
      walkers do not need them (finding 12).

### D5. Do the walks depend on at most one edge per pair?

12. **[MEDIUM, no blocker] The walks.**
    - **F, at the walk code:**
      - `ActionContextWalk.java:334-335` keeps `Map<Urn, List<Link>>` adjacency lists.
      - `Reachability.java:44-45, 88-97` keeps visited and seen sets keyed by place. Its doc says predecessors are
        recorded "before `GraphWalk`'s visited guard can pass over a second one", so a second edge is expected.
      - `EdgeIndex` keys by instance. #808 traces it at `EdgeIndex.java:130, 546` (charter@64aed44).
      - 01MA6DP2 §1 checked `ActionContextWalk.java:1247-1262` (visited sets).
    - **F.** These walks are multigraph-safe and cycle-safe by construction.
    - **I.** The Operator's qualification ("graph walking extremely difficult") does not arise.
    - **F, two places that do flatten:**
      - `EffectiveSet.java:380-395` (`suggestionsOf`): "of several suggesters, the edge of the smallest wins". It
        hides the other `when`/`reason` values and their provenance.
      - `CascadeRules` follows `suggests` without reading `when`, so a reciprocal pair pulls both artefacts.
    - **I.** Both are presentation and activation semantics, not walk feasibility.
    - **Recommendation.** No change to representation. Refer the two flattenings as Q-D5c and Q-D5d.

### D5. Open Packs: what was dropped or normalised away

13. **[HIGH] `open-packs@7965ea64`.**
    - **F.** Commits `b543170d` (#135) and `9ecabb3e` show the edits; `docs/changelog/CHANGELOG.md:1885-1892, 2280-2286`
      records them. 17 same-direction `requires`+`suggests` pairs were merged into `requires`, which "takes over the
      twin's `when` and `reason`".
    - **I.** This may have turned unconditional prerequisites into apparently conditional ones.
    - **F.** All 39 reverse-direction pairs were collapsed under a curation rule that ranks *kinds by authority*:
      paradigm > directive > procedure > tactic > styleguide.
    - **F.** The #425 reverse `suggests` edges were dropped before landing. 01MA6DP2's opposed lens counted 10
      companion-style reasons among 196 peer `suggests`.
    - **I.** The kind ranking is a methodological assumption created only to satisfy the pair rule. It is the
      entanglement pattern of handover §5.
    - **Recommendation.**
      - Retire `test_graph_edge_identity.py` and the ranking.
      - Recovering the dropped propositions is authoring work for Open Packs. It is not compulsory and not a release
        item. Where an edit moved a `when` onto a `requires`, the edit should be reviewed for changed meaning.

### D9. Project-authored governance

14. **[MEDIUM] What Charter already supports.**
    - **F.** `contracts/charter/scenarios/journeys/journey-11-human-reviews.feature:95-115` registers a
      `pack_level: project` pack from an archive through ordinary registration, with `depends_on` and a policy
      file. 25 scenario files use project-level packs.
    - **F.** `PackRegistration.level` (`schemas/PackRegistration.yaml:68-78`) admits `org | project`.
      `ReadOnlyLevel` (merged #818) refuses only `built-in`.
    - **I.** D9's "manual registration and activation of conforming independently authored material" is supported
      today. The level adds nothing that D9 needs.
    - **Recommendation.** No new capability. The D3 retirements in round 1 apply unchanged. Note one dependency:
      `registration/closure-faults.feature:280-300` has a project pack replace an org pack's open directive by level
      precedence alone. Under D3 that needs an explicit `overrides` edge (round-1 F4/Q2), so the scenario must be
      re-authored, and there is no loss of capability.
15. **[MEDIUM] #452 (open).**
    - **F.** Its single acceptance criterion is "a freshly synthesized `.kittify/charter-packs` registers through
      `POST /packs` unchanged". That is Core's synthesiser output.
    - **I.** D9 explicitly does not resurrect the synthesiser.
    - **Recommendation.** Close #452 as superseded by D9 and ordinary registration, citing journey-11. Do not copy its
      layout and translation criteria into any successor. If anything is wanted, it is an authoring guide for a
      conforming project pack, which is Open Packs' or a documentation matter.

### D6. Statement-level structure today

16. **[LOW] What the schemas hold.**
    - **F.** `contracts/charter/schemas/Directive.yaml` holds normative intent *per artefact*: `enforcement` ∈
      {`required`, `lenient-adherence`, `advisory`} (`packs/domain/Enforcement.java`).
    - **F.** Its statement lists (`integrityRules`, `validationCriteria`, `explicitAllowances`, `considerations`) are
      plain ordered strings with no force per statement.
    - **F.** `EffectiveGovernanceEntry.yaml:25-28, 177-187` already keeps three facts apart:
      - adoption (`state`, `required`);
      - the author's normative force (`enforcement`, "as its holder authored it");
      - applicability ("inapplicability … is no exemption").
    - **I.** That separation is D6's distinction, already realised at artefact level. Nothing is statement-level. The
      Javadoc wording ("How strictly a directive binds"; `REQUIRED`: "must be followed") overstates what the
      author's label can establish.
    - **Recommendation.**
      - Add no structure.
      - Close or defer #516 against D6, with a reopening condition: a concrete consumer journey that needs it.
      - Align the `Enforcement` Javadoc with the contract wording, as a documentation fix.
      - Wayfinder's open decision "Statement-level normative force" stays open. D6 defers it; it does not answer it.

## 3. Where my lens does not apply

- **D7 and D8.** Execution semantics, provider discovery and Core's machinery are out of scope, and the commission
  defers assessing Core's surviving machinery.
- **D5 on the Core side.** Its DRG multigraph and merge key (cited in 01MA6DP2 §1) are evidence only. I did not
  re-read them.
- **Relationship vocabulary.** D5 does not decide which relations exist or what each means. That remains Wayfinder's
  open "vocabulary of intellectual relationships".
- **Execution.** I ran no tests. The walk findings are traced code, not executions.

## 4. Records requiring qualification or supersession

**Charter, as evidence; Charter owns these.**
- ADR-0027: D1 and D4 are superseded by D5. Correct D2's "redundant". D2's upstream normalisation is retired, and its
  D3 discovery service was never built and has no reader.
- ADR-0028 D3 and ADR-0045 d1/d6/d7: the pair class and slot identity are retired. Keep tension symmetry.
- ADR-0036 §4, which states the per-pair identity: the edge value is the full authored content.
- ADR-0025 d1 ("a simple graph").
- The contract `packs_packId_relationships.yaml` and `RelationRow.heldAs`.
- #808: reframe it. #516: close or defer it. #452: close it.

**Open Packs, as evidence.** The changelog's #135 entries, `test_graph_edge_identity.py`, and the curation ranking
rule.

**Wayfinder.**
- ADR-0007, release condition 4 ("A route for a project's own governance material into Charter … Not met. Core's
  project-local pack was refused at registration", `docs/adr/0007-…md:357-368`). Under D9 the route is ordinary
  registration, which journey-11 already exercises. The evidence cited is a synthesiser output that D9 does not
  require. Qualify it as "met by the existing capability, pending qualification in the governed journey".
- Open decisions:
  - "Statement-level normative force": add D6's deferral and its reopening condition.
  - "The vocabulary of intellectual relationships": add D5's identity rule; the vocabulary stays open.
- **The round-1 synthesis.** Add D5 to the helper-write question (Q2). Retiring the helpers also removes the D5 write
  contract re-specification (findings 2–3).

## 5. Retirement candidates, gaps, questions, follow-ups

**Retire (delete, not replace).** Each item names the finding it comes from.
- `Relationship` slot equality, `sameSlot` and `PairClass` (F1).
- The slot upsert, and pair-addressed `DELETE` (F2, F3): by deletion with R1, or by re-addressing them.
- `DoctrineGraph.merge` and its test (F4).
- The one-tension-per-pair cap (F5).
- `RelationRow.heldAs` (F6).
- Open Packs' `test_graph_edge_identity.py` and its kind-authority ranking (F8, F13).
- Rescope #808 to retiring the slot machinery and Open Packs' Python copy; close #452; close or defer #516
  (F8, F15, F16).

**Genuine gaps.** I found none that requires new capability.
- The cascade ignoring `when`, and the `suggestionsOf` projection that keeps one suggester, are existing behaviours.
  Their semantics need a ruling, not machinery.

**Questions for architectural judgement.**
- **Q-D5a.** Is identity the full authored content, so that the same triple with a different condition is two
  propositions? Or is it (source, relation, target)? D5's "semantic meaning" points to the former. Finding 9's
  canonical form realises it.
- **Q-D5b.** Which relations are acyclic *by meaning*? Candidates are `requires` if it is a strict prerequisite, and
  `refines`. `specializes_from`, `overrides` and `enhances` are already ruled. The ruling is semantic, not driven by
  the walks.
- **Q-D5c.** Should the `suggests` cascade honour `when`? This was 01MA6DP2 R3.3, still open.
- **Q-D5d.** Should effective reads list every suggester with its provenance, or keep one documented projection?
- **Q-D5e.** May the helper writes be retired? This is round-1 Q2, now with D5's cost added.
- **Q-D9.** Is ADR-0007 condition 4 met by ordinary registration plus qualification? Or does it need a journey run
  under the 4.0.0 qualification, which D9 says should be "where practicable", not a gate?

**Recommended follow-ups (named, not commissioned).**
- **F-1: Charter, "relationship identity follows meaning".** One ADR superseding the records in §4, then deleting
  findings 1–6.
  - Entry: D5 accepted under ADR-0001, and Q-D5a answered.
  - Order it after or with the helper-write decision (Q-D5e), so that the write contract is not re-specified only
    to be retired.
  - Not a 4.0.0 prerequisite.
- **F-2: Open Packs, retire the pair test and the ranking.**
  - Entry: F-1's ADR is accepted. A Charter release that no longer assumes the slot is not needed, because Charter
    does not enforce the structural rule today.
  - Optional authoring work afterwards: restore reciprocal propositions where they carry their own conditions.
- **F-3: Charter issue hygiene.** Reframe #808, close #452, defer #516, each citing the disposition.
  - Entry: the Wayfinder contribution is reviewed.

## 6. Verdict

**D5: accept, with one refinement.**
- **Why accept.** The source agrees with D5:
  - the walks are multigraph-safe and cycle-safe already;
  - the structural rule is not enforced anywhere in Charter;
  - its semantic warrant was refuted when it was adopted;
  - the only active harm is the slot upsert, which silently replaces a different proposition.
- **Removing it is mostly deletion.** It is one identity class and its copies, plus a test in Open Packs.
- **Refinement.** "Genuine duplicate" should be the full authored content, which Charter's round-trip comparator
  already computes (Q-D5a). Explicitly supersede Op 01MA6DP2's one-per-direction recommendation.
- **Concession.** Tension symmetry, and the single `enhances` edge of a step enhancement, are justified by meaning.
  Both stay.

**D9: accept as stated.** Ordinary registration of a project-level pack is already in the contract scenarios.
- #452 should close.
- ADR-0007 condition 4 should be qualified, not pursued through synthesis.
- The D3 retirements from round 1 cover what remains.

**D6: accept.** Charter already separates adoption, the author's force and applicability at artefact level, which is
what D6 asks for.
- Defer #516 with a reopening condition.
- Fix one piece of Javadoc wording.
- Add nothing.
