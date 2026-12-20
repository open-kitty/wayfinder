---
okf_version: "0.2"
title: Open questions and undermodelled domains, December 2026
description: "A squad survey, at ee2beb5, of the open questions in Wayfinder and the domains it under-represents, ordered by consequence, with the opposed lens's dissent. Research, 19 December 2026. Evidence."
doc_status: draft
updated: 2026-12-20T00:00:00Z
type: Context
kind: Reference
tags: [research, open-questions, register, domains, survey]
related:
  - research
  - plans/open-decisions
---

# Open questions and undermodelled domains, December 2026

*Research evidence, 19 December 2026. A read-only survey of the open
questions in Wayfinder and of the domains it models thinly, taken at `main`
`ee2beb5` (after PRs #74, #80, #81 and #84 to #88). It decides nothing and
approves nothing: every "next step" is a suggestion, and approval belongs to
the Architect
([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).*

**Unit.** Op `01MA6GN3Q1J6XF2HDEMF90D06J` (researcher-robbie), commissioned
by the Root Dispatcher for the Operator. Its record is
[`kitty-ops/01MA6GN3Q1J6XF2HDEMF90D06J.jsonl`](https://github.com/open-kitty/wayfinder/blob/main/kitty-ops/01MA6GN3Q1J6XF2HDEMF90D06J.jsonl).
The record's evidence reference names a path in the session's scratch space,
which no longer exists; this page is that evidence.

**Squad** (procedure `adversarial-squad-deployment`, rc9 built-in copy; each
member loaded its profile and worked read-only in its own worktree):

| Member | Lens |
|---|---|
| researcher-robbie | Recent PRs #74, #80, #81 and #84–#88 |
| architect-alphonso | Undermodelled domains across the reference |
| reviewer-renata | Open questions outside the register, and the register's integrity |
| randy-reducer | Opposed lens: argued each item is settled, immaterial or a duplicate |

**Verification.** The orchestrating session re-read at source every item
ranked HIGH and every point on which members disagreed. Line numbers are at
`ee2beb5`. "OD" means
[`docs/plans/open-decisions.md`](../../plans/open-decisions.md). The open-packs
copy of the procedure was outside the session's reach, so the copy shipped
with Spec Kitty 4.0.0rc9 was followed.

## Since this survey

`main` moved after `ee2beb5`. The survey was not re-run, and no item below is
marked resolved here. These later changes appear, by their changelog
descriptions only, to bear on items in this page; read them before acting on
an item:

- [Landing confirmation ruling](../../changelog/2026-12-19-landing-confirmation-ruling.md)
  (19 December): a source record of the ruling ADR-0010 cites. Bears on 1.1.
- [Clear Bearings register reconciliation](../../changelog/2026-12-19-clear-bearings-register-reconciliation.md)
  (19 December): questions registered, decided entries moved, broken pointers
  fixed. Bears on Theme 5 and on the registration gaps throughout.
- [Provisioning and product composition](../../changelog/2026-12-19-provisioning-and-product-composition.md)
  (19 December): foundation-pack provisioning and five distinctions. Bears on
  1.2, 3.5 and 5.3.
- [Establishing governance with a team](../../changelog/2026-12-19-establishment-by-interview.md)
  (19 December) and the
  [G-11 dispositions](../../changelog/2026-12-20-g11-dispositions.md)
  (20 December). Bear on 3.1 (D-6) and 3.4 (R-6).
- [Rulings on outstanding decisions](../../changelog/2026-12-20-rulings-on-outstanding-decisions.md)
  (20 December). May bear on 1.3.
- [Front Door reach](../../changelog/2026-12-20-front-door-reach.md)
  (20 December). Bears on Theme 7.

## Headline

1. **The register is no longer "the one worklist" it says it is** (OD:29-30). The recent PRs keep their questions on their own pages, and these clusters of open questions are missing from OD:
   - ADR-0010's five open questions;
   - #85's seven reconciliation questions;
   - ADR-0007's "Not decided here" list;
   - #74's R-items;
   - the NFR-001 re-examination;
   - the unreadable-governance policy.

   At the same time, about five entries in OD's open sections are decided or have lapsed.
2. **Two authority records are missing.** ADR-0010 is Accepted under a cited "Architect's ruling of 18 December" on approval practice, and no context record holds that ruling. The Architect's 18 December answers on the governance transfer (#74) exist only inside a research page. Both bear on ADR-0001.
3. **Undermodelled domains:**
   - distribution and runtime guarantees (ADR-0010 has no home in the reference);
   - security, secrets and trust (zero mentions);
   - migration of authority from the incumbent;
   - contract evolution and versioning;
   - operational awareness and human interfaces.

   The opposed lens shows that several other apparent gaps are deliberate scope exclusions (see the dissent).

---

## Theme 1. Authority and the standing of records (highest leverage: ADR-0001)

### 1.1 [HIGH] ADR-0010 cites an approval ruling that has no source record
- **Where:** `docs/adr/0010-…md:33-34`: "under the Architect's ruling of 18 December 2026, the lander's recorded confirmation is sufficient for ADR-0001 §2".
  - Grep finds no context record stating that rule.
  - The nearest candidate is `docs/context/architect-commission-2026-12-18-living-blueprint.md:204`: "Retain the current landing arrangement provisionally…". It does not say that a lander's confirmation satisfies ADR-0001 §2.
- **Why it matters:** an Accepted ADR rests its acceptance on an untraceable ruling. This is the exact thing AGENTS.md and ADR-0001 guard against. It also sets a precedent for every later landing.
- **Blocks or affects:** the standing of ADR-0010; OD "Approval in Wayfinder beyond ADR-0001" (OD:968), which is now being answered by practice.
- **Next step:** Operator, ask the Architect for the source of the ruling, then record it as a context record or correct the ADR-0010 text. *Not registered.*

### 1.2 [HIGH] The Architect's 18 December answers on the governance transfer have no context source record, and one "leaning" conflicts with a Decided allocation
- **Where:** `docs/research/governance-responsibility-transfer-2026-12/proposal.md:546-563`. Answer 2 reads: "I am leaning on charter loads foundation pack by default, as an empty service is rather useless, no?" The page says its answers are "not Accepted in the sense of ADR-0001 until the Architect records them" (:566).
- **The conflict:** the Decided placement is in `docs/architecture/candidate-realisations.md:355-359`. The aggregator does "initiation of offering registration", and "Only the foundational pack is registered by default".
- **The gap:** no `docs/context/` record holds these answers ("Commit to rc9 → 4.0.0", "Wait for Charter", in-flight Missions, "re-authored, not salvaged"). Every other ruling of 17–19 December has one.
- **Why it matters:** it decides whether a bare Charter service is neutral or self-seeding, and who owns an installer that "nothing does today". It also feeds 4.0.0 sequencing.
- **Next step:**
  - Architect decision: service or aggregator seeds the foundation pack, and amend candidate-realisations.md if it is the service;
  - record the answers as a context record;
  - register it.

  *Not registered.*

### 1.3 [MEDIUM] ADR-0008 is Proposed, with a pending Architect choice, and claims items are on the worklist that are not
- **Where:**
  - `docs/adr/0008-…md:33` (Proposed);
  - :102-103: "Whether the record is revised to carry this before acceptance is the Architect's to say";
  - :389: "Whether state-transition management is ever extracted from Core";
  - :392-393: "They are listed on the worklist". The OD table at :899-911 has no extraction item.
- **Why it matters:** the decided direction of 17–18 December is gathered in a record that stays Proposed, and other records argue from that standing (transfer R-1, proposal.md:325). ADR-0010, filed later, was accepted at once.
- **Next step:** Architect decision (revise, or accept with a note); register the extraction item. *Partly registered (OD:913-915).*

---

## Theme 2. Operational history, legality and reconciliation (Event Horizon, #84 and #85)

### 2.1 [HIGH] An accepted interim risk sits against an explicit Architect guarantee, and the seven questions and the reopening trigger are not on the worklist
- **Where:**
  - `docs/research/reconciliation-event-2026-12/README.md:751-790`, seven Architect questions: is an approval consequential; may a fold-chosen provisional state stand (this decides K1 against K2/K3); one record or two; who validates authority; which arrangement declares convergence; when to reopen; scope S1/S2/S3.
  - The guarantee is in `docs/context/architect-direction-2026-12-18-reconciliation-research.md:79`: "Ensure that convergence does not come at the expense of silently discarding a consequential decision".
  - The interim risk was accepted at :89, "keep the design question open for when Core moves to Events 13".
- **Why it matters:** today a forced rejection can set aside a concurrent approval without trace. That is accepted only for the interim. The design alternatives were returned "before commissioning implementation". Nothing links the research from the architecture pages, and nothing records the trigger.
- **Blocks or affects:** Core's move to Events 13; the record-of-progression design; G3 across clones.
- **Adjudication:** the opposed lens is right that the questions are *parked* by the Architect's own selection. Robbie is right that the parking and its trigger are invisible to anyone reading OD.
- **Next step:** register one parked entry with its trigger ("Core moves to Events 13"). No decision is needed now. *Not registered.*

### 2.2 [MEDIUM] The lifecycle-representation precondition is misstated in OD and the roadmap
- **Where:**
  - OD:901 and `docs/plans/roadmap.md:372` say "Open. Relayed as in hand in Open Packs issue 412 … not verified".
  - `docs/context/architect-direction-2026-12-18-event-horizon-reconciliation.md:187-190` records Charter ADR-0089 as *Accepted* at `1c208edb`.
- **Why it matters:** this is the named precondition of the definition-driven undertaking ("Nothing can be definition-driven until it exists"). Readers will think nothing is met on Charter's side.
- **Next step:** update the row to say what remains (Open Packs #412; L-1 to L-7 not covered by ADR-0089). *Registered, but stale.*

### 2.3 [LOW] "Guards attach to transitions" is not in the reference
- **Where:** Robbie's finding. The direction was confirmed by the operator in the Event Horizon context records, and no architecture page states it.
- **Next step:** fold it into `decisions-and-operational-history.md` when it is next edited. *Not verified first-hand in full by me.*

---

## Theme 3. The Core–Charter boundary and the governance transfer (ADR-0007, #74)

### 3.1 [HIGH] ADR-0007, which is Accepted, names eight open decisions, and none is on the worklist; D-6 leaves a ruled capability without an owner
- **Where:**
  - `docs/adr/0007-…md:413-418`, "Not decided here": D-1b, D-3a, D-4 to D-9 and D-11.
  - `grep -c D-3a OD` returns 0.
  - Questions at `docs/research/operation-bring-down-the-house/findings.md:598-603`.
- **D-6** asks whether establishment by interview and synthesis is wanted, and where. Three things are true at once:
  - Charter is ruled deterministic (OD:313-321);
  - N2 says "Preserve and broaden synthesis as an intellectual authoring capability" (OD:537-538);
  - the research recommends "Not in Core".

  So the capability is ruled and has no owner. #74's R-6 asks the same question from the transfer side (proposal.md:321-332).
- **D-3a** (continue-or-refuse per project or per operation) is issue #83.
- **Why it matters:** the Saving Grace removal steps (about 78,000 source lines), 4.0.0 contents, and who carries establishment after Core's synthesizer goes.
- **Next step:**
  - register one entry indexing D-3a to D-11;
  - Architect decision on D-6 / R-6;
  - D-5 and D-7 may go to the maintainers.

  *Not registered (except D-3a, via issue #83).*

### 3.2 [HIGH] The policy for governance that cannot be read: the roadmap points to OD, and OD does not hold it
- **Where:**
  - `roadmap.md:229-232` names it an obligation before the compatibility commitment: "what a read says when part of the offering cannot be read (*Parallax*: the service refuses the whole answer, Core skips the file; neither is the standard)".
  - The pointer is at `roadmap.md:272`.
  - OD has no "unreadable" or "cannot be read" (grep).
  - The guarantee "never silently truncate…" is Decided at `docs/architecture/domain/charter-domain.md:403`.
- **Why it matters:** two components behave differently today, and the pointer makes the item look registered.
- **Blocks:** the compatibility commitment and the first increment's consultation path.
- **Next step:** register it, possibly with Parallax rows 4 and 7; then an Architect decision. *Not registered; the pointer is false.*

### 3.3 [HIGH→MEDIUM after adjudication] Does work in flight keep the definition it started with?
- **Where:**
  - OD:627-630 says "Decision required … whether work in flight keeps the recipe revision it started with".
  - ADR-0007 I-1 (`adr/0007:289`): "Record the consumed executable definition at Mission creation…", labelled "not architecture".
  - `docs/plans/charter-integration-dependencies.md:104-106`: "Intended: governance is live … Work in flight sees the change".
  - The 18 December direction (`architect-direction-2026-12-18-event-horizon-reconciliation.md:110`) says to distinguish the definition under which work was executed from the governance currently applicable.
- **Adjudication:** Renata reads three contradictory answers. Read together at source, they are consistent with the "told apart" reading: the *executable definition* is pinned (I-1) and *governance* is live. So the substance is close to answered. What is still open:
  - whether pinning is a guarantee (I-1 calls it not architecture);
  - whether it covers Work Package lifecycles now that D-1b makes them referenced definitions.

  The OD entry cites neither I-1, D-1b nor the 18 December direction.
- **Next step:** Architect confirmation that I-1 plus "governance is live" answers the entry, and whether pinning is a guarantee. Then reconcile the OD entry. *Registered, but stale.*

### 3.4 [MEDIUM] #74's R-1, R-5 and R-7 are unanswered
- **Where:** `proposal.md:321-332`. R-1: is the lifecycle transfer in 4.0. R-5: a governed project offline. R-7: profiles and dispatch with no provider. (R-6 is under 3.1; R-3 is issue #83.)
- **Next step:** Architect decision on R-1; R-5 and R-7 are probably Core's. *Not registered.*

### 3.5 [MEDIUM] "Ownership on the line between Core and Charter" is partly settled, and the remainder has no home
- **Where:** OD:809-814 ("Specific ownership decisions remain open for the domain-model discussion"). ADR-0007 §1 allocates five responsibilities (`adr/0007:136-159`).
- **The remainder:**
  - project-specific material (`roadmap.md:269`);
  - "the contents of a starter Charter" (`roadmap.md:273`);
  - asset-selection order (`roadmap.md:270`).

  These are held at "the domain-model discussion", which is no page or entry (grep finds it only in quotations). The starter Charter is the product default that closeout Q8 relies on (OD:796).
- **Adjudication:** Randy says ADR-0007 settles the entry. That holds for the allocation, not for those three named items.
- **Next step:** narrow the entry to the residue, cite ADR-0007, register the three items, and give "the domain-model discussion" a home or stop citing it as a location.

---

## Theme 4. Distribution, packaging and runtime guarantees (ADR-0010, #80, #81, #86)

### 4.1 [HIGH] ADR-0010 is Accepted and has no home in the reference
- **Where:**
  - Nothing in `docs/architecture/` or `docs/plans/` cites ADR-0010 (grep).
  - OD:1988 still lists "Packaging and deployment" under "Left to solution design".
  - Product composition is a Decided responsibility with no row of its own (`logical-architecture.md:395`).
- **ADR-0010's open questions to the Architect** (`adr/0010:210-237`), none registered:
  - Q1, what "qualified" means;
  - Q2, whether decision 3 covers every Java service or only Charter;
  - Q3, which OSes are supported;
  - Q4, Core D-5 "native first" is stale until Core amends it;
  - Q5, whether macOS is release-gating. Charter says "not gating" and Events #353 (relayed) says gating.
- **Adjudication with the opposed lens:**
  - Q3 is answered by decision 1 ("Each component's record states its platforms", :116-117).
  - Q4 is Core's action, not Wayfinder's.
  - Q1 and Q5 collapse into one question: does decision 5 ("how its JVM journey is qualified" is a component mechanic, :138-143) let a supported OS have a non-gating journey and still count as "qualified" under decision 1? That needs one Architect sentence.
  - Q2 is genuinely open (Randy concedes it).
- **Next step:**
  - Architect decision on Q2 and on the Q1/Q5 reading;
  - register both;
  - replace OD:1988's "Packaging and deployment" with a pointer to ADR-0010.

### 4.2 [HIGH] No home for service runtime guarantees, including the NFR-001 re-examination the operator asked for
- **Where:** `docs/context/architect-direction-2026-12-18-native-distribution.md:177-184`:
  - "revisit the rationale and applicability of NFR-001, the five-second startup requirement";
  - "Distinguish cold startup, operational readiness and request-response latency";
  - "Establish which guarantees are actually desirable".

  `grep NFR-001 docs/plans docs/architecture` returns nothing. The quality-attribute register has no performance, availability, security or portability entry (Alphonso's count of 13 QAs).
- **Why it matters:** the measured jar start leaves under 1 s of margin against 5 s (ADR-0010:169-170). Whether that matters depends on a requirement nobody owns.
- **Blocks:** the meaning of "qualified" (4.1); any revisit of native (ADR-0010 decision 4).
- **Next step:** research the quality attributes of a consumed service endpoint, then an Architect decision; register it.

### 4.3 [MEDIUM] Who starts Charter is stated two ways
- **Where:**
  - `docs/architecture/domain/charter-domain.md:270` and OD:320 say "Core-managed startup may remain a supported deployment arrangement".
  - The 18 December direction (native-distribution:181; quoted at ADR-0010:100) says "Core no longer installs, launches or manages Charter".
- **Next step:** Architect confirmation that the 18 December words supersede, then reconcile both pages. *Not registered.*

### 4.4 [LOW] #80's release-build questions (issue #82); nothing measured on a Mac
- **#80:** Q3 (what macOS users keep) is overtaken by ADR-0010 and the "Keep macOS, not gating" answer. Q1 (timeout margin) and Q2 (cache-off as guarantee or proxy) remain, and are component mechanics under ADR-0010 decision 5.
- **Mac measurements:** `native-distribution-2026-12/README.md:230` says "None of this has been run on a Mac". The Apple Silicon measurement proposed at :592-593 was never commissioned.
- **Next step:**
  - close #82 Q3 as overtaken (the issue-triage session);
  - Q1 and Q2 go to the component maintainers;
  - Mac measurement is research, and only if macOS is to be qualified.

---

## Theme 5. Register integrity (makes every other item findable)

### 5.1 [MEDIUM] Decided and lapsed entries sit in the open sections, against the register's own rule (OD:35-37)
- **Breaches:**
  - "Who holds the legality…" (OD:839, Decided 17 December) is under "Can wait for solution design" (OD:309);
  - "The senses of 'skill'" (OD:1047, Decided 19 December) is not a Front Door referral and is missing from that index table (OD:1009-1014);
  - "Commissioning practice" (OD:1074, Decided);
  - two lapsed entries (OD:1037, OD:1065);
  - D-L and the "initial integration responsibility" are still open at OD:332-333 and OD:393, though Q3/Q4 decide them at OD:794-795;
  - the COBOL scenario is "not yet described" (OD:343-345), but it is described at `knowledge-establishment-and-guidance.md:1395-1410`.
- **Superseded text still reading "Decision required"** (Randy): the pre-disposition legality text at OD:917-966 and the leakage alternatives at OD:1505-1529, settled by D-2/D-3 of 17 December.
- **Next step:** restructure. Move decided items under "Decided in direction, with a residue" and keep only the residues open. Curator work, no decision.

### 5.2 [MEDIUM] Broken registration of the first non-software consumer ("D-14")
- **Where:**
  - OD:833-834 points to "[D-14](#left-to-solution-design) still leaves open". That section (OD:1958-2002) has no such item.
  - The same pointer is repeated at `roadmap.md:134-135`, `strategic-direction.md:325-326` and `charter-integration-dependencies.md:287,336`.
  - The question survives only as a quoted bullet at OD:334.
- **Why it matters:** the composition experiment and any non-software consumer journey depend on it. Both Renata and the opposed lens confirm the problem.
- **Next step:** register it as an entry.

### 5.3 [MEDIUM] Parallel lists have drifted
- **The roadmap's §5 "Undecided" table** (`roadmap.md:262-277`) is a second worklist (see 3.5).
- **`strategic-design-conflicts.md:77-81`** still says "The Architect retained all nine as open design questions":
  - C-12 is overtaken (glossary.md:80);
  - C-09 is overtaken by the 17 December disposition;
  - C-23 is answered by glossary usage.
- **The four ownership distinctions** it relies on (`:84-89`: semantic ownership, decision authority, information stewardship, physical persistence) are defined nowhere in `docs/architecture/`. These underlie R-5's "specific ownership decisions".
- **`discussion-agenda.md:131-133`** presents Charter ADR-0053 `submachine` as Accepted, but L-2 replaces it.
- **Contradiction inside OD:** "Values, creeds and scores" is listed under "needs no architectural decision" (OD:1992), while V-A, V-C and referrals 8–9 put it to the Architect (Randy).
- **Next step:** mark the overtaken items; define the ownership distinctions or rule them unneeded (an Architect question); resolve OD:1992.

### 5.4 [LOW] Broken anchors into the renumbered roadmap
- **Where:**
  - `charter-integration-dependencies.md:81`;
  - `research/founding-solution-architecture/charter.md:131`;
  - `research/cartography/capabilities-and-realisations.md:138,292`;
  - `handbook/evolutionary-assessment.md:288`.
- OD's own anchors all resolve. This relates to issues #17 and #18 (the navigation check).
- **Next step:** link fixes.

---

## Theme 6. Underrepresented or undermodelled domains

### 6.1 [MEDIUM] Security, secrets and trust
- **Where:** "secret", "authenticat" and "privacy" each occur in 0 files under `docs/architecture`, `docs/adr` and `docs/plans` (verified).
- **What is registered:** identity (OD:683, under assurance claims) and technical permissions (OD:1996).
- **What is not:**
  - trust in offered packs and offerings;
  - secrets in delivery and release;
  - tampering with the record;
  - the Operator/Lander/GitHub identity distinction asked for at living-blueprint:204.
- **Why it matters:** the record is meant to be authoritative and the offering is community-built (#84). Neither has a threat model.
- **Next step:** research, a threat-and-trust survey scoped by ADR-0003. The opposed lens's objection is under the dissent.

### 6.2 [MEDIUM] Migration of operational authority from the incumbent
- **Where:** stated as a principle (`logical-architecture.md:645-652`) and as roadmap step 4, but not modelled. ADR-0008:388 adds "how existing records and their readers are carried over" as not decided.
- **Blocks:** retiring the incumbent machinery; Saving Grace's removal steps.
- **Next step:** research, then an ADR when the first cutover is in view.

### 6.3 [MEDIUM] Contract evolution and compatibility
- **Where:** a named QA tension with no model (Alphonso, `quality-attributes.md:191`). The Events half of "The contracts Core adapts to" (OD:741-743) still asks "who describes the Events contract" from 11–14 December sources. It does not reflect the 17 December disposition (Events protects form, identity, attribution, provenance, ordering, continuity) or ADR-0008.
- **Next step:** cross-reference the entry now; research a versioning and compatibility model before the compatibility commitment.

### 6.4 [MEDIUM] Coordination needs behind the relay burden (Living Blueprint)
- **Where:** the commission asks to "Return … any consequential unresolved architectural questions" (`architect-commission-2026-12-18-living-blueprint.md:159`). They landed only in `docs/handbook/discover-before-building.md:443-457`:
  - telling a named addressee (UCap-10);
  - durable coordination history (UCap-11).
- **Why it matters:** if they are not registered, the first mechanism that ships will settle them, against the delegate's "investigate … before selecting" (living-blueprint:206).
- **Next step:** register them; research through the provisional realisation, as directed.

### 6.5 [MEDIUM] Acceptance scenarios and operational awareness
- **Acceptance scenarios** (Alphonso):
  - three responsibilities have no scenario: who may decide, answering for an Undertaking, places to work;
  - the page says it "holds ten" but holds eleven;
  - it uses responsibility names from before 16 December.
- **Operational awareness:** at 143 lines it is the thinnest concern. It was last updated on 11 December, before the 18 December community-built-interfaces direction.
- **Next step:** curator and architect refresh; no decision.

### 6.6 [LOW] Recognised but thin, mostly by decision
- **Covered under 5.2:** the first non-software consumer.
- **Privacy and retention** of the operational record.
- **Multi-tenancy** and cross-organisational work.
- **Places to work** (environment provisioning): no page.
- **Strategic and higher-level coordination:** thin by the 11 December modelling-restraint direction.
- **Values and creeds:** contradicts itself (5.3).
- **Not undermodelled** (Alphonso and Randy agree): Charter (about 39% of domain lines) and Events/history. The imbalance follows where recent Ops went, not consequence.

---

## Theme 7. Lower-consequence residues
- **Senses of "skill":** decided. The residue (Charter #807 reconciliation, a referral to Core) is registered at OD:1047-1062. Two loose ends:
  - the "relationships investigation" it mentions is never identified (possibly OD:1292);
  - the Open Packs referral is not on OD.

  Next step: none beyond a pointer.
- **Front Door / trial E:**
  - whether to file the Core findings is "the operator's question" (`evidence/trial-e-2026-12-19.md:100`);
  - design §8 item 6, the DIRECTIVE_053 versus Cloud Kitty standing-orientation divergence, does not lapse with the Receptionist;
  - trial E did not test whether a contributor finds Wayfinder on their own when an objective turns on architectural intent.

  Next steps: Operator decisions on the first two; research on the last. The first two are deliberately kept off OD (OD:998-1000).
- **Front Door referrals 1–2** (orientation as a concept; entering versus resuming): Randy argues they are answered in substance by the front-door answers (:72, :81). That is plausible, and I did not adjudicate it.
- **A handbook question already answered:** `handbook/evolutionary-assessment.md:335-336` is answered by closeout Q6 and `candidate-realisations.md:339-359`.

---

## Suggested order for the Operator

**Decisions to put to the Architect** (one batch):
1. The source of the 18 December approval ruling (1.1).
2. Foundation-pack seeding, service or aggregator (1.2).
3. ADR-0008: revise or accept (1.3).
4. D-6 / R-6: who owns establishment by interview (3.1).
5. The unreadable-governance policy (3.2).
6. Is I-1 pinning a guarantee (3.3).
7. ADR-0010 Q2, and the Q1/Q5 reading (4.1).
8. Who starts Charter (4.3).

**Curator Op, no decisions needed:**
- register the missing clusters (2.1 as parked, 3.1, 3.4, 3.5, 4.1, 4.2, 5.2, 6.4);
- move decided items out of the open sections (5.1);
- refresh the stale rows (2.2, 6.3);
- fix the drifted lists and anchors (5.3, 5.4).

**Research:**
- runtime guarantees and NFR-001 (4.2);
- security, secrets and trust (6.1);
- migration of authority (6.2);
- contract evolution (6.3);
- relay-burden coordination needs (6.4).

---

## Dissent: the opposed lens (randy-reducer)

Randy's case, at its strongest:
- **About a quarter of OD's open entries are settled, blocking nothing, or counted twice.**
  - Settled: Core/Charter ownership by ADR-0007; D-L by closeout Q4; the pre-disposition legality text by D-2/D-3.
  - Lapsed or decided entries filed under "Referred".
  - Nine matters counted two or three times.
  - Six "Candidate answer recorded" entries that by their own text wait for a first consumer.
  - The 14 December referrals 4, 6 and 8–11, which by their own text are "not now", "a confirmation" or "about words".
- **#80 and the native-distribution questions** are answered by ADR-0010 decision 5 and Option C, so they need pointers, not decisions.
- **The reconciliation questions** are parked by the Architect's own selection.
- **Most apparent domain gaps are deliberate:**
  - ADR-0003 scope;
  - ADR-0009 (discover the capability first);
  - "outside this reference" (OD:679) for release and CI;
  - "No Value Realisation domain" (7 December);
  - the deferred core/supporting/generic classification;
  - the 11 December modelling-restraint direction;
  - Front Door's "absence of a demonstrated need".

  On that reading, security and migration are solution-design matters until a consumer needs them.

**Where I upheld the dissent:**
- 3.5 is narrowed to a residue.
- ADR-0010 Q3 and Q4 are not open for Wayfinder.
- 2.1 is recorded as parked, not as a decision due.
- Charter and Events are not undermodelled.
- Much of Theme 5 is cleanup, not open questions.

**Where I overruled it:**
- **1.1:** Randy agrees it cannot be argued away.
- **5.2:** Randy agrees.
- **Parked or delegated still needs registering.** Purpose before proxy: the register's guarantee is findability. An item that is parked with a trigger, or delegated to a component, still has to be findable from OD, and the reconciliation guarantee (2.1) has an accepted live risk.
- **4.2 is not merely solution design.** The operator explicitly asked to "establish which guarantees are actually desirable". That is a quality-attribute question for the reference.
- **Security (6.1)** is out of scope only if ADR-0003 says so. Neither Randy nor I found a passage that excludes it. Overturning evidence would be such a passage, or an Architect ruling.

**Randy's concessions (genuinely open and consequential):**
- recipe revision in flight (3.3);
- the standing of the Charter service's design as the intended contract;
- principle identity, relationship vocabulary and statement-level force (OD:1228-1400; these precede Charter D.1);
- lifecycle representation (2.2);
- #83 / D-3a;
- ADR-0010 Q2;
- the approval ruling (1.1);
- the D-14 pointer (5.2).

## What could not be verified
- Anything in other repositories is relayed through Wayfinder's records only:
  - Events #353 (macOS gating);
  - Charter ADR-0089 and ADR-0090 at source;
  - Open Packs #412 and PR 425;
  - Charter #807;
  - Core's D-5 and whether Saving Grace already implements I-1 or decided D-4 to D-9.
- The open-packs copy of the squad procedure, which is outside this session's scope; the rc9 built-in copy was used.
- #84's own diff: one worktree clone was shallow, so files were read as they stand at `ee2beb5`.
- Issue texts #82 and #83 beyond their titles.
- The 18 December approval ruling (1.1): absence was established by grep, so a record under unusual wording could exist.
- Item-by-item tracing of `research/activation-authority-records.md:192-204`, and of Parallax rows 4 and 7 against OD (keyword match only).
- Randy's per-item claims on the 14 December referrals and the "Candidate answer recorded" entries: spot-checked, not all re-read.
- `spec-kitty charter context` returns "missing" in Wayfinder (no `.kittify`, by design). Each delegate loaded its profile's directives instead.

The four members' reports are kept as written in [squad reports](./squad-reports.md).
