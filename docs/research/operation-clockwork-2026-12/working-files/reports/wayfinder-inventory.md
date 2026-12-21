# Wayfinder inventory for Operation Clockwork

> **Working file, kept 21 December 2026 as written and not corrected.**
> Not reference. Where it differs from the pages of Operation
> Clockwork, the pages hold. See the [folder README](../README.md).

*Research inventory, 20 December 2026. Read-only. Prepared in the role of
architect-alphonso (domain analysis, no decisions) for Op
01MA9GECEV600GF20GQ9K382WN. Repository: open-kitty/wayfinder at `cda6c10`
(branch `research/operation-clockwork-2026-12`, identical to `main`), plus
the unmerged branch `origin/research/operation-forward-bearings` at
`f84231d`, labelled "relayed, unmerged".*

**Working reading of the question (not confirmed by the Operator).** How
the intended domain describes and executes undertakings at different
scales, composed recursively where appropriate, through different
execution instruments, under one conceptual model.

**How to read this inventory.**

- Every quotation is copied verbatim from the file at the `path:line`
  given (line = where the quotation starts; some run onto the next line).
  Markdown emphasis markers (`**`, `*`) inside a quotation are dropped.
  Each quotation was checked mechanically against the file (see the last
  section).
- **Standing** is Wayfinder's own: *Decided* (page marks it so, with a
  source record), *Candidate*, *Open* (worklist), *Accepted ADR*,
  *Proposed ADR*, *source record* (an Architect/Operator text, which is
  not itself authority: ways-of-working "Evidence and intent"), *research
  evidence*, *historical record*, *relayed (unmerged f84231d)*. Where a
  page's own mark differs by sentence, the sentence's mark is used.
- **Interpretation** columns and sections are mine. They are not
  Wayfinder statements.
- No statement here is inferred from incumbent code.

---

## A. Scale and composition of undertakings

### A1. What an Undertaking is, and what it is not

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| A1.1 | "An Undertaking represents the pursuit of an objective within an established" [scope] | Decided (11 Dec) | docs/architecture/domain/undertakings-and-coordination.md:57 | The definitional anchor. Silent on size. |
| A1.2 | "An Undertaking is independent of its coordination arrangement." | Decided (Hidden Treasure D1) | docs/architecture/domain/undertakings-and-coordination.md:73 | The arrangement is variable, the Undertaking stable. |
| A1.3 | "of the number of actors or Work Packages." (the Undertaking is independent of these, among others) | Decided (established direction 11 Dec) | docs/architecture/domain/undertakings-and-coordination.md:77 | Scale (actor count, WP count) explicitly not part of identity. |
| A1.4 | "Nothing more formal is required: no commitment ontology, no formal identity calculus, no elaborate continuity mechanism." | Decided | docs/architecture/domain/undertakings-and-coordination.md:69 | Modelling restraint binds any synthesis. |
| A1.5 | "No concept here requires a record, a lifecycle, a containing structure or a service of its own" | (page text; modelling restraint, cites handbook) | docs/architecture/domain/undertakings-and-coordination.md:93 | A "containing structure" is expressly not required. |
| A1.6 | "No rule says which requests are Undertakings: actors decide, and for small work the question rarely matters." | Candidate reading | docs/architecture/domain/undertakings-and-coordination.md:88 | |
| A1.7 | "Research and planning are ordinary Undertakings with no special semantics." | Candidate (page rest is Candidate) | docs/architecture/domain/strategic-coordination.md:180 | |
| A1.8 | "Considered is not established." | Candidate (page beyond the distinction) | docs/architecture/domain/strategic-coordination.md:72 | |
| A1.9 | "Establishing an Undertaking, allocating its work and taking that work on are distinct acts" | Candidate | docs/architecture/domain/strategic-coordination.md:77 | |
| A1.10 | "Undertakings are independent of their coordination arrangements." | Accepted ADR (ADR-0005 §1) | docs/adr/0005-problem-space-direction-and-authority-over-meanings.md:105 | |

### A2. Objective, Project, several Undertakings

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| A2.1 | "One Objective may motivate several Undertakings" | Candidate | docs/architecture/domain/undertakings-and-coordination.md:86 | The glossary states it without a Candidate mark (A2.2); the domain page marks it Candidate. |
| A2.2 | "It stands above the Undertakings that pursue it: one Objective may motivate several, and it can remain when one of them ends." | glossary entry (no mark) | docs/context/glossary.md:78 | |
| A2.3 | "Several Undertakings may pursue it, at once or in turn, and it may outlast all of them." | Candidate (responsibilities wording) | docs/architecture/domain/strategic-coordination.md:106 | |
| A2.4 | "is a context in which related Objectives and Undertakings are situated. It is not a level every Undertaking must have." (Project) | page text, unmarked | docs/architecture/domain/undertakings-and-coordination.md:97 | Project is a context, not a container level. |
| A2.5 | "A context in which related Objectives and Undertakings are situated." (Project) | glossary, unmarked | docs/context/glossary.md:80 | |
| A2.6 | "Rollout and follow-up, which realise and sustain value, may be the subject of Undertakings of their own." | Candidate | docs/architecture/domain/strategic-coordination.md:128 | Scale by sequencing several Undertakings under one Objective, not by nesting. |
| A2.7 | "Whether it is pursued as one Undertaking, or as a research Undertaking followed by a writing one, is decided here." (book example) | Candidate | docs/architecture/domain/strategic-coordination.md:173 | Splitting an Objective into several Undertakings is a strategic-coordination choice. |
| A2.8 | "A returning outcome is information. It establishes no further Undertaking by itself." | Candidate | docs/architecture/domain/strategic-coordination.md:116 | |
| A2.9 | "Coordination establishes no follow-on Undertaking." | Candidate (responsibilities/collaboration wording) | docs/architecture/domain/operational-coordination.md:231 | Operational coordination may not spawn sibling Undertakings; contrast A3 where a WP may be fulfilled through a further Undertaking. |
| A2.10 | "Keep Goals and Objectives stated above individual Undertakings" (UCap-20) | Candidate placement; reading "Missing" | docs/architecture/domain/capabilities-and-realisations.md:107 | |

### A3. An Undertaking containing, spawning, depending on, or being part of another

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| A3.1 | "A Work Package may be fulfilled through a further Undertaking." | unmarked bullet under a Decided ruling-4 paragraph; nesting extent Open | docs/architecture/domain/work-packages-and-execution.md:534 | The one place where an Undertaking is "part of" another, via a WP. |
| A3.2 | "The outcome of that Undertaking is evidence for the Work Package, not its fulfilment. How far such nesting is part of the architecture is on the" [worklist] | Open (nesting extent) | docs/architecture/domain/work-packages-and-execution.md:534 | |
| A3.3 | "A Work Package may be fulfilled through a further Undertaking; how far the same semantics recur at each level is open" | Open | docs/architecture/domain/operational-coordination.md:89 | |
| A3.4 | "Recursion and delegated fulfilment: whether a Work Package fulfilled through a further pursuit makes that pursuit an Undertaking, a nested arrangement or an attempt, and how far such nesting is part of the architecture." | Left to solution design (worklist) | docs/plans/open-decisions.md:2316 | Three candidate readings of the delegated pursuit, unresolved. |
| A3.5 | "Unexercised: Objectives above Undertakings; nested Undertakings and delegated fulfilment" | Open ("What the design does not yet answer") | docs/plans/open-decisions.md:2302 | No worked collaboration or journey exercises nesting. |
| A3.6 | "A Work Package may delegate its fulfilment to a further pursuit, however that pursuit is coordinated. The same work semantics apply at every level." | Candidate (INV-08; earlier form confirmed 29 Nov on child Missions; "The general wording below is not in a source record") | docs/architecture/invariants.md:185 | |
| A3.7 | "Whether the delegated pursuit is itself an Undertaking, and how far nesting is part of the architecture, is" [left to solution design] | Candidate/Open | docs/architecture/invariants.md:182 | |
| A3.8 | "And work composes: a Work Package may delegate its fulfilment to a further pursuit, with no special entity per organisational level." | Candidate (QA-08; second sense confirmed 29 Nov in earlier form) | docs/architecture/quality-attributes.md:117 | |
| A3.9 | "A Work Package delegates its fulfilment to a further pursuit; the outcome returns as evidence and does not by itself fulfil the Work Package." (AS-03) | Candidate | docs/architecture/acceptance-scenarios.md:37 | |
| A3.10 | "How the outcome is weighed, and how cycles are prevented, are left to solution design." | Candidate / left to solution design | docs/architecture/acceptance-scenarios.md:62 | Only explicit mention of cycles in the intended architecture. |
| A3.11 | "A name some give to a large Undertaking whose Work Packages each delegate their fulfilment to a further pursuit. The name is presentation, not a required layer." (Campaign) | glossary, unmarked | docs/context/glossary.md:102 | |
| A3.12 | "The pursuit to which a Work Package delegates its fulfilment, however coordinated. Its ending is evidence for the parent, not the parent's fulfilment." (delegated pursuit) | glossary, unmarked | docs/context/glossary.md:103 | |
| A3.13 | "Recursive composition and independently progressing undertakings are preserved." | Decided-context paragraph (closeout 14 Dec makes the concern Decided; this bound is from the direction of 14 Dec) | docs/architecture/domain/README.md:296 | Strongest intended-architecture statement favouring recursion. |
| A3.14 | "Preserve recursive composition and independently progressing undertakings." | source record (direction of 14 Dec) | docs/context/architect-direction-2026-12-14-cartographers-compass.md:748 | |
| A3.15 | "Recursive composition and cross-initiative coordination." (listed among referrals) | source record; referred | docs/context/architect-direction-2026-12-14-cartographers-compass.md:581 | |
| A3.16 | "Whether initiatives and programmes compose recursively, and how coordination works between initiatives that do not share an owner." | Open | docs/plans/open-decisions.md:2135 | Recursion at programme level is open, separately from WP-level recursion. |
| A3.17 | "Replacing a coordinator is the same act one level up" | unmarked bullet (silence/takeover section; takeover itself Decided) | docs/architecture/domain/work-packages-and-execution.md:274 | "Level" used for coordinator vs performer, not nesting. |
| A3.18 | "Missions are recursive in intent. A campaign (a large job, which some call a meta-Mission or an epic) may contain work packages that are each a complete Mission execution." | historical record (Architect confirmation 29 Nov, as recorded in founding research) | docs/research/founding-solution-architecture/coordination-semantics.md:232 | Pre-Undertaking wording; superseded framing (ADR-0005 §1 precedence) but cited by INV-08 as the earlier confirmed form. |
| A3.19 | "The recursive mechanics are identical at every level. The engine imposes no organisational taxonomy, no nesting depth and no mandatory campaign or epic layer." | historical record (29 Nov) | docs/research/founding-solution-architecture/coordination-semantics.md:239 | |
| A3.20 | "recursive in intent, not necessarily identical in representation" | historical record; adviser's candidate | docs/research/founding-solution-architecture/coordination-semantics.md:275 | |
| A3.21 | "A Work Package may delegate its fulfilment to a child Mission, to any depth, with no special entity for a campaign, an epic or any other organisational level." | Candidate (whole page) | docs/architecture/candidate-realisations.md:215 | Recursion as a property of one candidate realisation. |
| A3.22 | "The mechanics are the same at every level; the representation need not be." | Candidate | docs/architecture/candidate-realisations.md:219 | |
| A3.23 | "6.3 How many parents may a child have, and what governs it?" | Open question (design sessions) | docs/plans/design-sessions.md:386 | Multi-parent and cycle prevention unanswered. |
| A3.24 | "Is "Mission or work package" a property of the work, or of the point of view?" | Open question | docs/plans/design-sessions.md:165 | Verified with inner quotes; see verification notes. |
| A3.25 | "Recommendation: a further Undertaking." (UK-06) | research evidence; standing Open | docs/research/untangled-kitty/untangled-kitty-reconciliation.md:1108 | |
| A3.26 | "An Undertaking requires a commitment to an Objective. If an actor holding a package can create one, actors commission" | research evidence (critical review, "Domain rejects") | docs/research/untangled-kitty/untangled-kitty-critical-review.md:964 | Dissent against A3.25; see Tensions T1. |
| A3.27 | "Undertaking and Work Package may be one recursive concept, committed intended work with someone answering for it, with Undertaking as the name of a root." | research evidence ("noted and not pressed") | docs/research/untangled-kitty/untangled-kitty-critical-review.md:1075 | An unadopted alternative model of recursion. |

### A4. Programme, portfolio, initiative, "Operation"

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| A4.1 | "recognise it as an additional problem-space concern. Do not definitively subordinate it to strategic coordination before further cartography establishes that relationship." | Decided (closeout 14 Dec) | docs/architecture/domain/README.md:279 | Higher-level coordination: recognised, not commissioned. |
| A4.2 | "relating programmes, initiatives and undertakings" | direction of 14 Dec, quoted on a Decided section | docs/architecture/domain/README.md:287 | |
| A4.3 | "Do not assume a fixed goal-to-Mission mapping or mandatory hierarchical decomposition." | direction of 14 Dec | docs/architecture/domain/README.md:295 | |
| A4.4 | "Scale changes the need, not the concern." | page wording on direction of 14 Dec | docs/architecture/domain/README.md:298 | The one explicit statement on scale. |
| A4.5 | "No portfolio-management service is prescribed." | page wording | docs/architecture/domain/README.md:304 | |
| A4.6 | "Its terminology, information ownership, commissioning semantics and oversight mechanisms are" [open] | Open | docs/architecture/domain/README.md:307 | |
| A4.7 | "an additional problem-space concern", not subordinated to strategic coordination; how the two relate awaits further cartography. The second name is provisional. | Decided (glossary entry) | docs/context/glossary.md:391 | "initiative and portfolio coordination" is a provisional name. |
| A4.8 | "It needs no portfolio system" | Candidate | docs/architecture/domain/strategic-coordination.md:59 | |
| A4.9 | "Whether "commissioning" is the same act as "establishing" an Undertaking." | Open | docs/plans/open-decisions.md:2137 | Verified with inner quotes. |
| A4.10 | "The name of a research or documentation undertaking of this repository. ... Unrelated to Governed Operation." (Operation, as in Operation Rosetta) | glossary, unmarked | docs/context/glossary.md:457 | "Operation X" is a working name for a Wayfinder undertaking, not a domain term. Note the glossary scopes it to "this repository", yet "Operation Cloud Kitty" and "Operation Saving Grace" name efforts elsewhere. |
| A4.11 | "(c) A named undertaking of this repository. (d) "Op", the existing tool's term." (senses of operation) | glossary | docs/context/glossary.md:608 | Four senses kept apart. |
| A4.12 | "These initiatives retain their own objectives, responsibilities, authority and lifetimes. Their collaboration should not be represented as mandatory stages of a single overarching execution lifecycle." | source direction (11 Dec) as quoted on methodology page | docs/context/methodology.md:559 | Initiatives are peers with independent lifetimes, not phases. |
| A4.13 | "no initiative is a phase of another." | methodology page reading | docs/context/methodology.md:607 | |

### A5. Work Package versus Undertaking; coordinating a Work Package's execution

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| A5.1 | "A coherent unit of intended work: its intent, expected outcome, relevant inputs, constraints and applicable expectations." | Decided (glossary) | docs/context/glossary.md:86 | |
| A5.2 | "Its size is not predefined." | Decided (glossary) | docs/context/glossary.md:86 | |
| A5.3 | "For a handful of corrections to a text, the request itself is the Work Package." | page text | docs/architecture/domain/work-packages-and-execution.md:143 | At the small end, Objective, Undertaking and WP are "three meanings of one act" (undertakings page :93). |
| A5.4 | "how a performer organises its own activity inside a Work Package is the performer's affair." | page text | docs/architecture/domain/work-packages-and-execution.md:156 | The inside of a WP is not coordination's concern unless delegated as a further pursuit. |
| A5.5 | "How a performer divides its own Work Package. It changes nothing for anyone else and is not used as a term of the reference." (Task) | glossary | docs/context/glossary.md:100 | |
| A5.6 | "A dispatcher that hands the whole of an allocated Work Package to a specialist stays responsible for it; the specialist performs an attempt" | Candidate | docs/architecture/domain/work-packages-and-execution.md:559 | Handing a WP on can be an attempt, not a nested Undertaking. |
| A5.7 | "Work Package decomposition is contextual. Do not fix it universally." | Decided (ruling 4, relayed and confirmed) | docs/architecture/domain/work-packages-and-execution.md:513 | |
| A5.8 | "Decomposition says what pieces of intended work there are. Execution arrangement says how their performance is organised" | page text (D-22) | docs/architecture/domain/work-packages-and-execution.md:505 | |

### A6. Arrangements, "more than one arrangement at once", progressive formalisation

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| A6.1 | "Mission-based coordination and direct governed invocation are legitimate, non-exhaustive arrangements." | Decided (Hidden Treasure D1) | docs/architecture/domain/undertakings-and-coordination.md:135 | |
| A6.2 | "They are not a partition." | page text, under Candidate descriptions | docs/architecture/domain/undertakings-and-coordination.md:150 | |
| A6.3 | "They are not four execution engines or product modes" | page text | docs/architecture/domain/undertakings-and-coordination.md:175 | |
| A6.4 | "Planning depth, orchestration sophistication, concurrency, isolation, administrative formality, durability and traceability are independently variable characteristics of an arrangement." | Decided (11 Dec) | docs/architecture/domain/undertakings-and-coordination.md:200 | |
| A6.5 | "Who coordinates: an operator, an agent with delegated authority, a mechanism, or several of these." | page text | docs/architecture/domain/undertakings-and-coordination.md:215 | "a mechanism" may coordinate. |
| A6.6 | "Progressive formalisation must remain possible without unnecessarily restarting the Undertaking or duplicating its history." | Decided (Hidden Treasure D3) | docs/architecture/domain/undertakings-and-coordination.md:295 | |
| A6.7 | "An Undertaking may equally shed coordination it no longer needs, or be served by more than one arrangement at once" | Candidate | docs/architecture/domain/undertakings-and-coordination.md:314 | "the direction speaks of adding coordination, and nothing in it excludes the others". |
| A6.8 | "Later structure points at earlier work by relation: it serves, concerns or includes it." (UCap-02) | Candidate (beyond the capability itself) | docs/architecture/domain/capabilities-and-realisations.md:89 | "includes" is the only containment verb in the capability view. |
| A6.9 | "Taking existing work into a Mission is one attributable statement; stricter expectations apply from then on, never backwards." | Candidate | docs/architecture/domain/capabilities-and-realisations.md:89 | |
| A6.10 | "Coordinating is not deciding everything." | Candidate | docs/architecture/domain/operational-coordination.md:72 | |
| A6.11 | "D-12 is the stronger of the two: a lighter second path beside a heavy one would meet D-01, and would not meet D-12." | page text | docs/architecture/domain/undertakings-and-coordination.md:227 | Bears on "one conceptual model": two engines for two scales fails D-12. |

### A7. Strategic versus operational coordination

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| A7.1 | "Deciding what is worth pursuing: Goals and Objectives, which Undertakings to establish, and whether outcomes and effects followed." | glossary; distinction Decided | docs/context/glossary.md:390 | |
| A7.2 | "Carrying an Undertaking through under any arrangement: stating Work Packages, allocating or offering them, keeping dependencies, deciding what follows each ending." | glossary; distinction Decided | docs/context/glossary.md:392 | |
| A7.3 | "Standing: that this concern is distinct from operational coordination, and what an Objective and an Undertaking are, is Decided." | Decided | docs/architecture/domain/strategic-coordination.md:38 | |
| A7.4 | "Holding the Undertaking; stating Work Packages; allocating or offering them; dependencies; deciding what follows each ending; referring decisions; outstanding obligations; relating evidence to fulfilment." | Candidate | docs/architecture/domain/operational-coordination.md:68 | |
| A7.5 | "The arrangement varies; the concern does not." | page text | docs/architecture/domain/operational-coordination.md:60 | |
| A7.6 | "Whoever coordinates may be a person, an agent, a mechanism or several of these, and an agent coordinates within the authority delegated to it." | page text | docs/architecture/domain/operational-coordination.md:60 | |
| A7.7 | "That an arrangement reached its last step does not establish that the Undertaking fulfilled its Objective" | Candidate | docs/architecture/domain/operational-coordination.md:113 | |
| A7.8 | "Who answers for an Undertaking, and who is authorised to amend one or establish another, is" [not yet decided] | Open | docs/architecture/domain/undertakings-and-coordination.md:103 | |

---

## B. Definitions versus instances

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| B1 | "Mission Types are reusable coordination recipes, not prerequisites for undertaking work." | Decided; Accepted ADR-0005 | docs/architecture/domain/undertakings-and-coordination.md:235 | |
| B2 | "An approach may be improvised, taken from a reusable recipe, composed from several, or developed as the work goes; all are valid." | page text under Decided heading | docs/architecture/domain/undertakings-and-coordination.md:238 | "composed from several" recipes is admitted; no mechanism stated. |
| B3 | "A recipe does not become binding by being used often." | page text | docs/architecture/domain/undertakings-and-coordination.md:243 | |
| B4 | "A useful recipe captures four things, and not the trace of one past run" | page text | docs/architecture/domain/undertakings-and-coordination.md:274 | Recipe vs instance distinction. |
| B5 | "Mission Types specify or reference executable lifecycle definitions. Operational coordination interprets them, including transitions, guards, actions and applicable verification." | Decided (D-1b, relayed and confirmed) | docs/context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md:78 | |
| B6 | "Ungoverned operation supplies a definition explicitly, through the same executor boundary." | Decided (D-1b) | docs/context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md:78 | One executor, two sources of definitions. |
| B7 | "Terminal outcomes: favour declared terminal outcomes, defined per lifecycle by its definition, over a universal liveness rule." | Decided (ruling 3) | docs/context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md:55 | |
| B8 | "Lifecycle definitions may constitute independently reusable intellectual material. Mission-level progression and Work Package progression need not share an identical state machine." | Decided (EH disposition D-1) | docs/context/architect-disposition-2026-12-17-event-horizon.md:58 | Two levels of progression (Mission, WP) with possibly different machines: the only Decided multi-level statement about definitions. |
| B9 | "No universal lifecycle state vocabulary is mandated." | Decided (D-4) | docs/context/architect-disposition-2026-12-17-event-horizon.md:70 | |
| B10 | "Do not prescribe a new service, shared library or universal execution framework without establishing its necessity." | Decided (D-6) | docs/context/architect-disposition-2026-12-17-event-horizon.md:78 | Directly bounds any "general execution engine" proposal. |
| B11 | "Operational coordination interprets the executable definition, determines legitimate progression and establishes fulfilment." | Decided (D-3) | docs/context/architect-disposition-2026-12-17-event-horizon.md:66 | |
| B12 | "A component responsible for recording what happened need not decide whether it should have happened." | Decided (agreed design 17 Dec, relayed and confirmed) | docs/context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md:77 | |
| B13 | "This is a semantic flow, not a prescribed synchronous transport or deployment topology." | Decided (agreed design) | docs/context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md:88 | |
| B14 | "If state-transition management is later extracted from Core, prefer a dedicated operational module. This is not a decision to create another service." | Decided (agreed design) | docs/context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md:90 | |
| B15 | "Operational coordination must obtain a sufficiently complete executable definition." | Decided (further disposition 2) | docs/context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md:122 | |
| B16 | "State vocabulary belongs to the authored lifecycle definition." | Decided (further disposition 4) | docs/context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md:124 | |
| B17 | "Proposed." (ADR-0008 status) | Proposed ADR | docs/adr/0008-operational-coordination-decides-transitions-and-events-records-them.md:33 | The caller's brief names ADR-0008 as if decided; the ADR is Proposed. The direction it gathers is Decided through the source records (B5 to B16). |
| B18 | "One executor serves governed and ungoverned projects. What differs is the source of the definition it runs." | Accepted ADR-0007 (D-1a) | docs/adr/0007-core-executes-work-and-consumes-established-governance.md:168 | |
| B19 | "The identity, revision and provenance of the executable definition consumed by an undertaking must remain distinguishable from subsequently applicable governance." | Accepted ADR-0007 §5 | docs/adr/0007-core-executes-work-and-consumes-established-governance.md:264 | Instance pins what it consumed. |
| B20 | "Mission Types are not intrinsically Core's responsibility." | Accepted ADR-0007 (D-1) | docs/adr/0007-core-executes-work-and-consumes-established-governance.md:138 | |
| B21 | "A configuration-defined state machine. State names and their meanings belong to the definition; where running work stands belongs to coordination." (lifecycle) | Candidate (candidate realisation vocabulary) | docs/context/glossary.md:413 | Definition vs instance split, stated inside the candidate vocabulary. |
| B22 | "The configuration a recipe supplies to the interpreter: lifecycle definitions, transition requirements, guards and assets." (Mission definition) | Candidate | docs/context/glossary.md:412 | |
| B23 | "Boundary test. A new Mission Type is introduced by configuration, and the interpreter is not modified." | Candidate | docs/architecture/candidate-realisations.md:109 | |
| B24 | "Dependency satisfaction, cancellation, child fulfilment and the prevention of cycles." | Candidate / left to solution design | docs/architecture/candidate-realisations.md:505 | Cycles named only as an open design question of the mechanism. |
| B25 | "L-5: resolve cross-pack `<pack>::lifecycle:` and `guard:` references." | relayed, not verified (Charter proposals) | docs/context/architect-rulings-2026-12-17-event-horizon-executable-lifecycles.md:104 | The only text about one definition referencing another (lifecycle referenced across packs). Charter's, not Wayfinder's. |
| B26 | "Whether advisory recipes and binding governance are one responsibility under one update rule, or are told apart." | Open (decision required) | docs/plans/open-decisions.md:1101 | |
| B27 | "Does "distinguishable" also mean that running work is interpreted against the definition it started with?" | Open | docs/plans/open-decisions.md:453 | Verified with inner quotes. |
| B28 | "Record a separate future undertaking for definition-driven state-transition execution" | Decided (further disposition 7); recorded, not commissioned | docs/plans/roadmap.md:375 | |
| B29 | "Its qualification must demonstrate materially different lifecycles" | Decided | docs/plans/roadmap.md:378 | |
| B30 | "Ratify Core #8039's re-scoped release gate." (R-1) | Accepted (roadmap rulings table) | docs/plans/roadmap.md:428 | R-1 in Wayfinder's roadmap is a release-gate ruling, not lifecycle or step semantics. See section E. |

---

## C. Execution and instruments

### C1. Work, attempts, contributions, performers

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| C1.1 | "Direct governed invocation and more elaborate coordination arrangements share the same work semantics." | Decided (D3) | docs/architecture/domain/work-packages-and-execution.md:58 | The "one conceptual model" anchor across arrangements. |
| C1.2 | "Several attempts may serve one Work Package." | Decided (glossary) | docs/context/glossary.md:87 | |
| C1.3 | "Each is a separate decision and none is a mandatory stage." (disposition) | Decided | docs/context/glossary.md:89 | |
| C1.4 | "Participation is not authority." | Decided (page standing) | docs/architecture/domain/collaborative-execution.md:62 | |
| C1.5 | "Whether a person who performs work is to be treated as one more provider of execution, or differently, is" [left to solution design] | Left to solution design | docs/architecture/domain/collaborative-execution.md:72 | |
| C1.6 | "A participant that performs delegated work within its capabilities and authorisation." (execution provider) | glossary, unmarked | docs/context/glossary.md:428 | |
| C1.7 | "An environment in which agents or tools execute, such as a coding assistant." (harness) | glossary, unmarked | docs/context/glossary.md:429 | No glossary entry for "Performer"; "performer" is used in its plain sense. |
| C1.8 | "A coordinating actor: it maintains the objective, relevant context, allocation decisions, dependencies, progression and synthesis. An actor, not a session." (Dispatcher) | glossary, unmarked | docs/context/glossary.md:163 | Actor vs session distinction bears on execution instruments. |
| C1.9 | "Capability is not authority." | page text (I-07) | docs/architecture/domain/work-packages-and-execution.md:553 | |
| C1.10 | "An outcome is evidence, not authority to advance state." | Candidate vocabulary | docs/context/glossary.md:418 | |

### C2. "Instrument", "engine", "mechanism", "realisation"

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| C2.1 | "it states intent and the bounds of an environment (for example, which instruments its sessions use)" (Operator) | glossary, unmarked | docs/context/glossary.md:164 | The only glossary use of "instrument": an environment bound set by the Operator. |
| C2.2 | "Such a ruling governs how work is done in that environment, not what Wayfinder intends." | glossary | docs/context/glossary.md:164 | Instrument choice is operational, not intended architecture. |
| C2.3 | "Wayfinder prescribes no execution harness or coordination mechanism." | ratified ways of working | docs/operations/ways-of-working.md:289 | |
| C2.4 | "An environment may settle the choice for you: its operator may rule that sessions there work through particular instruments" | ratified ways of working | docs/operations/ways-of-working.md:292 | |
| C2.5 | "Operational traceability ... With your chosen mechanism, not in Wayfinder's knowledge base" | ways of working (table) | docs/operations/ways-of-working.md:311 | Quote abbreviated across table cells; see verification notes. |
| C2.6 | "Specifications, tests, behavioural examples and recipes are useful instruments, not universally mandatory organising mechanisms" | source direction as quoted | docs/context/methodology.md:310 | "instrument" here means method, not executor. |
| C2.7 | "A candidate mechanism that coordinates work by interpreting a configured state machine. It knows no state name and no application domain. It names a candidate realisation of operational coordination, not the concern." (Mission Engine, lifecycle interpreter) | Candidate | docs/context/glossary.md:410 | "Engine" is candidate-realisation vocabulary only. |
| C2.8 | "Whatever provides a capability: software, an existing arrangement, an external system or a human practice." (realisation) | glossary | docs/context/glossary.md:377 | |
| C2.9 | "State machines are candidate mechanisms for operational coordination, not universal architectural foundations." | Accepted ADR-0005 | docs/adr/0005-problem-space-direction-and-authority-over-meanings.md:110 | |
| C2.10 | "Event-mediated execution is a candidate interaction mechanism, not a mandatory characteristic of collaboration." | Accepted ADR-0005 | docs/adr/0005-problem-space-direction-and-authority-over-meanings.md:112 | |
| C2.11 | "Event mediation remains a candidate realisation." | Accepted ADR-0006 | docs/adr/0006-component-contracts-and-semantic-authority.md:111 | |
| C2.12 | "It prescribes no new broker, queue, daemon or scheduler." | Candidate | docs/architecture/candidate-realisations.md:173 | The only "scheduler" statement in the intended architecture. |
| C2.13 | "Participants may work remotely, asynchronously or on demand." | Candidate | docs/architecture/candidate-realisations.md:174 | |
| C2.14 | "A Governed Operation: direct governed invocation of one piece of work ... Poor." (fit of the lifecycle interpreter) | Candidate | docs/architecture/candidate-realisations.md:252 | Abbreviated; the candidate engine is said not to fit the smallest scale. |
| C2.15 | "The existing tool's "Op" is that tool's term for a directly invoked, recorded act. It is an implementation term and not this definition." | glossary | docs/context/glossary.md:83 | Verified with inner quotes. |

### C3. Capability view, discover before building

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| C3.1 | "A capability may be realised by a human practice, by configuration, by an existing tool or by software." | page text | docs/architecture/domain/capabilities-and-realisations.md:47 | |
| C3.2 | "The capabilities are the same under every coordination arrangement." | page text (link text stripped) | docs/architecture/domain/capabilities-and-realisations.md:76 | One capability set across scales; see verification notes. |
| C3.3 | "in a Governed Operation the operator often does by hand what a coordinating actor does in a Mission." | page text | docs/architecture/domain/capabilities-and-realisations.md:79 | |
| C3.4 | "An operator coordinating by hand carries all of them without any software." | page text | docs/architecture/domain/capabilities-and-realisations.md:156 | |
| C3.5 | "Discover the operational capability before committing to its software realisation." | Accepted ADR-0009 | docs/adr/0009-discover-the-operational-capability-before-its-software-realisation.md:113 | |
| C3.6 | "Understanding permits automation; it does not oblige it." | Accepted ADR-0009 | docs/adr/0009-discover-the-operational-capability-before-its-software-realisation.md:131 | |
| C3.7 | "without presupposing compulsory mediation by a dedicated orchestration service" | Accepted ADR-0009 | docs/adr/0009-discover-the-operational-capability-before-its-software-realisation.md:143 | |
| C3.8 | "Recommended practice, not a mandatory development lifecycle." | Accepted ADR-0009 | docs/adr/0009-discover-the-operational-capability-before-its-software-realisation.md:150 | |
| C3.9 | "The pattern matters most for the higher-level coordination capabilities." | Candidate (handbook page keeps Candidate standing) | docs/handbook/discover-before-building.md:170 | |
| C3.10 | "coordinating concurrent work;" | Candidate (commission's list of six) | docs/handbook/discover-before-building.md:174 | Concurrency named as a capability to discover, not design. |
| C3.11 | "The Cloud Kitty arrangement is evidence. It is not the design of operational coordination, and it does not become one by working." | Candidate (handbook) | docs/handbook/discover-before-building.md:419 | |

### C4. Logical architecture and placement

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| C4.1 | "The responsibilities are logical. They are not packages, repositories, processes, services or deployment units." | page text | docs/architecture/logical-architecture.md:35 | |
| C4.2 | "Neither the original seven nor the revised ten constitute a required decomposition." | Decided (Clear Deck 2.6) | docs/architecture/logical-architecture.md:95 | |
| C4.3 | "Responsibilities must earn their existence through the work they perform." | Decided | docs/architecture/logical-architecture.md:97 | |
| C4.4 | "Carries the Undertaking through under any arrangement." (Coordinating work) | Candidate | docs/architecture/logical-architecture.md:56 | |
| C4.5 | "Provides a place to perform, isolated where that is wanted and not otherwise." (Providing places to work) | Candidate | docs/architecture/logical-architecture.md:61 | Closest logical responsibility to an execution environment. |
| C4.6 | "Answering for an Undertaking, coordinating and accepting, by one actor" | Candidate (combination) | docs/architecture/logical-architecture.md:118 | |
| C4.7 | "Three logical destination roles are distinguished. They are independent of physical placement, execution topology and storage mechanism" | Decided (D4) | docs/architecture/domain/placement-and-lifetimes.md:49 | |
| C4.8 | "Separate sessions do not require separate destinations." | page text | docs/architecture/domain/placement-and-lifetimes.md:90 | |
| C4.9 | "Who works where, and how many at once, is execution topology." | page text | docs/architecture/domain/placement-and-lifetimes.md:87 | "how many at once" = concurrency, as topology. |
| C4.10 | "an environment may be removed without ending the work, the contribution or what others need from it" | page text ("a caution, not a model") | docs/architecture/domain/placement-and-lifetimes.md:212 | Closest to "performer lifetimes"; no performer-lifetime model exists. |
| C4.11 | "An Undertaking, an execution environment, a contribution, evidence and dependencies may have different validity and retirement conditions" (Independent lifetimes) | research vocabulary, "A caution, not a model to formalise" | docs/context/glossary.md:545 | |

### C5. Operational awareness: observation and intervention

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| C5.1 | "Four things are kept apart: observing that something is so, signalling it to someone, holding the authority to intervene, and carrying out an intervention." | Candidate (responsibilities wording) | docs/architecture/domain/operational-awareness.md:57 | |
| C5.2 | "It shows where intervention may be needed and does not intervene." | Candidate | docs/architecture/domain/operational-awareness.md:59 | |
| C5.3 | "Never become a competing source of truth." | Candidate | docs/architecture/domain/operational-awareness.md:84 | |

### C6. Capacity, concurrency, activation, scheduling, durable state

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| C6.1 | "Concurrency ... Whether pieces of work proceed at the same time." | Decided characteristic (wording page's) | docs/architecture/domain/undertakings-and-coordination.md:208 | Abbreviated across table cells. Concurrency is a characteristic of an arrangement; no capacity model. |
| C6.2 | "Durability ... How long, and how reliably, information about the coordination is kept." | Decided characteristic | docs/architecture/domain/undertakings-and-coordination.md:211 | Abbreviated across table cells. |
| C6.3 | "Sequence and parallel working are chosen for expected benefit, dependencies and interference (D-23): that work could run side by side is not a reason to run it so." | page text | docs/architecture/domain/work-packages-and-execution.md:508 | |
| C6.4 | "Preserve durable history, including significant decisions" (UCap-11) | Candidate placement | docs/architecture/domain/capabilities-and-realisations.md:98 | |
| C6.5 | "Request and outcome. Correlation, duplicate delivery, concurrent requests, durable requests, retries, side effects, cancellation, recovery" | Candidate / left to design | docs/architecture/candidate-realisations.md:507 | Durable requests and retries: mechanism questions only. |
| C6.6 | "The precise event representation, projection semantics, concurrency and delivery arrangement remain design work." | Decided (as left to design) | docs/context/architect-disposition-2026-12-17-event-horizon-intended-architecture.md:108 | |
| C6.7 | "The deployer should determine the service lifecycle." | Decided (12 Dec) | docs/plans/open-decisions.md:266 | About starting the Charter service, not activating work. |
| C6.8 | "No compulsory central runtime orchestrator is implied." | Decided (19 Dec) | docs/context/glossary.md:435 | |

### C7. The Cloud Kitty arrangement (evidence, with its limits)

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| C7.1 | "Research evidence, 18 December 2026. Evidence, not architecture and not a decision." | research evidence | docs/research/operation-living-blueprint-2026-12/README.md:21 | |
| C7.2 | "One Root Dispatcher session runs:" | research evidence, [Relayed] | docs/research/operation-living-blueprint-2026-12/README.md:120 | Persistent Lander per repository; a session per undertaking. |
| C7.3 | "No events are used." | research evidence, [Relayed] | docs/research/operation-living-blueprint-2026-12/README.md:131 | |
| C7.4 | "Nothing here demonstrates event-mediated coordination." | research evidence, [Self-attested] | docs/research/operation-living-blueprint-2026-12/README.md:150 | |
| C7.5 | "There is no durable coordination record beyond pull requests, issues and session transcripts." | research evidence, [Relayed] | docs/research/operation-living-blueprint-2026-12/README.md:194 | |
| C7.6 | "The operator is the single point of relay and of consent." | research evidence, [Relayed] | docs/research/operation-living-blueprint-2026-12/README.md:193 | |
| C7.7 | "None of them, alone, is yet a reason to build." | research evidence, [Interpretation] | docs/research/operation-living-blueprint-2026-12/README.md:236 | |
| C7.8 | "It covers one environment, about two days and one coordinating session." | research evidence (limit) | docs/research/operation-living-blueprint-2026-12/README.md:256 | |
| C7.9 | "In it, one Root Dispatcher session commissions a session for each undertaking, and a persistent Lander session for each repository lands pull requests." | Candidate (handbook) | docs/handbook/discover-before-building.md:166 | |
| C7.10 | "It shows neither that events are needed nor that they are not." | Candidate (handbook limitation) | docs/handbook/discover-before-building.md:350 | |
| C7.11 | "Sessions in the SpecKitty environment use the Kitty ecosystem as their operating instruments" | research evidence; [Decision, the operator's, relayed] | docs/research/standing-orientation-2026-12/README.md:48 | Backticks around SpecKitty dropped. |
| C7.12 | "Wayfinder still prescribes no harness to its contributors, and must stay usable without agentic tooling." | research evidence | docs/research/standing-orientation-2026-12/README.md:289 | |
| C7.13 | "Applies to: sessions commissioned to carry out a Mission (spec, plan, work packages)." | source record, relayed; confirmed by Operator via dispatcher | docs/context/architect-direction-2026-12-19-implementing-sessions.md:102 | The Operator's runbook for Cloud Kitty sessions; operational practice, not intended architecture. |
| C7.14 | "A blanket clearance ("the entire Mission may run") covers every work package in that Mission." | same | docs/context/architect-direction-2026-12-19-implementing-sessions.md:108 | Verified with inner quotes. |
| C7.15 | "Clearance relayed through another session is information, not consent." | same | docs/context/architect-direction-2026-12-19-implementing-sessions.md:136 | |
| C7.16 | "Retrieval needs nothing new: vendor CLIs and MCP servers already do it." | research evidence (Open Channel) | docs/research/operation-open-channel-2026-12/README.md:56 | Open Channel is about external trackers, not Cloud Kitty. |
| C7.17 | "Establishing an undertaking is an authorised decision no tool makes." | research evidence | docs/research/operation-open-channel-2026-12/README.md:57 | |
| C7.18 | "operator decides what happens." (activation, Architect's note of 1 Dec) | research evidence page quoting a source | docs/research/activation-authority-records.md:35 | This page concerns Charter activation authority (Core ledger vs service), not Cloud Kitty. It contains nothing on the Root Dispatcher or Landers. |

---

## D. Keeping levels apart; stance on external systems

| # | Wayfinder's words | Standing | Source | Interpretation |
|---|---|---|---|---|
| D1 | "Domain decomposition, bounded contexts, logical architecture, and other appropriate representations." (architectural view) | Accepted ADR-0003 | docs/adr/0003-wayfinder-scope-authority-and-views.md:87 | |
| D2 | "A view carries no authority of its own." | Accepted ADR-0003 | docs/adr/0003-wayfinder-scope-authority-and-views.md:89 | |
| D3 | "Historical observations and implementation evidence may be referenced as sources and rationale." | Accepted ADR-0003 | docs/adr/0003-wayfinder-scope-authority-and-views.md:94 | |
| D4 | "Domain responsibilities and semantic collaboration contracts precede decisions about their technical realisation." | Accepted ADR-0005 | docs/adr/0005-problem-space-direction-and-authority-over-meanings.md:114 | |
| D5 | "A component owns its technical contract. A domain responsibility owns the semantic meaning that the contract expresses." | Accepted ADR-0006 | docs/adr/0006-component-contracts-and-semantic-authority.md:87 | |
| D6 | "Distinguish intended architectural authority from current operational authority." | Accepted ADR-0006 | docs/adr/0006-component-contracts-and-semantic-authority.md:116 | |
| D7 | "Core's responsibility is the operational interpretation, execution and coordination of work." | Accepted ADR-0007 | docs/adr/0007-core-executes-work-and-consumes-established-governance.md:138 | Core as one realisation of operational coordination. |
| D8 | "A convenient product distribution is not an architectural ownership boundary." | Accepted ADR-0007 §5 | docs/adr/0007-core-executes-work-and-consumes-established-governance.md:275 | |
| D9 | "Standalone undertaking execution without requiring an active external service." | Proposed ADR-0011 quoting Decided answers A2 | docs/adr/0011-product-composition-provisioning-and-the-core-4-0-0-boundary.md:169 | |
| D10 | "These distinctions do not imply separate deployable applications." | Decided (19 Dec) | docs/architecture/logical-architecture.md:353 | |
| D11 | "A domain, a bounded context, a logical responsibility, a repository and a deployable service are five different things" | page text (view: bounded contexts) | docs/architecture/logical-architecture.md:768 | |
| D12 | "Naming a domain builds nothing." | page text | docs/architecture/domain/README.md:416 | |
| D13 | "Existing tools, external services, human practices, configuration and custom software are equally legitimate realisations." | page text (from direction of 7 Dec) | docs/architecture/domain/README.md:418 | |
| D14 | "Existing tools, external services, human practices, configuration and custom software are equally legitimate candidate realisations." | source record (direction 7 Dec) | docs/context/architect-direction-2026-12-07-cartography-clarification.md:42 | |
| D15 | "Where a specialised capability is absent, its responsibilities may be fulfilled through people, working agreements, documentation, existing tools or external systems." | source record (direction 14 Dec) | docs/context/architect-direction-2026-12-14-cartographers-compass.md:779 | |
| D16 | "Existing tools may be sufficient indefinitely." | handbook, quoting 7 Dec | docs/handbook/evolutionary-assessment.md:151 | |
| D17 | "External systems ... Ticket trackers, team-topology tools, CI, log analysis engines." | handbook table | docs/handbook/evolutionary-assessment.md:135 | Abbreviated across table cells. |
| D18 | "Strategic coordination may be adequately supported through issue trackers and design documentation." | source record (7 Dec) | docs/context/architect-direction-2026-12-07-cartography-clarification.md:46 | |
| D19 | "Independent capability maturity precedes automated composition." | source record (1 Dec) | docs/context/architect-direction-2026-12-01-ecosystem-composition.md:43 | |
| D20 | "Avoid speculative integration infrastructure and compatibility machinery without demonstrated need." | source record (1 Dec) | docs/context/architect-direction-2026-12-01-ecosystem-composition.md:97 | |
| D21 | "Manual composition is an investigative technique, not a mandatory waiting period." | source record (1 Dec) | docs/context/architect-direction-2026-12-01-ecosystem-composition.md:85 | |
| D22 | "Core is the adapting consumer of the intended Charter and Events contracts." | source record (1 Dec); Accepted as ADR-0004 | docs/context/architect-direction-2026-12-01-core-adapts.md:40 | Concerns Core vs Charter/Events, not third parties. |
| D23 | "Implementation convenience is not sufficient justification for changing an upstream semantic contract." | source record | docs/context/architect-direction-2026-12-01-core-adapts.md:51 | |
| D24 | "A separately deployed interoperability system is not supported by any scenario examined" | research evidence (Open Channel candidate) | docs/research/operation-open-channel-2026-12/findings.md:89 | |
| D25 | "Wayfinder already states most of the meaning, partly as decided direction and partly as candidates" | research evidence | docs/research/operation-open-channel-2026-12/README.md:41 | Also: "External tracker mappings do not define the domain model" is on no adopted page (elaboration-inputs.md:60). |

**Interpretation for D.** Wayfinder's stance toward external and
third-party systems is consistent and narrow: they are *legitimate
realisations of capabilities* (D13 to D18). Nothing found treats an
external system as a *reference model* for the domain, and nothing
defines a category of "supported instrument" in the intended
architecture. "Instrument" appears only as an operational, per-environment
ruling (C2.1 to C2.4, C7.11).

---

## E. Open decisions and questions bearing on A to D

| # | Wayfinder's words | Standing | Source | Bears on |
|---|---|---|---|---|
| E1 | "Still open. Who the accountable party is where the context does not say; whether delegation moves accountability." | Open (Candidate answer recorded) | docs/plans/open-decisions.md:617 | A3, delegated fulfilment |
| E2 | "Depends on it. ... delegated fulfilment" | Open | docs/plans/open-decisions.md:620 | A3 (abbreviated) |
| E3 | Recursion and delegated fulfilment (see A3.4) | Left to solution design | docs/plans/open-decisions.md:2316 | A3 |
| E4 | Objective ownership and commissioning (see A3.16, A4.9) | Open; "Decision required now? No." | docs/plans/open-decisions.md:2119 | A2, A4 |
| E5 | Recipes and binding governance (B26) | Open, decision required | docs/plans/open-decisions.md:1096 | B |
| E6 | Whether work in flight keeps its definition (B27) | Decided in part; Open | docs/plans/open-decisions.md:437 | B |
| E7 | "Concurrency and delivery ... Named as design work ... Open" (table row) | Open | docs/plans/open-decisions.md:202 | C6 (abbreviated) |
| E8 | "Coordination needs behind the relay burden." | Open (not yet stated) | docs/plans/open-decisions.md:2288 | C7, UCap-10/11 |
| E9 | "Packaging and deployment." (left to solution design) | Left to solution design | docs/plans/open-decisions.md:2339 | D |
| E10 | Who holds the legality of a change of standing | Decided 17 Dec; representations deferred (ruling 5) | docs/plans/open-decisions.md:131 | B |
| E11 | "Delivery into a native form is unexercised as a collaboration." | Open | docs/plans/open-decisions.md:2281 | C (harness) |

**About "R-1".** In Wayfinder at `cda6c10`, R-1 is the roadmap's first
ruling of 14 December, on Core #8039's release gate (B30). No R-1 on
lifecycle or step semantics was found in `docs/plans/`. The unmerged
Forward Bearings consolidated record uses "lifecycle transfer (R-1)"
(F5 below), which appears to be another register's numbering (likely
Saving Grace's); it was not verified.

---

## F. Glossary entries (docs/context/glossary.md at cda6c10)

| Term | Line | Standing in entry | Note |
|---|---|---|---|
| Objective | 78 | unmarked | "one Objective may motivate several" |
| Undertaking | 79 | Decided | "Earlier: "Mission", when that word named every committed pursuit" |
| Project | 80 | unmarked | context, not a level |
| coordination arrangement | 81 | Decided | "They are examples, not a partition, and other arrangements are legitimate." Not "mode". |
| Mission | 82 | Candidate description | "It need not follow a recipe or involve several actors." |
| Governed Operation | 83 | name kept (11 Dec); description Candidate | Core's "Op" is an implementation term |
| Mission Type | 84 | Decided | binding vs advisory open |
| progressive formalisation | 85 | Decided | |
| Work Package | 86 | Decided | size not predefined |
| Execution attempt | 87 | Decided | |
| Task | 100 | unmarked | performer's own division |
| Campaign | 102 | unmarked | presentation, not a layer |
| delegated pursuit | 103 | unmarked | earlier "child Mission" |
| Dispatcher | 163 | unmarked | "An actor, not a session." |
| Operator | 164 | unmarked | instruments as an environment bound |
| Auftragstaktik | 165 | Candidate | |
| Strategic / higher-level / Operational coordination | 390-392 | Decided distinctions | higher-level name provisional |
| Mission Engine, lifecycle interpreter | 410 | Candidate | |
| Mission definition | 412 | Candidate | |
| lifecycle | 413 | Candidate | |
| child Mission | 420 | Candidate | "The general term is delegated pursuit." |
| execution provider | 428 | unmarked | |
| harness | 429 | unmarked | |
| Operation (as in Operation Rosetta) | 457 | unmarked | working name of this repository's undertakings |
| operation (senses) | 608 | words with more than one sense | four senses |
| **Performer** | none | — | No entry. "performer" used in plain sense. |
| **instrument** | none | — | No entry; appears only inside "Operator". |
| **Op** | none of its own | — | Only inside Governed Operation and the senses of "operation". |

---

## G. Silences

Searched with `grep -rn -i` across `docs/` (and separately across
`docs/architecture docs/adr docs/plans docs/handbook docs/context
docs/operations` to exclude research) for: `recurs`, `nest`, `child`,
`campaign`, `programme`, `portfolio`, `initiative`, `instrument`,
`execution instrument` (0 hits anywhere), `engine`, `harness`,
`schedul`, `timer|cron|periodic`, `event-triggered|triggered by|wake`,
`capacity`, `concurrency limit|rate limit|throttl|quota|budget`,
`durable state|durable execution|workflow engine|orchestrat`,
`cycle prevention|prevention of cycles|cyclic`, `recipe ... compose`,
`third-party|external system|existing tool|vendor`,
`performer lifetime|persistent session|long-lived`, `step semantics`.

No statement (decided, candidate or open) was found on:

1. **Scale as a dimension of the model.** Beyond "Scale changes the need,
   not the concern" (A4.4) and the independence of the Undertaking from
   the number of actors or Work Packages (A1.3), nothing names scales or
   says how one model spans them.
2. **An Undertaking directly containing, spawning or depending on another
   Undertaking** other than through a Work Package's delegated fulfilment
   (A3.1). No Undertaking-to-Undertaking dependency, and no "part of"
   relation, is stated. Dependencies are stated between pieces of work.
3. **Execution instrument as a concept.** "execution instrument" has zero
   hits; "instrument" is operational only (C2.1, C2.4, C7.11). No
   statement on how one conceptual model is executed through several
   instruments, or on what makes something an instrument.
4. **Time-triggered or event-triggered activation of work**, scheduling,
   wake-ups, timers, recurring runs: nothing beyond "no ... scheduler"
   in a candidate realisation (C2.12).
5. **Capacity management** (how many performers, rate limits, quotas,
   admission): none. Concurrency appears only as an arrangement
   characteristic (C6.1) and as "execution topology" (C4.9).
6. **Durable execution state of a running coordination** (as opposed to
   durable history/records): only "durable requests, retries" as an open
   mechanism question (C6.5).
7. **Performer lifetimes** (session vs actor lifetime, persistent
   performers such as a Lander): none in the intended architecture; the
   Dispatcher entry says "An actor, not a session" (C1.8) and
   environments may be removed without ending work (C4.10).
8. **Definitions invoking other definitions** (a Mission Type invoking a
   Mission Type, sub-recipes), and **cycles among definitions**: none,
   except "composed from several" (B2), "specify or reference" a
   lifecycle (B5, B8) and Charter's relayed L-5 cross-pack references
   (B25). Cycles appear only for delegated fulfilment at run time
   (A3.10, B24) and as design-session question 6.3.
9. **Multiple parents** for a delegated pursuit: asked (A3.23), never
   answered.
10. **"Operation" as a domain concept** for a programme of efforts: none;
    the glossary keeps it as a working name (A4.10).
11. **Whether a Governed Operation (or an Op) can coordinate a Mission,
    or a Mission be a step of an Op**: none.
12. **Lifecycle/step semantics under an "R-1"**: none in Wayfinder (E,
    "About R-1").

---

## Relayed, unmerged branch f84231d (origin/research/operation-forward-bearings)

| # | Words | Standing | Source | Bears on |
|---|---|---|---|---|
| F1 | "Recipients: Root Dispatcher and relevant active sessions" | relayed, unmerged f84231d; source record, "Authority: Operator / Architect", not confirmed in a public record | f84231d:docs/context/architect-disposition-2026-12-20-forward-bearings.md:57 | C7: the Root Dispatcher as addressee of Operator/Architect dispositions. |
| F2 | "These are not unconditional additional Work Packages." | relayed, unmerged f84231d | f84231d:docs/context/architect-disposition-2026-12-20-forward-bearings.md:156 | A5: findings handed to a Mission as inputs; the Mission decides its own WPs. |
| F3 | "The Mission shall assess their relevance to its intended responsibilities, supported consumer journeys and existing scope." | relayed, unmerged f84231d | f84231d:docs/context/architect-disposition-2026-12-20-forward-bearings.md:158 | A5, Auftragstaktik in practice. |
| F4 | "Reframe them as one definition-driven lifecycle undertaking against the current Wayfinder direction." | relayed, unmerged f84231d | f84231d:docs/context/architect-disposition-2026-12-20-forward-bearings.md:188 | B28: several issues gathered into one undertaking. |
| F5 | "Standing compatibility rule, not a date: every Core without the lifecycle transfer (R-1) refuses a pack that declares a lifecycle" | relayed, unmerged f84231d; candidate recommendation | f84231d:docs/research/operation-forward-bearings-2026-12/consolidated.md:92 | E, "About R-1". |
| F6 | "Do not introduce a compulsory Charter activation merely to satisfy the operational instrument." | relayed, unmerged f84231d | f84231d:docs/context/architect-disposition-2026-12-20-forward-bearings.md:216 | C2: "operational instrument" = released tool. |
| F7 | "Whether Open Packs or Wayfinder establishes governance is an operational choice distinct from Core release readiness." | relayed, unmerged f84231d | f84231d:docs/context/architect-disposition-2026-12-20-forward-bearings.md:214 | |
| F8 | "Relay the relevant dispositions to the active sessions, particularly Saving Grace, A2, the Core Lander, Charter and the Wayfinder reconciliation session." | relayed, unmerged f84231d | f84231d:docs/context/architect-disposition-2026-12-20-forward-bearings.md:228 | C7: relay-based coordination continues. |
| F9 | "No large new implementation programme is required." | relayed, unmerged f84231d | f84231d:docs/context/architect-disposition-2026-12-20-forward-bearings.md:90 | Bounds any synthesis toward building. |
| F10 | "Our priority is to complete and qualify the intended architectural increment, not to introduce additional obligations while removing the incumbent implementation." | relayed, unmerged f84231d | f84231d:docs/context/architect-disposition-2026-12-20-forward-bearings.md:236 | |
| F11 | "Candidate recommendations, evidence and limits. Nothing here is an accepted architectural decision." | relayed, unmerged f84231d | f84231d:docs/research/operation-forward-bearings-2026-12/README.md:19 | |
| F12 | "Nobody outside the commissioning arrangement has reviewed the set." | relayed, unmerged f84231d (research) | f84231d:docs/research/operation-forward-bearings-2026-12/README.md:181 | |

---

## Tensions or ambiguities found

**T1. Is a delegated pursuit an Undertaking?** The work-packages page
says "A Work Package may be fulfilled through a further Undertaking"
(A3.1) and operational coordination repeats it (A3.3), while the worklist
holds open whether that pursuit is "an Undertaking, a nested arrangement
or an attempt" (A3.4), INV-08 uses the neutral "further pursuit" (A3.6),
and the critical review rejected the "further Undertaking" reading because
"actors commission" (A3.26). The page wording leans one way; the standing
is open. Related: a dispatcher handing a whole WP to a specialist yields
"an attempt" (A5.6), which is a third reading.

**T2. Recursion "preserved" vs nesting "open".** The domain hub records,
under a Decided section, that "Recursive composition and independently
progressing undertakings are preserved" (A3.13), and the 14 December
direction says "Preserve recursive composition" (A3.14). Yet how far
nesting is part of the architecture (A3.2, A3.4), and whether programmes
compose recursively (A3.16), are open, and nesting is "unexercised"
(A3.5). Preservation is a constraint without a defined construct.

**T3. Same mechanics vs not same representation.** The 29 November
confirmation said "The recursive mechanics are identical at every level"
(A3.19); the adviser's candidate says "not necessarily identical in
representation" (A3.20); INV-08 generalises to "The same work semantics
apply at every level" without a source record (A3.6). Semantics, mechanics
and representation are three different claims, and only the first is
current Candidate intent.

**T4. Two-level definitions vs one recursive concept.** D-1 decides that
"Mission-level progression and Work Package progression need not share an
identical state machine" (B8): definitions are stated at two named levels.
The recursion statements say there is "no special entity per
organisational level" (A3.8, A3.21). Whether a delegated pursuit's
lifecycle is a Mission-level or a WP-level definition, or both at once, is
not addressed.

**T5. Operational coordination may not spawn Undertakings, but a WP may be
fulfilled through one.** "Coordination establishes no follow-on
Undertaking" (A2.9) and "Capability is not authority ... to establish
further Objectives" (C1.9) sit beside A3.1. Who establishes the further
Undertaking that fulfils a WP is unstated; the organisational answer
("who answers") is open (E1).

**T6. "Operation" as a name.** The glossary limits "Operation X" to "a
research or documentation undertaking of this repository" (A4.10), but
source records use "Operation Cloud Kitty" for an operational arrangement
(C7.13 source note) and "Operation Saving Grace" for Core work. Usage has
drifted beyond the glossary's scope; this is terminology drift to raise,
not to fix (ways of working, "Terms and shared language").

**T7. One Objective, several Undertakings: Candidate or settled?** The
domain page marks it Candidate (A2.1); the glossary states it without a
mark (A2.2), and strategic coordination's responsibility wording assumes
it (A2.3). Minor, but a synthesis should cite the domain page's standing.

**T8. ADR-0008's standing.** The direction it gathers is Decided through
three relayed-and-confirmed source records (B5 to B16), but the ADR is
Proposed (B17). A synthesis should cite the source records, not
ADR-0008, as the authority.

**T9. "Instrument" is operational only, yet the research question uses it
architecturally.** Wayfinder ties "instruments" to an Operator's
per-environment ruling that "governs how work is done in that
environment, not what Wayfinder intends" (C2.2). A synthesis treating
"execution instrument" as a domain concept would be introducing a new
term, not reusing one.

**T10. Engine fit at the small end.** The candidate lifecycle interpreter
is a "Poor" fit for a Governed Operation and for human-led work (C2.14),
while D-12 rejects "a lighter second path beside a heavy one" as
insufficient (A6.11). One model, several realisations is consistent with
both; one engine for every scale is not supported by either.

---

## Verification notes

- Each quotation above was checked by a script that joins the cited line
  with the following lines, strips Markdown emphasis and link syntax, and
  searches for the quoted text. Quotations marked "Abbreviated" or
  "across table cells" contain " ... " between two verbatim fragments;
  each fragment was checked separately. Quotations marked "Verified with
  inner quotes" contain the source's own double quotes.
- Bracketed words such as [scope] or [worklist] are my completions of a
  sentence whose remaining words are link text; they are outside the
  quotation proper.
- Not verified: anything in Charter, Core, Open Packs or Events (only
  Wayfinder was read); the PDF behind the 17 December agreed design;
  Charter's L-1 to L-7; the Saving Grace numbering behind "lifecycle
  transfer (R-1)".
