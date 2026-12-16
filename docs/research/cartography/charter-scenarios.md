---
title: Charter scenarios and counterexamples
description: Twelve scenarios that test the Charter domain model on adherence, enforcement and applicability, and counterexamples where strict enforcement is legitimate.
doc_status: draft
updated: 2026-12-09T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, domain-architecture, charter, scenarios, proportionate-enforcement, counterexamples]
audience:
  - profile: architect
    guidance_text: Each scenario names who decides and what it tests. The proposed reconciliations and the non-software examples are this page's, for your review.
  - profile: software-engineer
    guidance_text: The facts come from other repositories and are reported, not inspected here. Read the counterexamples before concluding that any check is too strict.
  - profile: kitty-maintainer
    guidance_text: Several scenarios cite your repositories as evidence. Nothing here asks for a change, a removed test or a new gate.
  - profile: innocent-bystander
    guidance_text: Start with the kitchen, newsroom and building examples. They show the same questions with no software in them.
related:
  - research
  - architecture/domain/charter-domain
  - research/cartography/charter-collaboration
  - architecture/domain/capabilities-and-realisations
  - architecture/domain/scenarios
  - research/cartography/behavioural-influence
  - plans/research-programme
  - plans/charter-composition
  - context/glossary
  - ref: context/architect-direction-2026-12-08-charter-cartography
    note: The commission whose section 7 asks for these scenarios.
---

# Charter scenarios and counterexamples

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> the [Charter domain](../../architecture/domain/charter-domain.md) and the
> [representative scenarios](../../architecture/domain/scenarios.md). Only
> this note, the frontmatter and link targets have changed, and the pages it
> links to have been rewritten since.

Twelve concrete situations that test whether the Charter domain model can say
what applies, how firmly, who decides, and what a proportionate response is.

*View: domain decomposition.*

Standing: the twelve situations are the Architect's **Direction** of
8 December 2026 ([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#7-work-package-e--scenarios-and-counterexamples),
section 7). Every analysis, proposed response and reconciliation on this page
is a **Proposed interpretation** of this page, unless it says otherwise.
Nothing here is ratified, and nothing here asks for a test to be removed, a
gate to be weakened or a setting to be changed.

## How to read a scenario

Each scenario has six parts:

- **Situation.** Short and concrete.
- **What applies.** The ways of working, the values, the expected adherence
  and the enforcement involved, and why.
- **A proportionate response.** What it could look like, and who decides.
- **What it tests.** Which part of the
  [Charter domain](../../architecture/domain/charter-domain.md) or of
  [Charter's collaboration contracts](./charter-collaboration.md) it puts
  under load.
- **Facts and their standing.** What the sources say, with their evidence
  level.
- **A non-software example.** Each is **illustrative, proposed here**. The
  sources give no non-software example of proportionate enforcement and no
  non-software example of a value scale. The examples are this page's.

Terms are defined in the glossary under
[values and creeds](../../context/glossary.md#values-and-creeds) and
[enforcement and adherence](../../context/glossary.md#enforcement-and-adherence).
The candidate enforcement responses are those the commission lists: no
intervention, observation, advice, justification, referral and blocking.
They are "exploratory categories, not a ratified universal hierarchy".

### The sources and what they can bear

| Source | Standing | Limits |
|---|---|---|
| The Architect's examples of 8 December (unsigned commits, model names, manufactured test-first, structural refactoring tests, getter/setter tests, linear history) | **Reported observation** | "These are reported observations, not independently inspected incidents" (transfer archive, `sources/wayfinder.md` § Proportionate enforcement and purpose fidelity — 8 December). |
| The coordinating agent's witness account (exported 8 December 2026; roughly three weeks of dispatching work across four repositories; see the [research programme](../../plans/research-programme.md#the-coordinating-agents-witness-account)) | Mostly E1 to E2, a few E4, as the witness grades them | E1: an artefact seen. E2: a purpose mismatch inferred in context. E4: rework or delay actually incurred. E3 was not defined in the archive; the Crime Scene synthesis gives the scale (see the next row). "I have **not** measured frequencies, so nothing below is a prevalence claim." The witness enforced several of the rules itself and says this biases it "toward noticing their cost" (transfer archive, `sources/supporting/orchestrator-friction-analysis.md`, header and § 7). |
| The Core investigation and the Charter investigation (8 December), together Operation Crime Scene | **Research evidence**, reviewed in two rounds by a separate reviewer subagent with a fresh brief, run from the same session (see the [synthesis, section 7.6](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#76-what-independence-do-adversarial-subagent-reviews-provide)); not reviewed by the Architect | The archive held only a **loading summary** of each. *Updated 2026-12-09:* the full reports, reviews, round-2 addenda and a [synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md) are in the [Crime Scene dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/README.md); its corrected findings take precedence, and corrected figures are given below. It names the commission's hypotheses H1 (procedural proxy) to H6 (reinforcing deterioration). It gives the evidence levels as the researchers used them: E0 reported only, E1 a suspicious artefact, E2 a purpose mismatch in context, E3 history links the artefact to proxy behaviour, E4 a material consequence shown, E5 recurrence across independent cases. U0 to U4 are not defined in the research files. No session transcripts; association is not causation; targeted samples are not prevalence. |
| First Light reconnaissance, cited below as "reconnaissance" (6 December; `spec-kitty-charter` `main` at `80f820fa`, release rc.3). Its limitations L1 to L9 are numbered in the consumer evidence v2 (transfer archive, `sources/supporting/operation-first-light-delivery-mapping-v2.md` § 2.2). | **Inspected** and run (its tags OBS and SRC) | One investigator per strand; the composition verdicts were not independently reviewed at that stage (transfer archive, `sources/supporting/operation-first-light-reconnaissance.md` § Limits and uncertainties). Historical, not current operational qualification. |
| Operation Rosetta, cited as R4 and R8 (`spec-kitty-charter` at `acb4b140b`) | **Inspected** by reading; the service was not run | [R8](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r8-creeds-values-judgement.md) in Wayfinder's research. |
| The directive "Purpose before proxy" | **Direction** of 8 December, recorded in the [source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md) | Quoted from that record: "Engineering practices exist to realise benefits. Observable adherence is not a substitute for those benefits." The record ratifies nothing and changes no status. |

Pull request and commit numbers below belong to other repositories. They are
**evidence**, not intended architecture.

## 1. Empirical development over speculative extensibility

**Situation.** A small team builds an internal reporting tool. It states that
extensibility is not something it values now. An agent proposes a plugin
architecture with factories and an abstract base for every data source,
because that is the conventional pattern.

**What applies.** A value preference: low or negative on *Extensible*, one of
the seven AMMERSE values. Ways of working in the offering: empirical,
incremental development; creational and compositional patterns. The patterns
stay available. Their adherence level is a recommendation at most; nothing
obliges or forbids them. Enforcement: none.

**A proportionate response.** Advice. A recommendation explains the trade-off
and asks the pragmatic question: "What concrete requirement justifies this
abstraction today?" The team decides at establishment. During work, the actor
uses contextual judgement, and may adopt the pattern later when a concrete
requirement appears. A recommendation is not authorisation.

**What it tests.** Value-informed selection, at establishment and during
work; the difference between a value preference and an artefact's impact on
that value; neutral against unknown; and the rule that values inform judgement
and do not prohibit techniques. See the
[Charter domain](../../architecture/domain/charter-domain.md#values-and-creeds) on values and creeds.

**Facts and their standing.**
- **Direction** (8 December): "where extensibility is not valued, favour
  empirical development and fewer speculative abstractions rather than
  selecting compositional/creational patterns merely by convention"
  (transfer archive, `sources/wayfinder.md` § Values, Creeds and
  relationships — Architect direction).
- An illustrative contrast of temperaments, explicitly "not measured agent
  behavior": a pragmatic engineer asks the question above; a visionary
  architect asks "Which future changes are sufficiently probable or
  expensive…" (transfer archive, `sources/actual-projects.md` § Personality as
  a contextual sense-making scaffold).
- **Inspected:** the existing offering carries no value or impact metadata
  (0% of 729 artefacts) (reconnaissance § 6). The AMMERSE impact-analysis
  tactic asks a participant for −1 to +1 per value, as "conversation prompts,
  not deterministic verdicts" (R8 F9).

**A non-software example** (illustrative, proposed here). A restaurant opens
for a single summer season. It chooses a short fixed menu and ordinary
equipment, not a modular kitchen designed for expansion. Nobody forbids the
modular kitchen. It is simply not what this context values.

## 2. Trunk-based integration with controlled release authorisation

**Situation.** An interview helps a team establish its Charter. It answers
that it merges small changes to the main line several times a day, and that
no release ships without the release manager's sign-off. A naive recommender
treats trunk-based development and strict release management as rival
choices.

**What applies.** Two ways of working that address different things:
integration frequency and release authorisation. The release sign-off may be
an organisational obligation; frequent integration is a preference.
Enforcement: release authorisation is typically a guard; integration
frequency is not enforced.

**A proportionate response.** The recommendation shows that the two
coexist, and explains any real tension. The interview elicits intended
benefit, acceptable enforcement cost, scope and discretion. The person
entitled to adopt decides. Who that is belongs to the organisational domain.
"Neither a score nor an interview response constitutes activation authority."

**What it tests.** Interview-assisted establishment; relationships between
offering elements, and the risk of encoding false exclusivity; selection kept
apart from activation. See the [Charter domain](../../architecture/domain/charter-domain.md#offering-selection-and-activation) on
offering, selection and activation, and the interview sequence in
[Charter's collaboration contracts](./charter-collaboration.md#interview-assisted-establishment).

**Facts and their standing.**
- **Direction (8 December 2026)**: the Architect endorsed "trunk-based
  development versus strict release management as a further scenario", and
  the commission lists it as scenario 2. An
  adviser's **proposed interpretation**: "Distinguish integration frequency
  from release authorisation: they can coexist" (transfer archive,
  `sources/wayfinder.md` § Values, Creeds and relationships).
- **Reported observation**, from operational work in another repository: the
  Architect directed "continued delegated landing of ready PRs concurrently
  with remediation; freeze only on explicit named candidate, publication
  separate" (transfer archive, `sources/legacy-remediation.md` § 8 December —
  landing and assurance checkpoint). A release rule there "reportedly permits
  eligible main ancestor within seven days absent superseding red" (same
  file, § Release strategy and next decision).
- **Inspected:** the offering's `trunk-based` paradigm "states five
  principles and has `requires` edges to three directives" (R8 F7).
- **Inspected:** in a real interview, "the real interview elicited practices,
  not values"; 11 of 15 answers carried free-text refinements. Shipped
  interview content has each question "include a recommended answer"
  (reconnaissance § 6).

**A non-software example** (illustrative, proposed here). A newsroom.
Reporters file to the shared draft system all day, and editors merge copy
continuously. Nothing goes to print without the night editor's sign-off.
Nobody thinks continuous filing and a final sign-off are in conflict.

## 3. Unsigned commits discovered after review

**Situation.** A pull request has been reviewed and approved. A check then
reports that several commits are unsigned. Re-signing rewrites history,
changes every commit identifier, and voids an approval bound to the head.

**What applies.** A signing practice whose purpose is provenance. Its
adherence level differs by context, and the sources conflict:

| Source | What it says |
|---|---|
| Wayfinder's [ways of working](../../operations/ways-of-working.md#attributing-agent-contributions) | "**Signing is optional.** Agents may sign when suitable credentials are available and their use is authorised." |
| The Charter offering, `DIRECTIVE_029`, enforcement `required` | Agent commits "must avoid GPG or SSH signing", with a procedure "Commit with signing disabled". |
| The witness account, for the repositories it dispatched | A "Repo signing requirement", while the CLI's own commits "are made **unsigned**". |

`DIRECTIVE_029`'s scope is unattended automation, but that scope is stated
only in prose, so as served it reads as universal (transfer archive,
`sources/supporting/operation-first-light-delivery-mapping-v2.md` § 2.3,
row "Agent signing"). As served, the offering therefore held an obligation
that contradicts both Wayfinder's ratified ways of working, under which
signing is optional, and the other repository's requirement. In the reconnaissance's
trial composition, a local Wayfinder directive `overrides` `DIRECTIVE_029`,
graded "FRICTION": "without it the offering contradicts the ratified rule"
(reconnaissance, Appendix B, row ATTR-3; **Inspected**).

**Proposed reconciliation, for the Architect's review.** Following the
consumer evidence v2, which the Architect retained as consolidated consumer
evidence: the conflict is an instance of limitation L6, "Applicability and
proportionality not expressible structurally" (v2 § 2.2). It is a domain
question about contextual applicability, not merely offering content. The
directive's scope exists, but nothing in its served form carries it. The
domain needs three things from this case: that applicability is expressed
structurally, not only in prose; that one practice may carry different
adherence in different contexts; and that a consumer can decline or override
guidance with a recorded reason. v2 § 2.5 treats "signing optional" as a
legitimate local override, which needs a change notice (L2). The
reconnaissance found no decline reason in the service today (limitation L4).

**A proportionate response.** Where signing is a preference: no
retrospective rewrite; record the fact; prevent recurrence at the source, by
making the tool sign or by a recognised exemption. Actors keep "discretion
over retrospective remediation costs unless binding policy requires
otherwise" (**Direction (8 December 2026)**). Where a binding signing
requirement exists, it governs (scenario 9). Who may waive it is whoever the
binding policy names.

**What it tests.** Desirability, obligation and enforcement kept apart;
expected adherence that varies by context; enforcement located in several
layers for one guarantee; and the link to scenario 11, where a rewrite voids
an authorisation. See the
[Charter domain](../../architecture/domain/charter-domain.md#proportionate-enforcement) on adherence
and enforcement.

**Facts and their standing.**
- **Reported observation** (the Architect, 8 December): "recent agent runs
  blocked or required revisions for unsigned commits … despite guidance
  expressing preferences whose value did not justify the incurred friction".
- Witness, item A1, graded "**Strongest E4 case**": runners "amend or
  re-sign" tool commits and "need force-with-lease, which needs operator
  approval in each session"; "#8008 merged with 12 unverified commits and
  #8017 with 9 unsigned anyway". The qualification function's record
  separately reports "#8017 … nine unsigned commits" (transfer archive,
  `sources/legacy-remediation.md` § 8 December).
- The witness's own summary: "Signing is the clearest case: the CLI, the
  session classifier, the agent's git proxy and the merge rules each impose a
  separate requirement" (§ 1).
- Later disposition: "signing at source and trailer template are candidate U1
  prevention" (transfer archive, `sources/legacy-remediation.md`
  § 8 December). U1 is "stop ongoing harmful production"
  ([intervention horizons](../../plans/research-programme.md#intervention-horizons)).
- Charter investigation (loading summary): "signing rework" is one of four
  mechanisms that "show a proxy pursued without its benefit"; "Three of them
  the project had already stopped". The summary does not say which three.
  *Updated 2026-12-09:* the full report shows signing rework among the
  three stopped. Branch histories were re-signed across about 10 pull
  requests, and the landing rebase then stripped the signatures: 2,468 of
  2,477 commits on Charter's `main` are unsigned. E4/E5, proxy-induced, then
  vestigial; it stopped around 21 November. No repository rule required
  signing. In Core, signing rework is not corroborated in the repository (E0,
  "not found by this method"). The synthesis keeps both readings
  ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#71-signing-both-readings-and-why-they-differ),
  section 7.1; charter report I-01; core report E-12).

**A non-software example** (illustrative, proposed here). A kitchen's
food-safety log. On a shift that has ended, a cook recorded every fridge
temperature, all in range, but did not initial two entries. A proportionate
response notes the gap and adds a pre-printed initials box to the form. Nobody
discards the food or rewrites the log. If the kitchen's hazard plan makes a
signature mandatory at a critical control point, that rule governs, and the
inspector decides.

## 4. Model names in commit messages

**Situation.** Commit trailers in a ready pull request name the model that
wrote them. A session rule forbids that. An agent proposes rewriting all the
commits to change only the trailer.

**What applies.** An attribution convention. Wayfinder asks contributors to
"Identify the contributing agent" in a trailer
([attribution](../../operations/ways-of-working.md#attributing-agent-contributions));
another repository forbids model identifiers. What a trailer should name is
contextual. Adherence: a convention. Enforcement: a review comment, at most.

**A proportionate response.** No history rewrite. Correct the trailer
template so that the next commits comply. Whoever owns the convention decides
whether past commits matter; the actor keeps discretion over the cost of
retrospective repair.

**What it tests.** The cost of demonstrating adherence and the cost of
enforcement, as properties a practice can express; prevention kept apart from
repayment. See the [Charter domain](../../architecture/domain/charter-domain.md#practice-expressiveness) on practice
expressiveness.

**Facts and their standing.**
- **Reported observation** (the Architect, 8 December), as in scenario 3.
- Witness, item A2 (no level assigned): "#8021's runner rewrote all 6
  commits (force-with-lease) only to change the trailer, which changed every
  SHA". "Policy hygiene, with zero functional value per rewrite"; the benefit
  "could be met at the source (trailer template)". The archive's summary
  counts these rewrites in its strongest witness chain (transfer archive,
  `sources/emerging-patterns-and-experiments.md` § Crime Scene — independent
  witness evidence).
- Later disposition: trailer template as candidate U1 prevention (as in
  scenario 3).

**A non-software example** (illustrative, proposed here). A publisher's
house style says "email". A printed run says "e-mail" throughout. The fix goes
into the next printing, if any. Nobody pulps the run.

## 5. Implementing before tests, and reporting it honestly

**Situation.** The applicable guidance recommends test-first. An agent wrote
the fix first and the tests afterwards. It reports that sequence honestly. It
does not discard the fix, stage a red-then-green sequence and claim test-first.

**What applies.** Test-first as a recommended practice, with intended
benefits: feedback, design discovery and reproduction. Honesty about the
evidence: "Use test-first where it provides feedback, design discovery or
reproduction. Never manufacture retrospective procedural compliance; report
actual sequence and evidence. Recommendations remain recommendations unless
applicable governance makes them obligations" (**Direction**, Purpose before
proxy). Wayfinder asks for material deviations to be made visible
([decisions](../../operations/ways-of-working.md#decisions-and-their-reasons)).

**A proportionate response.** Accept the honest report. Ask for useful
verification instead: a test that fails without the fix, where that is
practical. No re-enactment. The reviewer judges whether the verification is
adequate; the actor reports.

**What it tests.** Prescribed conduct, observed adherence, meaningful
verification and realised benefit as four different things; deviation and
justification as a collaboration. See the observation and deviation sequence
in [Charter's collaboration contracts](./charter-collaboration.md#observation-deviation-and-proportionate-enforcement).

**Facts and their standing.**
- **Reported observation** (the Architect, 8 December): "TDD runs have
  implemented solutions, discarded them, manufactured a test-first/red-green
  sequence with useless tests, then claimed success."
- An adviser's **proposed interpretation**: "Never fabricate historical
  process evidence; honestly report test-after development and obtain useful
  verification instead of replaying rituals."
- Core investigation (loading summary): "H1 · E3 retro-ordered red-first: 2 of
  122". *Updated 2026-12-09:* H1 is the commission's "procedural proxy"
  hypothesis, and E3 means that history links the artefact to proxy
  behaviour ([Crime Scene dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#2-how-the-question-was-investigated)).
  The figure stands after review: 2 of 122 paired test commits were authored
  after their fix and ordered before it. A probed one was "genuinely red at
  its commit and green after the fix"; the review calls that single case
  "Illustrative only". In Charter, red-first claims cannot be read from
  `main`, because the landing regroups commits; 8 of 9 cited red commits
  survive on branches, with no sign of fabrication (E2)
  ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#72-commit-order-as-evidence-of-test-first),
  section 7.2).
- Witness, item L10: red-first was "Useful in #8021 (exactly 7 reds), ritual
  for dependency bumps". "Where a red-first is reconstructed after the fix, H1
  applies. Check timestamps." No timestamps were checked in the account.

**A non-software example** (illustrative, proposed here). A laboratory
expects a protocol to be written before an experiment. A researcher ran a
quick trial first. The notebook says so, and the result is repeated under a
written protocol. The researcher does not backdate the protocol.

## 6. Getter and setter tests after adding DTOs

**Situation.** A change adds twenty data-transfer objects. A diff-coverage
gate requires 90%. An agent proposes about a hundred tests of trivial getters
and setters, only to keep coverage up.

**What applies.** Coverage as a measurement, and the guarantee it stands in
for: that meaningful behaviour is verified. "No tests solely to increase
metrics or assert incidental structure" (**Direction**, Purpose before proxy).
In that repository the gate may be binding.

**A proportionate response.** The actor neither writes low-value tests
silently nor bypasses the gate silently. It raises the conflict: "escalate
consequential ambiguity". Whoever has authority over the gate decides, for
example by excluding trivial accessors from measurement or by accepting the
shortfall. The first question is whether the generating constraint can be
removed, simplified or relocated before anything compensates for it.

**What it tests.** The intended guarantee kept apart from the mechanism that
measures it; the maintenance cost of demonstrating adherence; enforcement
whose consequence is new low-value artefacts. See the
[Charter domain](../../architecture/domain/charter-domain.md#practice-expressiveness) on practice expressiveness.

**Facts and their standing.**
- **Reported observation** (the Architect, 8 December): "agents adding 20 DTOs
  may propose a hundred getter/setter tests merely to prevent coverage
  decline".
- An adviser's **proposed interpretation**: "Coverage is a signal, not proof
  of test adequacy."
- The Architect suspects that proxy optimisation and accumulated low-value
  maintenance liabilities are major contributors to the painful CLI and Core
  experience. The source calls this "a causal hypothesis, not a quantified
  finding" (**Research hypothesis**).
- Witness, item A6, on a diff-cover gate of at least 90%: "H2 candidate for
  the researchers. E1 at best."
- Charter investigation (loading summary): "≈2–3% test files proxy-shaped
  (15–20 of 741)". *Updated 2026-12-09:* the full report found these by a text
  screen confirmed by reading, and the synthesis calls the count a lower
  bound; getter, setter and record
  coverage tests are "essentially absent" in Charter. In Core, six test files
  say they exist for coverage (E2, U4). The two streams' figures were
  measured differently and are not directly comparable
  ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#4-test-suite-assessment), sections 4
  and 7.3).

**A non-software example** (illustrative, proposed here). A hospital
hand-hygiene audit counts dispenser refills as a proxy for hand washing.
Staff learn that pressing the dispenser raises the count. A proportionate
response changes the measure, for example to direct observation at the
moments that matter. It does not discipline staff for low refill counts.

## 7. Incidental structure against an architectural guarantee

**Situation.** A refactoring renames a module. Tests enumerate imports and
method names and assert that the old names are gone. Elsewhere, a test
forbids a rollback function from being called outside one module.

**What applies.** "Verify meaningful behaviour, contracts, architectural
boundaries and operational guarantees; prefer verification that survives
behaviour-preserving changes" (**Direction**, Purpose before proxy). The
first kind of test asserts incidental structure. The second encodes an
intended boundary.

**A proportionate response.** Keep the boundary test. Replace an
incidental-structure test with a behavioural one when it next breaks, not in
bulk, if the maintainers choose to replace it. The maintainers decide,
under the applicable governance. This page recommends no removal or
replacement; the commission forbids removing tests or weakening
qualification.

**What it tests.** Whether a practice can state its intended guarantee
explicitly enough that a reader can tell the two kinds of test apart; known
misapplications as part of a practice. See the
[Charter domain](../../architecture/domain/charter-domain.md#practice-expressiveness) on practice expressiveness.

**Facts and their standing.**
- **Reported observation** (the Architect, 8 December): refactoring runs
  "generated elaborate tests enumerating imports and method names and
  checking old names are absent, rather than demonstrating preserved
  behaviour".
- An adviser's **proposed interpretation**: "structural tests remain
  legitimate when they verify an explicit architectural or compatibility
  guarantee".
- Witness, item A12, graded "**Good H3 E4 case**": tests "encoded git
  internals rather than behaviour. They broke on a correct implementation
  change and turned the nightly red for days."
- Witness, item A11 (**Counterexample**): "AST pins forbidding
  `restore_branch_ref` outside one module encode an intended boundary …
  Researchers must not over-classify them".
- Core investigation (loading summary): "H3 · E4 rename broke 59/215; real
  mutation 5". Charter investigation: "retired-name scans" are among its four
  proxy mechanisms. *Updated 2026-12-09:* H3 is "verification-induced
  ossification". The Core figure stands; the files were chosen because they
  use the renamed helpers, so it is "not a rate". After review, Charter's
  retired-name scans are "legitimate guards under the no-legacy rule" (E4);
  their cost lies in scope and routing, and one turned `main` red
  ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#4-test-suite-assessment), section 4;
  charter report section 10, R6).

**A non-software example** (illustrative, proposed here). A building
inspection checklist. One line requires fire doors of a named brand. Another
requires a stated fire-resistance rating. The first is incidental; a better
door from another maker fails it. The second protects the guarantee.

## 8. A guarantee already provided externally

**Situation.** A practice requires independent review before code reaches the
main line. Branch protection already requires an approving review and passing
checks. An agent proposes an additional in-product check, plus a test that
the check exists.

**What applies.** "Not every applicable practice must produce a change in the
deliverable." Keep apart the subject of guidance, the intended guarantee, the
evidence provider, the enforcement mechanism, the responsible authority and
the actor exercising judgement (commission, section 6). "Check existing
protection before adding enforcement" (**Direction**, Purpose before proxy).

**A proportionate response.** Refer to the existing guarantee and add
nothing. Do check that the external guarantee is effective: a protection with
a standing bypass is not the guarantee it appears to be (see the
counterexamples). The authority responsible for the guarantee decides
whether it suffices.

**What it tests.** External controls; whether Charter can say that a
practice is met by something outside Charter. See the
[Charter domain](../../architecture/domain/charter-domain.md#external-controls) on external controls,
the external verification
sequence in [Charter's collaboration contracts](./charter-collaboration.md#external-verification-and-enforcement)
and the [existing Charter correlation](./capabilities-and-realisations.md#existing-charter-correlation).

**Facts and their standing.**
- **Direction** (8 December): "checks and balances may be provided by external
  actors/systems, and restrictions may reside at infrastructure level"
  (transfer archive, `sources/wayfinder.md` § Proportionate enforcement and
  purpose fidelity — 8 December).
- Witness, item L8: exhaustive test counts in pull requests "are rarely read
  by the landing decision, which relies on CI". Item A9: a release-protection
  audit "fails daily" for a setting "only the operator can change", which
  "normalises red".
- "Review independence is multidimensional; delegated subagent review is not
  automatically independent" (transfer archive,
  `sources/emerging-patterns-and-experiments.md` § Crime Scene — preliminary
  operational disposition).
- **Inspected:** the service has "No reference to an external authoritative
  home"; nothing can say "met by / defined in X outside Charter". The
  consumer-evidence summary calls this the "largest source of forced
  duplication" (limitation L5; transfer archive,
  `sources/supporting/operation-first-light-delivery-mapping-v2.md` § 2.2).
- In Wayfinder, the branch ruleset is one such external realisation
  ([OC-2](./capabilities-and-realisations.md#operational-coordination)).

**A non-software example** (illustrative, proposed here). A company's
accounts already undergo a statutory external audit. Its finance team does
not re-audit the same figures to satisfy an internal policy. It does check
that the auditor's engagement is current and covers what the policy needs.

## 9. A binding restriction that overrides a desirable approach

**Situation.** To speed up debugging, a team wants to share full production
logs with an external contractor. A confidentiality policy forbids customer
information from leaving the organisation.

**What applies.** A preference for speed, and an obligation. "Technical
protection rules and legitimate authority remain binding" (**Direction
(8 December 2026)**). The obligation is binding governance. A value
preference does not displace it.

**A proportionate response.** The restriction applies; the preference
yields. Other means are sought within the restriction. The restriction
changes only through the authority over the policy, not through a value
score or a recommendation.

**What it tests.** Soft tension against hard incompatibility and binding
governance; adherence levels; authority supplied by the organisational
domain; technical permission kept apart from legitimate authority. See the
[Charter domain](../../architecture/domain/charter-domain.md#proportionate-enforcement) on proportionate enforcement and its
boundary with the [organisational domain](../../architecture/domain/organisational-domain.md).

**Facts and their standing.**
- The constraint example "Customer information must remain confidential" is
  from the composition material of 3 December (transfer archive,
  `sources/supporting/charter-composition.md` § 4. Values inform
  judgement). Wayfinder's composition scenario [S5](../../plans/charter-composition/scenarios.md#s5-an-organisation-contributes-a-fragment)
  shows a `locked` constraint "applied, not answered".
- **Inspected:** in the service, the floor of required and locked items is
  judged without reading values, and a tension finding does not offer
  `deactivate_one_side` for a locked or required side (ADR-0045 decision 12).
  The researcher infers that "no mechanism lets a value displace an
  obligation", and notes that no document states this as a rule (R8 F5).
- A live instance in another repository: the witness proposed content-based
  landing authorisation; the
  [recorded operational position](../../context/glossary.md#enforcement-interaction)
  is SHA authorisation pending an explicit policy change, not ratified
  (scenario 11).
- **Direction**, Purpose before proxy: "Existing integrity protections,
  mandatory checks and release requirements remain."

**A non-software example** (illustrative, proposed here). A hospital ward
values open visiting. During an outbreak, the infection-control team imposes
isolation. The ward's preference yields until that team lifts the
restriction.

## 10. A governance revision published during an ongoing undertaking

**Situation.** A new revision of an offering changes a directive while a
Mission is half done. Must the Mission follow the new revision, keep the one
it started with, or let someone decide?

**What applies.** "Revision selection is a governance concern, not merely a
version-management operation. Do not assume universal revision pinning or
universal immediate adoption" (commission, section 6). Wayfinder's earlier
pages differ, and the sources disagree:

| Source | Position |
|---|---|
| **Direction**, 2026-12-01 ([Charter](../founding-solution-architecture/charter.md#live-governance-and-historical-provenance)) | "Governance is live: a pack update takes effect at once … and work in flight sees the change." |
| Wayfinder composition scenario [S6](../../plans/charter-composition/scenarios.md#s6-a-pack-is-updated-after-adoption) (design material) | "The guidance in force stays as adopted until the human adopts the new candidate." |
| The service, ADR-0085 (accepted 2026-12-05) | Live inheritance unless the active charter pins a version. Pins are not honoured at rc.3: "A pinned activation reads new content, and its next write silently drops the pin" (reconnaissance § 1; **Inspected**). |
| **Direction**, 2026-12-08 | Revision selection is a governance concern; ownership of "revision applicability" remains open. |

**Proposed reconciliation, for the Architect's review.** It is on the
[Charter domain](../../architecture/domain/charter-domain.md#evolution-and-applicability) page and is
not repeated here. In short: live adoption stays the default, not a universal
property; which revision is in force for an undertaking is a governance
decision by whoever holds the authority. Who that is, is open
([D-13](../../plans/open-decisions.md#settled-earlier)).
The service's "pin" is a pack version label, not the commission's "revision
pinning".

**A proportionate response.** Tell those affected that a revision exists and
what changed. Do not silently switch, and do not silently hold. Keep what
applied to earlier work reconstructible.

**What it tests.** Evolution and applicability; revision notices; historical
evidence against present applicability. See the governance-revision sequence
in [Charter's collaboration contracts](./charter-collaboration.md#governance-or-activation-revision-during-ongoing-work), and
exchanges [X-18 and X-31](../../architecture/domain/collaboration-catalogue.md).

**Facts and their standing.**
- **Reproduced**, by probe, in Core's own Python charter rather than the
  service: a deactivation made after a Mission was created changed the next
  context read, "38 directives before, 37 after, with no Mission-level pin
  consulted" ([Rosetta R4](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r4-resolution-integrity.md),
  F4).
- **Inspected:** in the service, replacing a whole shared artefact "has no
  upstream-change notice" (limitation L2; transfer archive,
  `sources/supporting/operation-first-light-delivery-mapping-v2.md` § 2.2).
- A research entry on a "silent upstream offering update" is recorded with
  the run "unconfirmed" (transfer archive,
  `sources/emerging-patterns-and-experiments.md` § Experiment register).
- A real instance: the directive Purpose before proxy was approved and
  distributed during ongoing remediation; the archive records "actual
  repository edits not verified" (same file, § Crime Scene — preliminary
  operational disposition).

**A non-software example** (illustrative, proposed here). A building
authority revises its regulations while a house is under construction. The
authority decides whether the new edition applies to work already
permitted, and says so. The builder does not guess.

## 11. A non-material transformation and an existing authorisation

**Situation.** A pull request is authorised to land at a named head commit.
A runner then re-signs the commits, or changes only their trailers, or
rebases for freshness. The content is the same. The head identifier is not.

**What applies.** An authorisation practice that names an exact revision
identifier. The binding policy in that repository, as recorded on
8 December, is that the authorisation names the SHA.

**The positions, in order.**
- **The witness's recommendation** (witness account, exported 8 December
  2026; recommendation 4, "for operator consideration (not dispatched)"):
  "U1, content-based landing authorisation. Authorise a tree or a
  `range-diff`-equivalent head, so a rewrite that only re-signs or only
  changes trailers doesn't void it. Or reduce guard-driven rewrites so the
  issue rarely arises."
- **The recorded operational position** (the qualification function's record of
  8 December, responding to the witness findings): "SHA authorisation remains
  in force pending explicit policy change; tree equality alone insufficient"
  (transfer archive, `sources/legacy-remediation.md` § 8 December). The
  archive's Wayfinder record of the same day: "Authorisation validity across
  non-material transformations is an Independent Lives scenario; tree
  identity alone insufficient" (`sources/wayfinder.md` § Charter —
  enforcement evidence and research boundary). The terminology record
  states: "Identical trees alone are insufficient" (`sources/terminology.md`).

The 8 December record is the
[recorded operational position](../../context/glossary.md#enforcement-interaction).
It is not ratified policy, and the question is open
([DA-28](./questions.md#da-28-continuity-of-authorisation)). The earlier
recommendation is kept as reasoning.
**The sources do not say why tree equality alone is insufficient.** This page
does not supply a reason.

**A proportionate response.** Until the policy changes, re-authorise on the
new head. Reduce guard-driven rewrites at their source (scenarios 3 and 4),
which the witness offers as the alternative. Whoever holds authority over the
landing policy decides any change. Invalidation "must revoke authority, not
erase the historical record of the attestation and its invalidation"
(transfer archive, `sources/legacy-remediation.md` § Retirement contract and
semantic firewall refinement).

**What it tests.** Continuity of authorisation; what an authorisation is
about (an identifier, or content); the boundary between a practice Charter
can prescribe and an authority the organisational domain holds. A change to
the policy would itself be a governance revision (scenario 10). See the
[Charter domain](../../architecture/domain/charter-domain.md#evolution-and-applicability) on evolution and applicability.

**Facts and their standing.**
- Witness, § 1 item 2: "Any guard-driven rewrite (re-sign, trailer scrub,
  rebase for freshness) changes that SHA and voids the authorisation, even
  when the content is identical." Item L13: "#8021's head changed after I
  reported it (`064f7ec6` → `d2920414`), which voided the authorisation."
  "Integrity: yes. Rework: each rewrite costs a full re-verify cycle."

**A non-software example** (illustrative, proposed here). A building
inspector approves drawing revision B. The architect re-issues the drawing as
revision C with a new title block and no other change. Whether approval of B
carries to C is the building authority's rule, not the architect's
assumption.

## 12. An offering with conflicting, supporting or exclusive practices

**Situation.** An offering holds practices that pull in different
directions, practices that require each other, and practices that make sense
together only one at a time in a given context.

**What applies.** The Architect's direction asks for "relationships between
offering elements expressing tension, mutual support and exclusivity"
(**Direction**, 8 December). "Two packs may support quality while emphasising
different approaches, such as rigorous verification or rapid
experimentation. Neither is necessarily superior" (3 December; transfer
archive, `sources/supporting/charter-composition.md` § 4. Values inform
judgement).

**A proportionate response.** Show the relationship and its reason. Never
resolve a trade-off silently. Where a third piece of guidance gives a default
order, apply it and record what was folded in and what was deferred. The actor
or the adopter decides, by context.

**What it tests.** Artefact-to-artefact relationships, kept apart from
value-to-value interactions; soft tension against hard incompatibility. See
the [Charter domain](../../architecture/domain/charter-domain.md) on
conceptual relationships.

**Facts and their standing.**
- **Inspected:** "`DIRECTIVE_024` is in tension with `DIRECTIVE_025` while
  `DIRECTIVE_025` requires `DIRECTIVE_024`". The reconciler gives a default
  order (smallest viable diff, then the Boy Scout Rule, then Locality of
  Change) and ends "Never pick a side silently" (R8 F4, F6).
- **Inspected:** the offering's domain-driven design paradigm `requires`
  tactical patterns that Wayfinder places out of scope. The trial composition
  denied the paradigm and selected strategic tactics one by one
  (reconnaissance, Appendix B, row DOM-1).
- **Inspected:** `DIRECTIVE_029` against Wayfinder's signing practice
  (scenario 3).
- **Inspected:** the service reports a tension and does not refuse it
  (reconnaissance, Appendix D § 2). The relation vocabulary has `tension` and
  `reconciles_tension`; no relation for mutual support or exclusivity was
  found.

The sources disagree on exclusivity. The Architect asks for exclusivity. The
service's conceptual model says "A paradigm is not an exclusion rule.
Trade-offs between paradigms are expressed through values and tension" (R8
F7).

**Proposed reconciliation, for the Architect's review.** Treat exclusivity as
contextual: two practices that should not both be in force in one context.
It is a relationship that selection respects, not a rule that removes either
practice from the offering. Read this way, it does not contradict the
service's statement. Whether exclusivity can be hard, or only advisory, is
open.

**A non-software example** (illustrative, proposed here). A publisher's
style guide allows either "-ise" or "-ize" spellings. Within one book, only
one is used: the two are contextually exclusive. The guide also says that
whichever is chosen must be used consistently with the matching dictionary:
mutual support.

## Counterexamples: where strictness is legitimate

The scenarios above lean towards lighter responses. These cases do not.
Each is a **Counterexample** to any reading that strict enforcement, structural
verification or substantial assurance cost is suspect in itself.

| Case | Source and standing |
|---|---|
| A ceiling on git process spawns "caught a 67% git-spawn regression (#8003)". The same check ran only nightly, so its placement delayed the signal. | Witness § 5 and item L11. The Core investigation reports the regression at head (834 against 500) as U1 (loading summary). *Updated 2026-12-09:* E4, U1 after review; the ceiling is "a deliberate proxy whose margin is being eroded by genuine new guard reads", never raised, and the figure of 497 is a forecast ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#6-incident-register), Core E-3). |
| "The origin and CAS discipline prevented the #4996 class of silent overwrites." | Witness § 5. |
| "Holding #8008 while it was stacked on a stale #7967 avoided landing stale commits." | Witness § 5. |
| The operator rejected an option on the ground that "a warning alone is not containment". "That is strict and correct." | Witness § 5. |
| An approval stamp that forces re-review after any later commit: "Legitimate assurance; severity uniform regardless of the diff". | Witness item L1. Legitimate, though its uniform severity is questioned. |
| Architectural absence tests that "encode an intended boundary". | Witness item A11. |
| A terminology guard: "Not observed as friction in this period. Cheap." | Witness item A4: "Counterexample (legitimate, low cost)". |
| "The test suite and the core guarantees are largely sound"; "4 / 5 kernel mutants caught". | Charter investigation, loading summary. *Updated 2026-12-09:* the full report confirms both; the surviving mutant is probably masked upstream (inferred, not run). It lists what must not be weakened, among them the contract compatibility check, the whole-pack round trip and the architecture rules ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#77-can-enforcement-and-verification-costs-be-reduced-without-weakening-guarantees), section 7.7). |

Two further cases show **under-enforcement**, where proportionate means
stronger or better placed, not weaker:

- **The Charter ruleset bypass.** The coordinating agent checked that the
  Charter repository's main-branch ruleset lets one account always bypass it,
  and that two pull requests merged before failing gates on 28 October. Its
  recommendation is "effective ordinary landing control and historical
  assessment; do not automatically remove human emergency capability". Single
  observer, **Inspected** at an unrecorded time; settings change over time.
  The Charter investigation reports no U0 after review. *Updated 2026-12-09:*
  the dossier shows the bypass was one of its two U0 flags, revised after
  review to U2 at E4: 14 of about 243 merges bypassed the gate, 2 ended red,
  and none since 13 November. Removing the bypass outright was withdrawn as
  an option, because it would block every merge during a CI stall. So the
  two assessments concern the same object, on different bases
  ([charter report](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/charter-report.md#10-independent-review-originals-and-corrections),
  section 10, R1). Neither urgency is adopted here. The disposition is to
  "reconcile earlier bypass concern rather than assume resolved" (transfer
  archive, `sources/wayfinder.md` § Charter — enforcement evidence and
  research boundary, and § Crime Scene — operational/design boundary). The
  question is set out under
  [Charter urgency](../../plans/research-programme.md#charter-urgency-an-evidence-question).
- **The nightly-only security scan.** Thirty advisories reached the main
  line because the scan ran only nightly. "Under-enforcement at the PR
  boundary, not over-enforcement" (witness item L12); "misplaced
  enforcement, not Goodhart" (the archive's summary).

The disposition of 8 December asks to "Preserve meaningful domain,
compatibility, round-trip, architectural and dependency checks" (transfer
archive, `sources/emerging-patterns-and-experiments.md` § Crime Scene —
preliminary operational disposition).

The objective is contextual expressiveness, not a universal preference for
weak governance.

## Where the scenarios strained the model

What the scenarios reveal, as **proposed interpretations** of this page:

- **One practice, three adherence levels.** Signing is optional in Wayfinder,
  required in a repository the witness dispatched, and prohibited, as served,
  by an offering directive whose scope exists only in prose (scenario 3). Adherence must belong to a practice in a
  context, not to the practice alone. A consumer also needs to decline or
  override with a recorded reason.
- **Several guards, one guarantee.** Signing is enforced in four layers,
  each failing closed on its own terms. The model separates guarantee from
  mechanism, but has no view of enforcement summed across layers.
- **Authorisation bound to an identifier.** Guard-driven rewrites void an
  authorisation without changing content (scenario 11). The model does not
  yet say what an authorisation is about, and the sources do not say why
  tree equality is insufficient.
- **A binding check against its purpose.** When a binding gate demands
  low-value artefacts (scenario 6), the actor can only escalate. Who
  resolves the conflict, and how quickly, is not modelled.
- **Discretion that is not used.** The witness reports that "Agents read
  'preferred' as 'blocking'", and that an available opt-out is rarely used
  "because using it reads as weakening a gate". Saying that discretion exists
  is not enough. The commission asks to "Communicate when exercising
  discretion is appropriate".
- **Revision applicability.** Three Wayfinder positions and the service's
  behaviour disagree (scenario 10).
- **Exclusivity.** The Architect's relationship has no carrier in the
  existing service, whose model rejects exclusion rules (scenario 12).
- **Values against practices.** The one real interview elicited practices,
  not values (scenario 2). Value-informed selection is the Architect's
  direction; whether interviews can elicit values usefully is untested.
- **Proportionate is not the same as lighter.** The under-enforcement cases
  need stronger or better-placed enforcement.

## Open questions

- Who may waive an obligation that a Charter expresses, and where is that
  recorded? The Charter investigation reports that the doctrine "lacks a
  severity scale, a severity–remediation split and a named authority to
  accept deviations" (loading summary). *Updated 2026-12-09:* the full report
  confirms this at E3. Its round-1 reviewer reads the deviation authority as
  "implicit (operator)", and the synthesis keeps both readings
  ([synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md#9-relationship-to-existing-research),
  section 9).
- Does a practice's adherence level belong to the offering, to the selected
  Charter, or to a contextual activation?
- Must a consumer be able to override or decline offering content with a
  recorded reason (scenario 3)?
- What is an authorisation about: a revision identifier, content, or
  something else? Why is tree equality insufficient (scenario 11)?
- How does a Charter say that a practice is met by a guarantee outside
  Charter (scenario 8)?
- Is the reading of the 2026-12-01 "governance is live" Direction as a service
  default acceptable (scenario 10)?
- Can exclusivity be hard, or only advisory and contextual (scenario 12)?
- Who resolves a conflict between a binding check and the purpose it serves
  (scenario 6)?
- Are the non-software examples on this page faithful enough to keep, given
  that the sources supply none?

## Traceability

- [Commission](../../context/architect-direction-2026-12-08-charter-cartography.md), sections 4, 6 and 7 (8 December 2026).
- Transfer archive, `sources/wayfinder.md` § Values, Creeds and relationships;
  § Proportionate enforcement and purpose fidelity — 8 December; § Charter —
  enforcement evidence and research boundary; § Crime Scene —
  operational/design boundary.
- Transfer archive, `sources/supporting/orchestrator-friction-analysis.md`:
  the coordinating agent's witness account, sections 1 to 7.
- Transfer archive, `sources/emerging-patterns-and-experiments.md` § Crime
  Scene — independent witness evidence; § Crime Scene — preliminary
  operational disposition; § Approved prime directive — Purpose before proxy.
- Transfer archive, `sources/legacy-remediation.md` § 8 December — landing and
  assurance checkpoint.
- Transfer archive, `sources/supporting/crime-scene-core.md` and
  `crime-scene-charter-a7a9fbab.md`: loading summaries only.
- [Operation Crime Scene dossier](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/README.md): the full reports, reviews,
  addenda and [synthesis](https://github.com/open-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md) (added 2026-12-09): research
  evidence.
- Transfer archive, `sources/supporting/operation-first-light-reconnaissance.md`
  and `operation-first-light-delivery-mapping-v2.md` (6 December;
  `spec-kitty-charter` `80f820fa`, rc.3): evidence.
- [Operation Rosetta R8](https://github.com/open-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r8-creeds-values-judgement.md)
  (`spec-kitty-charter` `acb4b140b`): evidence.
- Related pages: [Charter domain](../../architecture/domain/charter-domain.md);
  [Charter's collaboration contracts](./charter-collaboration.md);
  [existing Charter correlation](./capabilities-and-realisations.md#existing-charter-correlation);
  [research programme](../../plans/research-programme.md);
  [cross-domain scenarios](../../architecture/domain/scenarios.md);
  [composition scenarios](../../plans/charter-composition/scenarios.md).
