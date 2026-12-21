# Opposed review of the Operation Clockwork draft

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

Reviewer: delegate session, profile `randy-reducer` (loaded with `spec-kitty profiles show randy-reducer`, RC9). Read-only; nothing edited, committed or pushed. Draft reviewed: `docs/research/operation-clockwork-2026-12/{README,external-systems,commission}.md` (untracked, branch `research/operation-clockwork-2026-12`), against Wayfinder `main` at `cda6c10`.

**My bias.** The profile is built for reduction: "remove only redundancy that evidence shows is redundant". It pulls me towards "this should be shorter or should not exist". Where a finding is driven mainly by that pull I say so. Where I tested a claim and it held, I say so in one line.

**My independence, assessed as the dispositions of 20 December ask.** Same model family as the author; commissioned by the author; briefed with the draft and with a list of attack points (a)–(h) that the author chose. My framing therefore depends on the author's choice of where to look. I went outside the list where the sources led (findings B1, B2, S7). I read the Wayfinder sources, Keystone, the dispositions and parts of the external clones myself.

---

## Findings

### B1. The "fourth row" is not a silence: Decided rules already govern what happens when a performer stops, and the draft never cites them

**Severity: BLOCKING**

**Passage.** Short answer: "The reference has statements on the first three and is silent on the fourth." §4.3, the table's fourth row: "**No statement.** … Nothing addresses activation, capacity, the lifetime of a performer or the durable state of a run." §4.4 item 7: "The lifetime of a performer … The glossary says only that a Dispatcher is 'An actor, not a session.'"

**Argument.** The fourth row explicitly includes "what happens to the one that stops" and "the lifetime of a performer". Wayfinder has **Decided** rules on exactly that, and further page text on performer lifetime:

- `docs/architecture/domain/work-packages-and-execution.md:237-249`, "Silence, takeover and exclusivity", **Decided** (answers of 12 December 2026): "1. Silence establishes nothing. … 3. Ending someone else's attempt is an explicit, attributed decision by whoever allocated it, else the accountable party. 4. A taken-over attempt's late effects are refused or arrive as conflict, never as progress. 5. Work that cannot be repeated needs enforceable exclusivity." The Candidate application follows at lines 251-275: "Observing is not ending", "closing attempts by age alone is no more than that", attempt standing, "While it cannot ask, it makes no irreversible effect".
- Same page, lines 190-206: "An actor may be replaced, a sitting or session restarted … none of these creates a new Work Package"; "The work's progress is not the sitting's. A sitting or session that ends has not finished the work. Work that waits for a decision does not need anyone kept waiting with it." That is a statement on performer lifetime, and it bears directly on Kestra's paused execution that "keeps its concurrency slot" (external-systems.md:148).
- `placement-and-lifetimes.md:87-88`: "Who works where, and how many at once, is execution topology", placed beside placement and storage as independent, which reads as a deliberate assignment of capacity to realisation, not as an omission.

The inventory delegate missed these (its report lists only the "Replacing a coordinator" bullet from that section, `wayfinder-inventory.md:86`). The draft then raised the omission to a short-answer headline. As written, the record tells the Architect that Wayfinder is silent on a matter where it holds five Decided rules.

**Instead.** Remove "silent on the fourth" from the short answer. Split the fourth row: performer stopping, takeover and repetition are **Decided** (cite the five rules); capacity is assigned to execution topology (page text); activation and the durable state of a run in flight are left to realisation and to observation under ADR-0009 and the Living Blueprint direction. Then re-test the instrument conditions against the five rules (B2).

### B2. The "conditions an instrument may and may not do" are not all restatements of Decided statements; two lines conflict with Decided or Candidate text, two add new rules, and the table contradicts the draft's own row 1

**Severity: BLOCKING**

**Passage.** §4.3: "Each line below restates a Decided statement or a candidate invariant for the case of an external instrument." Short answer: "What any instrument may and may not do can already be said from Decided statements. It may start, time, bound, retry and observe." C7: "The conditions in section 4.3 are sufficient to judge any future instrument … No new rule is needed."

**Argument, line by line.**

- **"may … retry".** A retry is a further attempt after an ending. Deciding what follows an ending is operational coordination's: "Decide what follows each ending. … resume, reassign, change the Work Package or abandon it" (`operational-coordination.md:96-104`). Decided rule 5 says "Work that cannot be repeated needs enforceable exclusivity", and rule 3 makes ending someone's attempt an attributed decision of the allocator. Kestra's worker recovery is "at least once" (external-systems.md:157-160). An instrument that retries or resubmits on its own is precisely what these rules constrain. The draft offers "retry" as a permission derived from Decided text; the Decided text points the other way unless the retry is itself a configured decision of whoever coordinates. Likewise **"time, bound"**: a timeout that kills a run ends an attempt, which rule 3 reserves to the allocator or the accountable party.
- **"decides no transition of ours".** The draft's own table two paragraphs earlier lists the Spec Kitty CLI and "a dispatcher session" in row 1, "Interpreting a definition and deciding what follows". Both are instruments in the addendum's sense. Wayfinder says the opposite of a ban: operational coordination may be realised by "Existing tools, external services, human practices, configuration and custom software" as "equally legitimate realisations" (`domain/README.md:416-420`), and what it reserves is the *decision right*: "The software that executes a transition does not hold the decision right" (`operational-coordination.md:174-177`). What is ruled out is a *second, duplicate* definition ("generated duplicate state machines", ADR-0008, `operational-coordination.md:170-172`), not an external realisation of coordination that interprets the authored one. So the line, as worded, is a new rule against external realisations of coordination, presented as a restatement.
- **"does not stand compulsorily in between … Work must remain doable without it".** ADR-0009 says agent-performed realisations are accommodated "without presupposing compulsory mediation by a dedicated orchestration service" (`adr/0009…md:142-144`). That is a statement about what the architecture presupposes, not a prohibition on an environment that chooses to mediate all its work through one tool. The related disposition objects to "*unnecessary* compulsory mediation" (`open-decisions.md:2242`). ADR-0009 step 7 explicitly allows extraction into "deterministic software or … another durable realisation". "Work must remain doable without it" is a new obligation.
- **"carries our references through"**. No Decided statement is cited for it. The cited phrase "a component owns" its technical contract says who owns the contract, not that an instrument must carry our identifiers. The nearest support is page text "Logical associations survive placement" (`placement-and-lifetimes.md:96`). It is a reasonable design wish and a new rule.
- **Held, with qualification:** "reports; it does not accept" (INV-09, and "What a performer reports is evidence", `operational-coordination.md:104`); "keeps its own state names to itself" (Decided, `operational-coordination.md:164-166`); "is not a second record of the same fact" (INV-03 is Decided, `invariants.md:107-120`, though it permits derived copies "where useful", so the line should say "not a competing authority", not "not a second record").

C7's claim of sufficiency is therefore unsupported: the set misses the five Decided silence-and-takeover rules, which are the ones an orchestrator is most likely to break.

**Instead.** Retitle the table "a reading, partly new". Mark each line Decided-restatement / Candidate-restatement / new. Reword "decides no transition" to "holds no decision right, and holds no second definition". Replace "may retry" with "may retry only as a decision of whoever coordinates the work, and never work that cannot be repeated". Drop C7, or reduce it to "these lines are a starting checklist".

### B3. The "four corrections to the addendum" mostly correct things the addendum did not say

**Severity: BLOCKING** (it is in the short answer, which the Operator will read first, and it misdescribes the Operator's input)

**Passage.** Short answer: "Four corrections to the addendum's descriptions".

**Argument.**

- **Studio.** The addendum says Studio is "Relevant to interfaces that consume Charter definitions and Events records" (commission.md:86-88). It does not say Studio consumes them. "Studio consumes neither Charter nor Events" corrects a claim nobody made. "Its tree calls itself `kitty-mission-ui`" is not a correction of anything; the addendum named the repository by its URL.
- **Kestra.** The addendum said Kestra "forbids recursive references". Kestra's own documentation says: "Recursive flows are not supported. A flow cannot call itself directly or indirectly; any cycle makes the flow invalid" (kestra-docs `05.workflow-components/10.subflows/index.md:26`, checked). The addendum reported Kestra's documentation accurately. The finer behaviour is in a development-head source file (`FlowService.java:884-892`, checked; the clone is a single-commit shallow clone at a commit that is not a release, so whether that behaviour has ever shipped is unknown). That is Kestra disagreeing with itself, not the addendum being wrong.
- **Muster.** The addendum said Muster does "static and behavioural qualification of agent artefacts, including Spec Kitty profile validation". Both are true of Muster as a whole. "Static only for profiles" narrows; it does not correct. The schema drift is a new finding, not a correction.
- **Garrison.** See S1: the "opposite" claim rests on a narrow reading of "these resemble our dispatchers and landers".

**Instead.** Call them "refinements and new findings", and lead with the genuinely new ones: Muster's code-pinned schema differs from RC9's; Studio's contract fixes the incumbent's lanes as closed enumerations; Kestra's documentation and development source disagree on cycles.

### S1. Garrison is not "the opposite" of Cloud Kitty; on the evidence of the draft itself, it has the same shape

**Severity: SUBSTANTIVE.** Unfair to an external system and to the addendum.

**Passage.** Short answer: "Garrison is the opposite of our dispatchers and landers on performer lifetime, not a resemblance." external-systems.md:231-243.

**Argument.** In the addendum, "These resemble our dispatchers and landers" follows a list of seven aspects (activation, lifetimes, capacity, durable state, scoped environments, MCP, operator observation). The draft reads "these" as performer lifetime alone. On lifetime, Garrison has a long-lived supervisor (`garrison/README.md:107`, "single Go binary. Holds a dedicated LISTEN …") that starts ephemeral agents which do not talk to one another (`ARCHITECTURE.md:118-120`). Cloud Kitty, as the draft itself describes it in §4.5, has a dispatcher that "outlives both", a persisting session, and delegates that "ended when they reported" and did not see one another's work (§3). That is the same shape. The difference is that Cloud Kitty's *landers* are long-lived, persistent per-repository sessions (`operation-living-blueprint-2026-12/README.md:122`), and that coordination runs through messages and the operator instead of a database. Living Blueprint also records the lander failures (merged while `docs-build` was queued; claimed before checking mergeability; lines 180-182) that event-triggered, deterministic activation of the Garrison kind is designed to prevent. On those aspects, the addendum's "resemble" holds better than the draft allows.

**Instead.** "Garrison's supervisor-and-ephemeral-agents shape resembles the dispatcher-and-delegate part of Cloud Kitty. It differs from the long-lived landers, and it coordinates through a database where Cloud Kitty coordinates through messages and the operator."

### S2. The inclusion/invocation distinction is weaker than presented, attacks a position nobody holds, and "judgement is the bound" confuses legitimacy with termination

**Severity: SUBSTANTIVE**

**Passage.** §4.2 table and consequences; C4; short answer bullet 3.

**Argument.**

- **"Inclusion cannot be circular" is false in general.** A definition that *references* another (the draft's own example: "A Mission Type referencing a lifecycle definition") can be circular and still resolvable, as recursive types and grammars are. Only textual expansion (copying in) of a cycle fails to terminate. The row lumps "made up of, extends or references" together, and they behave differently.
- **"Invocation" is just instance recursion again.** A step that "calls for a further pursuit" produces a new instance. The draft's invocation column is the addendum's "recursively composing undertaking instances". The draft says the line "is not quite where the addendum puts it", then redraws it in about the same place under new names.
- **Strawman.** "A blanket rule against recursive references in definitions would forbid something the domain intends." Nobody in the commission, the addendum or Wayfinder proposed such a rule.
- **Authority is not a bound.** That an actor is *entitled* to establish the next pursuit says nothing about whether the chain *stops*. In an agentic arrangement the "actor exercising judgement" is often an agent with delegated authority, and its judgement is exactly the unbounded mechanism. "Capability is not authority" (`work-packages-and-execution.md:553`) is about legitimacy, not termination.
- **Already in Wayfinder.** Design session 6.5 asks "Where do restrictions on depth live", answered by Q-13: "restrictions on hierarchy, as policy, may name Charter as their holder" (`design-sessions.md:398-401`). Session 2.5 asks "Who notices a definition that cannot work?" (`design-sessions.md:234-236`). AS-03 leaves cycle prevention to solution design. Kestra's depth limit adds an example, not a lesson. Q4 and Q5 restate 2.5 and 6.5 without citing them.
- **Premature by the draft's own reckoning.** No Mission Type invokes another today. The definition format is an open matter (Keystone D8), and C4 itself says it belongs to the future definition-driven undertaking "not before it".

**Instead.** Reduce §4.2's definitions half to a paragraph: Kestra separates static cycle refusal from run-time depth limits; Wayfinder already holds the corresponding open questions (2.5, 6.3, 6.5, AS-03); nothing to add before the definition-driven undertaking. Drop Q4 and Q5, or fold them into a pointer to those design-session questions.

### S3. C3 relocates the tension into an open question instead of reconciling it, and strains the Decided definition of Undertaking

**Severity: SUBSTANTIVE**

**Passage.** §4.2: "*Is it an Undertaking?* Only if someone with the authority to establish an Undertaking established one. … On this reading the critical review's objection is met without forbidding nesting." C3, Q2.

**Argument.**

- **The criterion depends on an open question.** "Someone with the authority to establish" is UK-57, which is **Open**: "who is authorised to amend or establish one" (glossary snapshot, `research/clear-deck/glossary-as-at-173498b.md:102`; UK-57 sources at `open-decisions.md:625`). UK-58 ("what is and is not an Undertaking") is also Open. C3 does not answer the worklist item; it turns it into UK-57 plus UK-58.
- **It strains the Decided definition.** The definition reads: "An Undertaking represents the pursuit of an objective within an established scope" (glossary:79, **Decided**). A delegated pursuit of a Work Package's intended outcome, within a scope the delegator set, fits that wording. C3 creates a class of pursuits that pursue an outcome within a scope and yet are not Undertakings, because of *who* started them. That is a new criterion (legitimacy of origin decides kind), not a reading of the definition.
- **It runs against the page text, and against an earlier reading.** The domain pages say "A Work Package may be fulfilled through a further Undertaking" (`work-packages-and-execution.md:534`; `operational-coordination.md:89`). The Untangled Kitty reconciliation proposed the opposite reading: "what a Work Package delegates to is a further Undertaking" (UKR-11, `untangled-kitty-reconciliation.md:3278`). The draft cites neither as a counter-reading.
- **"Attempt-like" is a hedge.** A delegated pursuit with Work Packages and several attempts of its own is not an attempt. What the delegating Work Package sees, evidence and not fulfilment, is INV-08's last sentence restated (`invariants.md:186-191`).
- **Already in Wayfinder:** the glossary already defines "delegated pursuit" (glossary:103).

**Instead.** Present C3 as one of at least two readings, beside UKR-11's, and say that it depends on UK-57. Do not say the critical review's objection is "met".

### S4. §7's D8 "precondition" contradicts the draft's own recommendation

**Severity: SUBSTANTIVE**

**Passage.** §7, D8 row: "Until those semantics are published definitions, 'different execution instruments under one model' holds for direct invocation and not for Mission Types: only Core can run them. This is the precondition for most of what the addendum imagines."

**Argument.** Keystone's sentence concerns a consumer that wants "To execute Missions as Core does" (keystone note, lines 287-290), that is, a replacement for Core in row 1. The draft's own position (§4.3) is that an instrument should "take the fourth row and leave the first", and its preferred Kestra option is a flow "whose task invokes an existing capability (a session, a command …)". An instrument that starts and watches Core needs no published step semantics: it calls Core. D8 is a precondition only for the option the draft calls "hard to sustain" (relationship 3). The sentence also rests Wayfinder-level reasoning on incumbent evidence: Saving Grace's lane-a inferring `code_producing` from a step named `implement`.

**Instead.** "D8 is a precondition for any realisation of Mission execution other than Core's. It is not one for an instrument that starts and observes Core."

### S5. §5's "contracts problem" generalises from one organisation's two repositories, and misdescribes what they depend on

**Severity: SUBSTANTIVE**

**Passage.** §5: "Two of the four already depend on shapes that are not such contracts. … Each is a consumer that has had to guess which of our shapes will hold."

**Argument.**

- **The sample is one source.** Muster and Studio both sit under `Ocelle-HQ`; Muster shares its package scope with Garrison. That is one origin, not "two of four".
- **Studio depends on a published contract.** Studio pins `spec-kitty/spec-kitty`'s own `contracts/mission-status` at `main` (`studio/contracts/spec-kitty/PIN.json`, `infoVersion: 1.0.0-SNAPSHOT`). Its packages come from the `spec-kitty` organisation's registry (`studio/README.md:10-12`). That is a published Spec Kitty contract, not a guessed shape. No evidence was gathered that it has changed since the pin.
- **Muster's pinning is deliberate, and good practice.** It uses a SHA-256 allow-list (`muster/src/adapters/spec-kitty-profile/schema.ts:51-61`). The fault, if any, is the lack of an update path, not guessing.
- **The other two systems show nothing about contracts.** For Kestra and Garrison, what an instrument would depend on is the CLI's command line and exit behaviour.
- **It restates Keystone.** The general point, that the incumbent's published contracts are not yet the intended ones, is Keystone's D1.

**Instead.** Replace with the sharper, real finding (S7) and drop "the main thing the four systems show about us".

### S6. "Take the fourth row and leave the first" is not cleanly achievable for Kestra, by the draft's own evidence

**Severity: SUBSTANTIVE.** This is also the addendum's "keep … apart" assumption, which the draft let pass unexamined.

**Passage.** §4.3: "take the fourth row and leave the first". external-systems.md:170-177: "yes for timing and plumbing, no for meaning".

**Argument.** Kestra's concurrency limits, retries, timeouts, pauses and triggers are declared *in a flow* and attached to tasks. "Whatever it runs must be wrapped as a flow and a task" (external-systems.md:130). The plumbing comes only through the semantics carrier. The same holds for Garrison, whose activation, capacity and memory are "strong[ly]" bound to ticket rows (external-systems.md:221-227). The addendum's instruction to "keep domain responsibility, logical capability, implementation and deployment apart" assumes an external tool can be assigned to one layer. Both orchestrators span all four. The draft's four-row split is itself a mix of logical rows (1, 2) and deployment rows (3, 4).

**Instead.** State that any use of Kestra or Garrison means writing a minimal row-1 artefact (one flow with one task; one ticket route) that must be kept free of our lifecycle. Say that this is a discipline to maintain, not a separation the tool provides.

### S7. The strongest available conclusion was buried: a published Spec Kitty contract already conflicts with a Decided Wayfinder statement

**Severity: SUBSTANTIVE.** Too timid.

**Passage.** external-systems.md:407-432; Q8.

**Argument.** Spec Kitty's own Mission Status contract (vendored in Studio from `spec-kitty/spec-kitty` `contracts/mission-status`) fixes "nine status lanes, five phases in a fixed order … as closed lists". Wayfinder has **Decided** that "Neither Charter, Core nor Events owns a mandatory universal lane vocabulary" (`operational-coordination.md:164-166`). That is a published incumbent contract in direct tension with a Decided statement, and every dashboard or desktop built on it inherits the closed list. It is the most consequential and least speculative thing in the evidence. The draft frames it as a question about Studio ("is that contract an intended one") ranked eighth of ten.

**Instead.** Make it a finding in the short answer, addressed to Core's contract owner, with Studio as the evidence that consumers already build on it. Caveat: what `main` of `spec-kitty/spec-kitty` holds today was not checked by me or, as far as I can see, by the draft.

### S8. The "three relationships" were accepted as alternatives and as exhaustive; they are neither

**Severity: SUBSTANTIVE.** This challenges the Operator's assumption; the draft let it pass ("The three relationships are alternatives").

**Argument.**

- **Not alternatives.** "Reference" costs nothing and is implied by the other two: nobody supports or adopts a system without reading it. The column 1 cells in §5 say "Sound" for all four systems, so the column distinguishes nothing.
- **Not exhaustive.** Missing are:
  - *no relationship*: the honest answer for Garrison as an instrument, and arguably for Studio;
  - *consumer of ours*: the inverse relationship. Muster and Studio do not offer us anything to use; they depend on Spec Kitty's schema and contract. The question they raise is what we owe consumers, which none of the three relationships asks;
  - *alternative someone else chooses*: Wayfinder already says external services are "equally legitimate realisations", so an environment may pick Kestra without any relationship being declared by us.

**Instead.** Say in the record that the framing fits Kestra and Garrison and misfits Muster and Studio, which are consumers of Spec Kitty artefacts. Note that relationship 1 is not an alternative to the others.

### S9. §4.2's "the Decided statement about two named levels and the Candidate statement about no levels do not yet meet" manufactures a tension

**Severity: SUBSTANTIVE** (the draft presents its own reading as a gap in Wayfinder)

**Argument.** D-1's "Mission-level progression and Work Package progression need not share an identical state machine" concerns lifecycle *definitions* for two different things: the arrangement and its Work Packages. These are not organisational levels. INV-08 concerns *work semantics*. Wayfinder joins them explicitly: progression has a shared minimum in "ordinary words, not a state model", and "A configured lifecycle … is one way to elaborate them" (`work-packages-and-execution.md:225-230`). For a delegated pursuit, the delegating Work Package's lifecycle governs the view from above and the pursuit's own arrangement governs within it, which is what C3 itself says. There is no unmet join.

**Instead.** Drop the third consequence, or reword it as a question.

### S10. §4.1's "a larger effort of ours is usually sideways, not downward" is unsourced and runs against the glossary

**Severity: SUBSTANTIVE** (it supports Q3 and C2)

**Argument.**

- **Two examples, neither established.** The claim rests on Saving Grace and on a future undertaking that the dispositions merely *name* ("Reframe them as one definition-driven lifecycle undertaking", dispositions line 188). Neither was examined.
- **The glossary already describes large work as downward.** Its "Campaign" entry reads "A name some give to a large Undertaking whose Work Packages each delegate their fulfilment to a further pursuit" (glossary:102). The draft does not cite it.
- **The quotation used for sideways composition does not say that.** "Coordination establishes no follow-on Undertaking" (`operational-coordination.md:231`) concerns a *follow-on*, not a concurrent sibling.

**Instead.** Label it a hypothesis, cite the Campaign entry as the counter-reading, and drop "usually".

### S11. Q1 should gate the record, not head a list of ten

**Severity: SUBSTANTIVE**

**Passage.** Q1; §2 "A correction would change the framing, not the evidence."

**Argument.** The original commission was not found, and the dispatcher had not confirmed the reading when the draft was written. Sections 4, 6 and 8 are framing, not evidence; only external-systems.md is evidence. If Clockwork was about scheduling (as Q1 itself suggests), most of §4.1–4.2 and C1–C4 answer a question nobody asked. Publishing seven candidate implications and ten Architect questions on an unconfirmed reading puts load on the Architect before the scope is known.

**Instead.** Hold sections 4.1, 4.2 and 6 to 8 until the Operator confirms the scope, or cut them to a page with a prominent "unconfirmed scope" banner.

### D1. Necessity: most of the implications and questions restate Wayfinder or are premature

**Severity: DISSENT.** Largely bias-driven: reduction is my profile's default.

- **Restate Decided or recorded direction:**
  - C1 restates the Decided "no special entity per level";
  - C6 and Q6 restate ADR-0009 and the Living Blueprint direction ("investigate through the existing provisional realisation before selecting", `open-decisions.md:2290-2296`);
  - Q2 restates the worklist item at `open-decisions.md:2316-2319`;
  - Q4 and Q5 restate design sessions 2.5 and 6.5;
  - Q9 is answered by the addendum's own "never a compulsory gate" and the disposition "No shared qualification framework is implied".
- **Premature, a solution looking for a problem:**
  - C4, Q4 and Q5, since no definition invokes another;
  - Q7, since nobody proposes supporting any instrument;
  - the D2, D4, D5, D12 and D13 rows of §7 ("Slight", "Some"), which add nothing a reader of Keystone lacks.
- **Adds vocabulary or structure while saying it does not:**
  - C2 ("downward/sideways");
  - C5 (which offers its four rows "as the candidates" for words);
  - C7 (a checklist claimed sufficient);
  - the six-label evidence scheme.
- **Keep:** the external-systems page as evidence; C3 as a reading, qualified (S3); Q1; Q8 as reframed in S7; Q10 as a one-line drift report.

### D2. "One conceptual model across scales" was taken as desirable without asking what it buys

**Severity: DISSENT**

**Argument.** The draft confirms that Wayfinder's vocabulary can *describe* every scale. That is easy for an abstract vocabulary. At the top it describes little:
- strategic coordination is unexercised;
- UCap-20 is "Missing" (`capabilities-and-realisations.md:107`);
- the Clockwork case could not say whether an Undertaking even existed (§4.5).

Wayfinder itself already allows difference across levels in definitions (D-1). Under DIRECTIVE_056, uniformity of model is a proxy. The benefit, whether people at different scales can hand work to one another without translation, was not tested. "No level needed a different vocabulary" (§4.5) is contradicted by the record itself, which used Op, brief, commission, delegate and dispatcher at different levels.

### M1. §4.5's worked case is not evidence of anything the reference left unexercised

**Severity: MINOR**, close to SUBSTANTIVE.

**Argument.**
- **It is self-attested and from inside.** The author narrated its own conduct in the vocabulary it chose.
- **It exercises only what was already exercised.** That is dispatcher-to-specialist delegation, which Living Blueprint already covered. On the unexercised parts (Objectives above Undertakings, whether the delegated pursuit is an Undertaking) it says "not known to this session".
- **The point-of-view answer is circular.** "Answered for this case as: the point of view" answers design session 1.2 by the assumption used to narrate the case.

**Instead.** Cut §4.5 to two sentences, or move it into the limits.

### M2. Muster "no longer ships" asserts an ordering that was not established

**Severity: MINOR**

**Argument.** The draft established that the schemas differ. It did not establish that the pinned schema ever shipped in a release, or that it is older than the RC9 schema; the source is `Priivacy-ai/spec-kitty` at a commit (`schema.ts:44-49`). Say "differs from the schema RC9 ships".

### M3. The Kestra short-answer bullet drops the external page's caveat

**Severity: MINOR**

**Argument.** The short answer says "Kestra refuses only cycles it can prove unconditional" as fact. The finding rests on an unreleased development head; Kestra's documentation says the opposite; and the clone has one commit, so the feature's age is unknown. Qualify it in the short answer.

### M4. Imperative phrasing in implications labelled as candidates

**Severity: MINOR**

**Argument.** C1 ("No new concept"), C5 ("Do not adopt"), C6 ("Treat … as") and C7 ("are sufficient") read as rulings. Rephrase them as "A candidate reading: …".

### M5. Second Nature row

**Severity: MINOR**

**Argument.** external-systems.md:340 grades Muster's relevance to Second Nature as "Weak … partly opposed in spirit" on the strength of a one-line relayed description. Mark it "not assessed".

**Checked and held:**
- The quotations in §4.1 (`undertakings-and-coordination.md:77,202,221`; `domain/README.md:298`) are accurate.
- The quotations from the 20 December dispositions (lines 90, 188, 208, 216, 220 at `f84231d`) are accurate.
- Keystone's D8 wording, its "R-1 … Wayfinder roadmap §8" citation (line 628) and the "unpublished Core conventions" passage (lines 287-290) are accurate.
- Kestra's documentation sentence, and the `FlowService.java` conditional-edge comment, are accurate.
- Garrison's "FORBIDDEN by construction" quotation is accurate.
- Muster's two-commit allow-list is accurate.
- ADR-0009 is Accepted, and the draft quotes its "compulsory mediation" sentence accurately (its use of it is the problem; see B2).
- The draft's statement of the independence relationships in §3 is fair.

---

## Dissent to record verbatim

The opposed reviewer holds that the record overstates its central claim about execution instruments. Wayfinder is not silent on what happens when a performer stops: five Decided rules on silence, takeover and exclusivity (answers of 12 December 2026) govern it, and page text says that a sitting's end is not the work's. Several of the record's "conditions for any instrument" are new rules rather than restatements, and one, "may retry", sits uneasily with those Decided rules. The reviewer would not call the conditions sufficient for judging any instrument.

The reviewer reads the addendum more charitably than the record does. Kestra's own documentation says what the addendum said about recursion; Studio was never said to consume Charter or Events; and Garrison's long-lived supervisor with short-lived agents has the same shape as the dispatcher-and-delegate part of Cloud Kitty. These are refinements and new findings, not corrections.

The reviewer doubts that the distinction between inclusion and invocation adds to what Wayfinder already holds in its design sessions on recursion and depth. Authority to establish a further pursuit makes it legitimate; it does not make the chain stop. The reviewer would defer the whole topic to the future definition-driven undertaking.

The reviewer does not regard the proposed answer on delegated fulfilment as a reconciliation. It makes the kind of a pursuit depend on who started it, which is the open question of who may establish an Undertaking, and it sits against the domain pages' own sentence that a Work Package "may be fulfilled through a further Undertaking". It should stand as one reading beside the opposite one recorded in the Untangled Kitty reconciliation.

The reviewer thinks the three relationships are neither alternatives nor exhaustive. Reading a system is implied by any other relationship. Muster and Studio are better understood as consumers of Spec Kitty's own schema and contract than as instruments we might use. For them, the question is what Spec Kitty owes its consumers.

The strongest conclusion the evidence supports is one the record ranks low: Spec Kitty's published Mission Status contract fixes lanes and phases as closed lists, against Wayfinder's Decided statement that no component owns a mandatory universal lane vocabulary. Everything else in the evidence is optional reading; this is a live inconsistency with an owner.

On necessity, with a declared bias towards reduction: the evidence page earns its place. Most of the seven implications and ten questions restate Decided text, existing design-session questions or recorded direction, or prepare for work that is not commissioned. Since the original scope was never confirmed, the reviewer would have published the evidence with a one-page synthesis and waited for the Operator before asking the Architect anything.

---

## What I did not check

- The 22 remote branches, the GitHub-wide search for "Clockwork", and the Op record `kitty-ops/01MA9GECEV600GF20GQ9K382WN.jsonl`.
- Most `[Delegate]` claims on the external-systems page. I spot-checked Kestra's documentation and cycle code, Garrison's lifetime and supervisor passages, Muster's allow-list and gate wording, and Studio's PIN and README. I did not check Garrison's tables of the seven aspects, Kestra's edition boundaries, or Studio's lint gates.
- Whether Spec Kitty's `contracts/mission-status` on current `main` still has closed lane and phase lists (S7 depends on it).
- Whether Kestra's conditional cycle check is in any released version.
- The Living Blueprint record beyond the passages cited; the Forward Bearings consolidated record; Open Packs and Charter beyond Keystone.
- The independence of this review beyond what is stated at the top: same model family as the author, commissioned and briefed by the author, with the author's choice of attack points.
- That the docs build passes, and that the draft's internal links resolve.
