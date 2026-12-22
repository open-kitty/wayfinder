---
okf_version: "0.2"
title: "Operation Ancestral Debt, evidence: the opposed review"
description: "The opposed reviewer's 22 findings and dissent on the first draft of Operation Ancestral Debt. Evidence, kept as returned."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, evidence, ancestral-debt, review, opposed]
related:
  - research/operation-ancestral-debt-2026-12
---

> [!NOTE]
> **Research evidence, kept as returned.** The report of an opposed reviewer, asked to argue against the first draft as hard as the evidence allows, 22 December
> 2026. Its text is unchanged; only the front matter and this note are
> added. The reviewer was started by the research session with a written
> task, on the same harness and model family, without the session's context
> or conclusions. It is a structured self-check, not independent review.
>
> It describes the **first draft**. The pages were rewritten afterwards, so
> its quotations, line numbers and headings no longer match them. What was
> done about each finding is in [reviews](./reviews.md). Paths that begin
> `/tmp/claude-0/s/180076782443/scratchpad/` are the session's scratch
> space, which no longer exists.

# Operation Ancestral Debt — opposed review

Reviewer stance: opposed by brief. Not balanced, not a prose review. No file of the draft or of any
repository was edited.

**What was reviewed.** `docs/research/operation-ancestral-debt-2026-12/` in the Wayfinder working tree:
`README.md`, `commission.md`, `census.md`, `chronology.md`, `chains.md`, `explanations.md`, and
`evidence/` (brief, reproduction, line-series, deleted-gates list read in full; the five chain reports
and `core-records.md` read by targeted search for the passages each finding rests on, not cover to
cover). The draft was being edited during the review (`chronology.md` 17:25, `chains.md`, `README.md`
and `evidence/reproduction.md` 17:30 local). Findings quote the text as it stood at 17:30. One error I
had prepared (the specimen floor "twelve hours old") had been corrected to "a day and a half" by then
and is not raised.

**Primary sources used.** Core `/home/user/open-kitty/spec-kitty` at `fc3e52318e`, base `eacde182`,
result `e7ad884e`, read with `git show/log/grep/diff/ls-tree` only. Open Packs at `c29d6da`. GitHub API
for Core issues 832, 461, 2196, 8394, 8399, pull requests 348 and 8393, Actions run 50831480534 and
job 156879844855. Nothing from Core was executed.

**Disclosures.** (a) A `git grep` in the local `spec-kitty-charter` clone triggered git's background
auto-pack there; no ref or content changed, but the object store was repacked. (b) To see whether
Open Packs' directive text had changed after `c29d6da`, I made a shallow clone into the scratchpad
(`opp/op-head`, head `ccf775e`): the directive and tactic are unchanged. (c) The package counts in
finding 6 come from my own re-implementation of the guard's enumeration over `git ls-tree` output
(`scratchpad/opp/pkgcount_tool.py`); it reproduces the two counts the record gives (156 and 152),
which is the only validation it has. (d) The Charter service's content was not read beyond one
file listing; where I say the draft left something untested, I have not tested it either.

Severity: **Blocking** = wrong or unsupported and a reader would be misled. **Material** = overstated,
needs qualification. **Minor**.

---

## Findings

### 1. The hub states candidate mechanisms as causes — Blocking

**Claim attacked.** `README.md` § Findings in brief: "3. **It grew because** content and its
interpreter shared one home." "4. **It persisted because** retirement was decided without an ending
condition." "6. **It was hard to remove because** the rule that closed defects tied each gate to its
subject." `explanations.md` § Short answer: "It became **extensive** because … **persistent** because …
**difficult to retire** because …".

**Counter-evidence.** The same body says, in `explanations.md` line 29–31, "Every explanation is a
candidate: seeing each link in a history does not show that one caused the next", and under each
mechanism lists a competitor it "cannot rank" (mechanism 6) or concedes is "true of parts of the
record" (mechanism 4). The hub and the short answer are what will be read and quoted; they drop the
candidate status and use "because" eight times. Findings 2–6 below show that three of those "because"
clauses are contradicted by the draft's own data.

**Smallest change.** Rewrite README findings 3, 4, 6, 7, 8 and the short answer as "candidate:" with
the competitor in the same sentence, or replace "because" with what was observed (sequence, not
cause).

### 2. "Extensive": the draft's own series shows no disproportionate growth to explain — Blocking

**Claim attacked.** `explanations.md` § Short answer: "The package became **extensive** because content
and its interpreter shared one home, so every question about content was answered with code."
Mechanism 1, "Competes": "the governance packages were about a fifth of `src`, so **part of** the
growth is the project's general rate."

**Counter-evidence** (computed from the draft's `evidence/line-series.txt`, summing the lineage trees
`src/doctrine`, `src/charter`, `src/glossary`, `src/specify_cli/{constitution,charter,glossary,doctrine}`):

| Date | `src` | governance | share |
|---|---:|---:|---:|
| 1 Mar | 115,359 | 23,092 | 20.0% |
| 1 May | 218,769 | 60,087 | 27.5% |
| 1 Jul | 344,265 | 91,553 | 26.6% |
| 1 Sep | 445,839 | 86,134 | 19.3% |
| 13 Oct | 503,022 | 92,873 | 18.5% |
| 20 Dec | 539,097 | 102,953 | 19.1% |

The governance share of `src` was the same one week after the package was born (20.0%) as at the base
(19.1%). Its only rise is April (PR 348, one landing) and its fall is the authored content leaving
`src` in August. After May it never grew faster than the rest of Core. By commits it is smaller
still: commits touching the governance source are between 3% and 13% of all non-merge commits in
every month February to December (e.g. July 152 of 1,187; October 218 of 3,326; November 121 of
4,438; my path list, so approximate).
Not "part of" the growth is the project's rate: on this series all of it after May is. A
governance-specific mechanism (content with interpreter) cannot be the explanation of an extent that
is not governance-specific; whatever made `src` grow 4.7× and `tests` 13× between 1 March and
20 December made this package grow with it.

Second, the mechanism does not address what was removed. A1 is 106,107 lines of *interpreter*
Python; the authored content had already left (53,179 lines on 19 October, by the draft's own
chronology). An interpreter is needed wherever the content lives; it now lives in the Charter
service. Separating content from interpreter "from the first day" would have moved YAML, not removed
the layers, activation and ledger the draft counts.

**Smallest change.** State the share series on `chronology.md` § Size over time; change the short
answer to say that the package grew at the rate of Core as a whole and that its extent is therefore
mostly a question about Core's growth, which this research did not study; demote mechanism 1 to what
it can support (why the *interpreter* was in Core and not a service).

### 3. "Difficult to retire" is the commission's premise, never measured, and the record contradicts it — Blocking

**Claim attacked.** `explanations.md` § Short answer: "It became **difficult to retire** because the
rule that closed each defect also tied each gate to the continued existence of its subject."
Mechanism 6: "a deletion that preserved behaviour surfaced as hundreds of failures". `chains.md` § 3
Terms: "Incidental-verification rigidity (CG-MEC-017) fits directly: a deletion that preserved
behaviour surfaced as reds."

**Counter-evidence.**
- *Duration.* Mission scaffold `6d9b7fca4a` 2026-12-18T04:24Z; lane tip `572090f1b5` 2026-12-21T09:05Z;
  PR 8393 opened 2026-12-21T15:11:45Z, merged 20:56:30Z (API). A removal of 28% of Core's production
  Python (144,938 of 512,710 lines), with a new provider seam and a consolidated migration, took
  3.7 days from scaffold to merge and 5 h 45 min from pull request to merge. The first complete CI
  run on the pull request (15:14Z, head `bd4733f76b`) failed; CI Router was green at 17:13Z on
  `a277de478`. The draft gives no baseline against which this is "difficult".
- *Proportion.* At the base, test Python is 1,406,624 lines against 512,710 of `src`: 2.74 lines of
  test per line of source tree-wide. The removal took 2.31 (335,377 / 144,938; the census's own
  "2.3"). It took 28.3% of production Python, 23.8% of test Python, 15.6% of gate code
  (18,780 / 120,400) and 17.6% of gate files (49 / 278). The governance package was *less*
  test-bound and *less* gate-bound than the rest of Core. The cost was ordinary for this
  repository; if anything is to be explained it is the repository's norm, not this package.
- *It was not behaviour-preserving.* The first landed commit is `refactor!: remove the governance
  packages…`; the census itself cites the breaking-changes entry and the removed command groups.
  CG-MEC-017 is defined in Common Ground as "Tests of incidental structure make
  **behaviour-preserving** changes fail". Tests that fail when their subject is deleted on purpose
  are not that mechanism. The term is misapplied and with it the main evidence for mechanism 6.
- *"Hundreds of failures"* has no source. The evidence gives "about 90 CI-wiring tests" and "~80
  failures across ~35 test files" (`core-records.md` line 150), and "2 failed, 3277 passed" on the
  last full run (issue 8399).
- The draft's own counterexample: "Removal happened whenever a decision asked for it."

**Smallest change.** Say in the short answer that difficulty was the commission's premise and was not
established; give the durations and the four proportions; withdraw "a deletion that preserved
behaviour" and the "fits directly" for CG-MEC-017; replace "hundreds" with the two recorded figures.

### 4. Mechanism 5 misreads its one named case, and is refuted by its own condition — Blocking

**Claim attacked.** `README.md` finding 5: "**Preserving the incumbent's exact behaviour beat
retirement.** A planned removal of the legacy Mission Type loader became 'extend, not retire' under a
requirement that golden tests stay green, by recorded operator decision". `explanations.md`
mechanism 5: "When a retirement met one of these, the retirement yielded"; "*Refuted if* the
re-scoped retirements were abandoned for other reasons their plans record; those plans were not all
read." Lesson 4: "A preservation requirement with no one relying on the preserved detail turned
retirements into extensions." Table row "21 September … The retirement yielded".

**Counter-evidence.** `kitty-specs/mission-type-canonical-source-01M302V9/spec.md` at `eacde182`,
§ "Re-scope (2026-09-21, operator decision)": "WP03 discovered that the charter/doctrine tier does
**not** carry built-in path/artifact data equivalent to legacy `mission.yaml`, and the two encode
*different concerns* … `path_conventions` is unpopulated (`null`) for all built-ins, and the token
sets diverge materially. Therefore 'retire the resolver and converge everything onto charter' is the
**full #2652 epic** … not this slice." The slice was re-scoped to fix two P1 user defects (#3831, an
org Mission Type silently loaded as software-dev; #4088). "NFR-001 safe" is one parenthesis in that
paragraph. The recorded reason is that the successor could not carry the data, which is exactly the
"other reason" the refutation condition names, and it is in the *spec*, not an unread plan. The
"no one relying on the preserved detail" in lesson 4 is unsupported: the golden shards are of
`spec-kitty accept`, a user command.

**Smallest change.** Quote the re-scope's stated reason; withdraw README finding 5 and lesson 4 or
restate them as "one case, in which the record gives a different reason"; mark mechanism 5 as
refuted for chain 5 by its own condition.

### 5. The February rows rest on a misreading of the ADR, and contradict the draft's own counterexample — Blocking

**Claims attacked.** `explanations.md` mechanism 2: "'One process, one repository, files on disk' was
implicit in February. The first record to state it is the October proposal for a service. The
rejected option of February, an external service, carries no reasoning". § What could have been
challenged earlier: "Each is a point where the record shows the choice was open … 23 February | An
external home for doctrine | Listed as an option; no reasoning against it". Lesson 6: "One line in
February would have fired in April." `README.md` finding 2.

**Counter-evidence** (`docs/adr/2.x/2026-02-23-1-doctrine-artifact-governance-model.md` at `eacde182`).
- The ADR is retrospective: "2.x introduces a doctrine layer that **did not previously have an
  explicit ADR**. We now have: 1. Typed doctrine artifacts under `src/doctrine/` …". The code landed
  on 22 February (the draft's own timeline). The record documents a choice already made; it does not
  "show the choice was open".
- Decision driver 2: "Keep governance artifacts **local-first and repository-native**." That is the
  assumption, stated in February, and it is the recorded reason against option 3. `chains.md` § 1
  quotes this very phrase as the assumption. So "written down only when it was withdrawn" and "no
  reasoning" are both contradicted by a sentence the draft quotes.
- Option 3 reads "Move doctrine **selection/generation** to an external service". It is not "an
  external home for doctrine" (a content repository). The alternative the draft argues for was not
  the option on the page.
- The draft's own counterexample (`explanations.md` § Counterexamples): "No service and no content
  repository existed in February; shipping inside the package was the only distribution available."
  A choice cannot be both "open" and "the only distribution available".
- The trigger in lesson 6 ("when governance must be shared across repositories") is worded with
  knowledge of issue 832. And issue 832 (created 2026-04-27) answered that need with "a single
  maintainable **org doctrine repository**": content in a separate home, read by Core. The
  refutation condition of mechanism 1 ("a separate home was weighed for the organisation layer") is
  met for content by the issue itself.

**Smallest change.** Remove the 23 February row; rewrite mechanism 2 as "the assumption was stated
as a driver in February and not revisited when issue 832 arrived"; delete "One line in February
would have fired in April" or label it hindsight.

### 6. The specimen: the September ADR did not argue against the September floor — Blocking for the "did not reach the rule" reading

**Claim attacked.** `chains.md` § 4: "It drew the distinction that settles the matter: … a floor on a
count of good things 'has no fixed point … so the pin must be chased forever'." "Twelve days later a
new floor was written under it". "Candidate reading. The lesson was learned, written down and
applied to four instances. It did not reach the rule that generates instances". Assumptions row:
"The floor follows the recipe of `DIRECTIVE_043`".

**Counter-evidence** (Core ADR `docs/adr/3.x/2026-09-14-1-…` at `eacde182`; guard history).
- The ADR's sentence is: "A **goodness floor** — a minimum count of *good* call sites, **pinned
  within a margin of live** — has no fixed point: good call sites grow with the codebase, so the pin
  must be chased forever." The draft's ellipsis and paraphrase drop "pinned within a margin of live".
  That qualifier is the whole case: the floor it deleted was 153 against a live 157 with a
  two-sided band of 4, re-pinned 23 times in 63 days *by growth*.
- The ADR keeps non-vacuity floors of other kinds in so many words: the directive's mandate "is that
  the gate not pass vacuously"; the tactic's examples are `assert canonical_call_count >= 1`; it
  retains `test_module_shard_registry.py` "whose own non-vacuity floor is *derived* (`ceiling // 2`),
  not pinned"; it keeps the ceiling's margin clause as "the actual non-vacuity guard".
- The floor of 26 September was `> 200` against 222 enumerated packages (my count at `f290c7c3af`;
  239 at the base): one-sided, a round number 9.5% below live, never re-pinned in 86 days of growth.
  It is not the kind the ADR measured and deleted. Honest limit of this point: a 9.5% margin is not
  large, and the floor did share the property that a big deletion moves it.
- The act the ADR did argue against, re-pinning to the measured count, happened once in this file,
  on 20 December, inside the removal (`f7867c1063`). That is one author under a four-day deadline,
  not a rule generating instances.
- No record ties the guard to the directive. `kitty-specs/ci-coverage-honesty-01M3CZVN/` at
  `f290c7c3af` contains no mention of `DIRECTIVE_043`, #4315, "census-floor" or "concrete floor"
  (`git grep`), and the commit message does not cite it. "Follows the recipe" is conjecture; the
  draft concedes the planning record "was not read for it" and I found nothing in it.
- "The organisation had already reasoned this through" is contradicted by the next paragraph of the
  draft: the ADR *kept* the margin clause that failed in the same job. The September reasoning was
  not "numbers that deletions move are bad".

**Smallest change.** Restore the elided qualifier; say that the September floor was of a kind the ADR
left alone and the December re-pin was of the kind it deleted; reduce the candidate reading to the
December act; mark "follows the recipe of DIRECTIVE_043" as unevidenced. README finding 7 follows.

### 7. The specimen did not "become a retention constraint" and did not "obstruct" — Material

**Claim attacked.** `chains.md` § 4 row "How the count became a retention constraint": "The same
branch then deleted more … had been written by the removal it obstructed." `evidence/reproduction.md`:
"Which four packages separate 156 from 152 was not reconstructed: that needs the guard's own
enumeration library to be run".

**Counter-evidence.** The four are reconstructible from tree listings: `kernel.hasher` (lane
`5ffe19a88e`, 20 Dec 02:35Z, 39 minutes after the floor was written), `kernel.sibling_paths` (lane
`91081bbe17`, 03:05Z), `specify_cli.tracker` (main's own `cb7f953327` "retire the tracker
integration", taken in at the closeout rebase; `core-records.md` line 452 says "not this Mission's
removal"), `specify_cli.plan_validation` (`25a1de6d88`, 21 Dec 13:56Z). So: the pin was false on its
own lane within the hour, stayed false through 437 further lane commits and about 37 hours without
anyone meeting it, was already false (153) in the landed commit `76775a11e1` the draft cites, and
first failed on the pull request's first complete CI run. Its replacement was authored 22 minutes
later (the draft's own figure). One of the four packages left through a different change on main.
Nothing was retained and nothing was obstructed beyond one sixty-second job. What the specimen shows
is that the gate was not run during lane work.

**Smallest change.** Name the four packages and their commits; replace "retention constraint" and
"obstructed" with what happened; correct the reproduction note.

### 8. The specimen's "alternative" was already in the file and has the worse record — Material

**Claim attacked.** `chains.md` § 4 Alternatives: "Tie the proof that the scan ran to something that
does not move with the tree: named packages the walk must reach". Reinforcement: "None for 86 days".

**Counter-evidence.** At introduction (`f290c7c3af`) the same test already asserts
`"specify_cli.merge" in packages` and `"specify_cli.mission" in packages` on the two lines above the
count. The named anchor broke two days later on a legitimate rename (`f5c15f9f88`, 28 September,
`merge`→`consolidation`); a named data package was edited out on 9 October (`b89f353c89`) and another
on 20 December. In this file's history named assertions needed three edits for legitimate change in
86 days and the count needed none. Named packages do move with the tree. The alternative is not
shown to have been cheaper; it is shown to have cost more until the day of a 28% deletion.

**Smallest change.** Record the anchors' own history beside the alternative and drop "does not move
with the tree".

### 9. Mechanism 4 (no ending condition) explains fifteen days, and omits the release run — Material

**Claim attacked.** `explanations.md` mechanism 4: "None of these carried a date … so its issue queue
kept running, and defects were repaired in code already decided against." README finding 4: "The
bundled Mission Types 'should eventually be deleted' for 160 days."

**Counter-evidence.**
- The replacement did not exist. The draft: "No Core commit was found reading governance from the
  service at run time before mid-December." ADR-0007 and rc9 are 16 December, deletion is ruled on
  18 December, the removal lands on 21 December. The incumbent was deleted five days after its
  replacement was consumable. A date written on 19 October would not have built the service sooner.
- The "decided against and still growing" window is 19 October to 3 November: fifteen days, covered
  by a recorded decision (the oracle), after which net growth is 185 lines. Governance gate creation
  also stops there (of the 49 deleted gates, the last is 3 November). The control loop responded to
  the ruling within days.
- Release pressure is absent from "Competes". rc5, rc6, rc7 are 2, 8 and 15 October and rc8 is
  9 November; this code shipped in each. Of the 214 commits touching `src/charter/*.py` after
  13 October, 123 are fixes and 119 carry an issue number in the subject. Fixing what is about to be
  released is the simpler reading of "repairs in code decided against".
- "160 days": the draft's own chain 5 says the data "left `src` in August and Core in October",
  22 and 97 days after the ADR.
- "*Refuted if* the repairs … are shown to have been weighed against it" asks for weighing to appear
  in commit messages, where it would not be written. As worded it cannot be refuted from the sources
  read, and the draft concedes the two-of-273 figure is "silence".
- In fairness to the draft: repository-wide commits peaked in November (4,438) while governance
  commits fell (121), so the stop of 3 November is not a release freeze. That separates what
  `chronology.md` says "cannot be separated".

**Smallest change.** Add the release-candidate dates and the replacement's readiness to "Competes";
change "160 days"; restate the refutation condition as something the issue triage could show, or say
it is not checkable.

### 10. Mechanism 6: "each gate" is false, and a deleted gate is what made the deletion tractable — Material

**Claim attacked.** `explanations.md` mechanism 6 heading "The rule that closed defects tied **each**
gate to its subject"; "Under that recipe a subject cannot shrink without reds"; "*Refuted if* a
comparable deletion in a tree without the recipe shows the same cost."

**Counter-evidence.** By the draft's own counts, 13 of the 49 deleted gates carry a count; 229 of 278
gate files survive and 88 were edited, so 141 (51%) were neither deleted nor touched by a 28%
deletion. The tactic's own examples are `>= 2` and `>= 1`: a subject can shrink to one call site
without a red; only elimination trips it, and at elimination the gate goes with its subject.
`test_runtime_charter_doctrine_boundary`, one of the deleted 49, is named in at least five fix
commits that repaired real boundary violations (`f16633930`, `7cee805fa`, `32bef085a`, `c3b591e3f`,
`55397f1eb`); that boundary is what the draft calls "the thing that made deletion tractable". The
refutation condition names a tree that does not exist and cannot be checked; the checkable proxy
(finding 3, proportions) goes against the mechanism.

**Smallest change.** "Some gates" with the counts; credit the boundary gate by name under mechanism 6;
replace the refutation condition with the proportion test.

### 11. "No response asked whether Core should hold the thing at all" is hindsight — Material

**Claim attacked.** `explanations.md` H4: "a narrower form holds … no response asked whether Core
should hold the thing at all". `chains.md` § 3.

**Counter-evidence.** Before 12 October no decision had moved governance out of Core; the question
was not available to an author closing a defect in August. Of the 49 deleted gates, 40 predate the
Charter repository (`evidence/deleted-gates-intro.txt`). The nine after it fall between 14 October
and 3 November, when Core's Python was, by recorded decision, the oracle its replacement had to
match; keeping it correct was the course of record. The set of cases where the question was open and
unasked is, on this evidence, empty. The twenty families were also not drawn at random ("Twenty of
the 49 gates traced", T3 § 4), so "nine of twenty" and "all nine" are not rates.

**Smallest change.** Say how the twenty were chosen; restrict the narrower form to the post-October
gates and state that those fell inside the oracle month.

### 12. "Moving was recorded as progress" rests on one subject line — Material

**Claim attacked.** `explanations.md` mechanism 8 heading; README finding 8; "*Refuted if* a move is
shown to have reduced the later cost of removal; the kernel-only import boundary kept across the
moves did, and is the exception."

**Counter-evidence.** `chains.md` § 2 itself: "The record does not hide this: the Mission says 'This is
an architectural refactor, not a term flip' … The ambiguity is in the subject line only." So the
record did not record a move as progress; one commit subject used the word "retire". The refutation
condition is met by the draft's own exception and then set aside; with the two moves it concedes
were real transfers (53,179 lines out on 19 October reduced the December removal by that much),
three of eleven count against the mechanism. The competitor is the simpler statement: the home of
the governance code has nine dated rulings or records between 2 August and 18 December in the
draft's own chronology (wheel, Open Packs, term, service, names, own repository, replace, service
first, delete first), at least four of which changed the destination, and the code followed each
within days. The August move was also made on two diverged lines: the merge of
5 September (`2554bd13ad`) joins 800 and 1,996 commits made in seventeen days.

**Smallest change.** Retitle to what was observed ("the code moved each time the ruling on its home
changed"); move the direction-change count from "Competes" to the statement.

### 13. Mechanisms 1, 2, 3, 7: refutation conditions that cannot fail, and one re-description — Material

**Claim attacked.** `explanations.md` § Candidate mechanisms, "Refuted if" under 1, 2 and 7; mechanism 3.

**Counter-evidence.** 1 and 2 are refuted only by finding a specific document; absence of the
document counts as support, and most pull request reviews and plans were not read (README § Limits).
7: "*Refuted if* the later authors are shown to have known and applied the correction" — an author
who applied it would have produced no instance, so the condition is satisfied only by the absence of
the thing explained. 3 ("Successors arrived without their predecessors leaving") has no refutation
condition at all and restates the outcome (duplicates existed) as its cause. Mechanism 2 gives no
path from "not written down" to extent, and offers a competitor ("stating it would have changed
nothing") it has no evidence to choose against.

**Smallest change.** For each mechanism either give a condition a named source could meet, or say
"not falsifiable on the sources read". Label mechanism 3 as a description.

### 14. The hypothesis verdicts are firmer than their samples — Material

**Claim attacked.** `explanations.md` § The six hypotheses, verdict column.

- **H3 "Supported for the gate suite; not for the bulk".** The bulk rests on 43 of 1,147 removed test
  files (3.7%), one reader: 23 of 43 is 53%, with a 95% interval of roughly 38–68%. That cannot tell
  a majority from a minority. Should read "Not established for the bulk". The gate figure is a full
  population but read "at docstring depth", and "arrangement" is not the hypothesis's "historical
  representation, package counts or configuration shape".
- **H6 "Supported".** Two guarantees whose fate in Charter was "not established" (Charter's content
  was not read; its tree carries activation round-trip tests and deactivation contract examples, so
  the question is open, not answered); one check with a successor "not yet delivered"; and "the
  incident knowledge behind 49 gates lives **only** in deleted files", which is false as written:
  the draft says each gate cites its issue, and those issues are open to read on GitHub. Should be
  "Not established; two cases to check".
- **H1 "Supported, for a bounded period".** The qualification counts "Mission Type content in two or
  more places for 302 days", which is duplication *inside Core*, not with Charter or Open Packs.
  What remains is one ledger and five days of content overlap inside a declared transition. Closer
  to "Not supported as duplication; a ten-week transition overlap".
- **H4.** See finding 11: a non-random twenty.
- **H2 "Supported".** Of the 29 comparisons against a type identifier, 19 survive the removal
  (`chains.md` § 5). Most of the evidence is about code that was *not* removed and belongs to
  Operation Clockwork's subject.

**Smallest change.** Change the three verdicts; put n and selection method in the table.

### 15. Selection: a random draw of removed files tells an ordinary story — Material

**Claim attacked.** `explanations.md` § Limits: "The chains are a sample chosen for consequence."

**Check.** `git diff --name-only --diff-filter=D eacde182 e7ad884e -- 'src/*.py' | shuf -n 10
--random-source=<(yes)` over 425 deleted files gave: `specify_cli/plan_validation.py`,
`cli/commands/_charter_pack_collect.py`, `charter/activation/consistency_check.py`,
`…/context_renderers/artifact_bodies.py`, `charter_runtime/preflight/runner.py`,
`cli/commands/charter/_cascade_shared.py`, `…/context_renderers/template_include.py`,
`charter/activation/layer_roots.py`, `charter/bundle.py`, `charter/__init__.py`.

- Five of ten are outside `src/charter` and `src/glossary`: command and preflight surfaces a user
  ran. No chain covers the command surface.
- Eight of the other nine were created between April and September 2026 (the ninth,
  `charter/__init__.py`, in February as part of the constitution package), by a feature commit, the
  decomposition of an over-large module, a de-duplication or, once, a fix. None owes its existence
  to a move or to an unretired predecessor; I did not count how many were relocated along the way,
  and those under `src/charter` will have been. Their histories are 6 to 43 commits; fix commits are
  between 0 and 57% of each and a third or more in six of the ten, many with issue numbers and
  user-visible subjects (a pack sidecar whose path escapes the pack, a skill not rendered by
  `charter context --include`, a phantom deny entry).
- One (`plan_validation.py`, November 2025) fits the account well: a check of the software-dev plan
  template's marker text, which supports H2.
- Across the ten, 20 commits fall after 19 October and 7 after 3 November. Mechanism 4's "repair
  after the decision" is present and small.

Ten files is ten files, and the reading of each history was by subject line. But nothing in the
draw was *produced* by mechanisms 3 or 8 (unretired successors, moves), which the chains make
prominent. The draw reads as feature code written to filed needs and kept correct while it shipped.

**Smallest change.** Add the draw (or a larger one) to the limits and say which mechanisms it does and
does not show.

### 16. Useful assurance is credited in one sentence and outweighed in the summary — Material

**Claim attacked.** `explanations.md` § Counterexamples "Useful assurance. 82% … three of them caught
real defects"; against README finding 6 and lesson 3 ("A gate is cheap to add and is paid for when
its subject changes").

**Counter-evidence the draft does not use.**
- The failing job the specimen comes from ran 777 tests in 60 seconds (8 failed, 768 passed,
  1 skipped). Of its 8 reds: the package-count floor; one violation-count margin; four stale entries
  naming deleted files (an allow-list, an inventory row, two format-exclude checks); and two real
  findings in the removal's new code (direct status-submodule imports, fixed by `3ef14e5ea1`; shared
  `/tmp` literals, `5dd8b641ca`). The fixes for all eight were authored between 15:20Z and 15:38Z.
- `286ff15b29` (18 October): the graph freshness check that `chains.md` § 2 lists under "What made it
  expensive" caught a stale graph in Open Packs ("contracts present, nodes missing — caught by
  regenerate-graph --check"), behind which `spec-kitty next` blocked at specify.
- `d89b1673f9` (30 September): `test_builtin_pack_provenance_ratchet` caught a repository test path
  in a procedure shipped to every consumer.
- `a8a7b9f853` (1 November): the global-state gate caught a hand-written `os.environ` mutation.
- The boundary gate of finding 10.
- 48 commits on the base's history say "caught by"; the draft cites none of them.
The cost side is measured in lines and commits; the benefit side is three anecdotes from one day.
Nothing estimates defects escaped without the gates (T3 says this was not measured). Lesson 3's
"costs little at the time" is asserted for a practice that would apply to 278 files.

**Smallest change.** Add these catches to chain 3; state that benefit was not measured and so the
"price" in lesson 8 has no denominator.

### 17. No-blame: the roles resolve to one named person, and several phrases impute — Material

**Claims attacked.** `chronology.md` timeline: "Decision (the Operator)", "Decision (the repository
owner)", "Decision (operator)", "Decision (operator ruling)", "Decision (maintainer)".
`explanations.md` § What could have been challenged earlier, and the phrases below.

**Counter-evidence.**
- The cited Core ADRs carry a personal name on their "Deciders" line under each of those labels
  (`2026-07-21-2`, `2026-07-26-1`, `2026-09-30-1` "(owner)", `2026-10-06-2` "(repository owner)",
  `2026-10-12-2` "(operator)"). The draft names no one, correctly; but a reader who opens any cited
  record reads the name, and "the repository owner" identifies a single person without opening
  anything. Five different role labels also read as five deciders when the records show one for at
  least four of them, which *understates* how much of the sequence is one authority changing
  direction (finding 12). Joined with the chronology, at least five of the eight rows of "What could
  have been challenged earlier" are that one person's recorded decisions. The commission asks for
  human decisions to be included; it also says this is not an exercise in blame. The table as built
  is a list of one identifiable person's challengeable choices with nothing beside each row about
  what the same record got right.
- The 4 April row ("Landing six weeks of branch work at once … reintroduced scope an accepted Mission
  had excluded") describes pull request 348, opened from a fork by a member who is not the merger and
  superseding a reviewed earlier pull request (#305, whose finding C1 it says it resolves). Two
  identifiable people; and that landing in pieces was available is not shown.
- "The directive's wording was **defended**, not amended" (14 September row). The ADR says "This ADR
  changes no doctrine"; "defended" imputes a stance. The ADR records maintainer concurrence and a
  named audit.
- "a function and tests of it **were accepted**" (16 February row). Approval is inferred from a
  merge; T5 gives no approver, and the draft's own rule is that commit identity is not approval.
- "answered where the answer was **cheapest that week**" (short answer). A motive, with no cost
  comparison anywhere in the evidence.
- "mostly not by doing things **nobody asked for**" (short answer). Implies some was; none is named.
- "a gate was **the one instruction every session met**"; "174 agent sessions a month and **no
  shared context**" (mechanism 6, chain 3). Statements about what agent sessions did and did not
  read, from a trailer count and one April sentence of the charter. Sessions also load AGENTS.md
  and the charter.

**Smallest change.** State once, in `chronology.md` § Limits, that the role labels of record resolve
to very few people and are used as the records give them; give each row of the table its
"what the record got right" beside it, or fold the table into the chains where the counterexamples
already sit; replace "defended", "were accepted", "cheapest that week", "nobody asked for" and
"the one instruction every session met" with what was observed.

### 18. Hindsight in the remaining rows of "What could have been challenged earlier" — Material

**Claim attacked.** `explanations.md`, same table: "Each is a point where the record shows the choice
was open."

- **3 to 19 October, the incumbent as oracle.** On 3 October there was no Charter repository (created
  13 October) and no design to be the oracle instead. A conformance corpus taken from the working
  implementation is the standard way to replace one. It was withdrawn in a month, when a design
  existed.
- **14 and 21 July, no date.** Open Packs was two days old with five commits on 14 July. A date would
  have been arbitrary; the direction was acted on in August and October. The 21 July sequencing was
  chosen to keep a guarantee (the draft concedes this in chain 6).
- **1 July, no rule for a gate's end.** Fair as an observation; not shown that anyone could then have
  priced a 28% deletion five months out.
- **16 February.** Arguably open (the draft's own point that the command line calls no model was
  knowable). This one I do not contest.
The label definition in `chains.md` ("[Alternative]: a response that was available, offered in
hindsight") asserts availability for every alternative; none is evidenced as available or cheaper at
the time.

**Smallest change.** Change the table's lead to "points the record lets us see in hindsight", and mark
per row whether an alternative is recorded as available then (only 16 February and the 14 September
row plausibly are).

### 19. Recommendations and lessons cross the commission's boundary in four places — Material

**Claims attacked.**
- Lesson 1: "A decision to retire **is not finished until** it says when, and what work on the
  incumbent is still justified." A completion rule for decisions, in the indicative.
- Lesson 3 and chain 3 Alternatives: "State the guarantee, its consumer and the consequence of
  removal when a gate is added"; "Give a structural gate an ending condition". A practice for every
  gate, with "costs little" unsupported.
- `chains.md` § 2 Alternatives: "Record an alias's end as a condition **something reads at release
  time**." That is a release-time check.
- Recommendation 5 to the lifecycle-provision work: "qualification by a type that resembles the
  incumbent **will not** find hard-coding"; "a requirement … **will** make the incumbent the
  definition". Two predictions stated as certain from one case each, the first of which is in
  substance a qualification criterion for an active release.
- `evidence/chain-t1-doctrine-charter.md` line 256, published "as returned": "A rule that a branch may
  not land what an accepted spec's non-goals exclude without a superseding decision". A proposed
  enforcement rule in a Wayfinder page.
- README question 2 and recommendation 3 ask Charter's owners to decide whether the service "owes"
  two guarantees that this research did not look for in Charter.

The commission: "no new release prerequisite, mandatory practice, detector, enforcement layer or
implementation commitment". The disclaimers above each section do not change the mood of the
sentences.

**Smallest change.** Put lessons 1, 3, 6, 7 in the conditional and attach n; drop "something reads at
release time"; reword recommendation 5 as "in chain 5, X preceded Y"; add a note above the T1 report
that its "rule" is the delegate's and not proposed; make question 2 "not checked in Charter".

### 20. The Open Packs observation misstates the record as silent, and is Sacred Cows' subject — Material

**Claim attacked.** `explanations.md` § mechanism 7, "An observation that belongs here": "The Operator's
ruling … is recorded for Core's charter. Whether the pack text is to follow is not this research's to
say … It is recorded because it is where the next gate's author will read the recipe." README
question 4.

**Counter-evidence.** Issue 8399, comment of 2026-12-21T19:31:37Z (Operator note): "Standing Order #5
was likely misguided. We might want to revisit it, or drop it entirely … The amendment should decide
between two options, with ADR `2026-09-30-1` **and the referenced tactics revisited alongside**." The
referenced tactics are the ones the observation quotes. So the question the README puts to the
Architect ("for Shattered Glass, for Sacred Cows, or for neither?") already has a recorded direction
in Shattered Glass's own issue, which the draft does not cite. Quoting directive and tactic wording
and saying why it matters is an assessment of authored governance material, which the commission
reserves ("Operation Sacred Cows remains a separate future inquiry") and tells this research to
"reconcile with Operation Shattered Glass rather than reopening". The text is accurate (unchanged at
Open Packs `ccf775e`, 22 December); the issue is scope and the claim of silence.

**Smallest change.** Reduce to one sentence citing the 19:31Z note on issue 8399 as the place this is
already in hand; withdraw README question 4.

### 21. What a fair genealogy is missing — Material

1. **The product reason.** Issue 832 is written for "organisations adopting Spec Kitty across multiple
   teams"; issue 3732 for words "installed into a customer's infrastructure"; the glossary's need
   came from a product requirements document and a hosted service (T5 line 114). Governance was the
   product direction. The short answer never says so, and "liability" is assumed for what the
   record presents as investment. The hosted service's role appears once, in an evidence file.
2. **Two lines of development.** The February framework arrived as a "deferred … track"; the April
   stack came from a member's fork; August–September ran as "public main" and "EXPERIMENTAL" for
   seventeen days and 2,796 commits. Two charter packages, two Mission Type trees and a lost ADR all
   date from joins of two lines. The draft mentions the convergence as a competitor under one
   mechanism.
3. **Volume.** Non-merge commits per month on the base's history: 703 in May, 2,569 in August, 3,326
   in October, 4,438 in November; distinct session trailers 48, 115, 175, 109 for August to
   November. No mechanism is stated in terms of rate.
4. **Use.** No figure for who ran the removed commands. "844 of 866 Missions are software
   development" is the project's own use; outside use is two anecdotes.
5. **The cost of not having gates.** Not estimated (finding 16).
6. **Charter was not read.** H1 ("duplicated") and "not carried" both need it.

**Smallest change.** Add these six to § Limits as unstudied competitors, and items 1–3 to the short
answer in one sentence.

### 22. Minor

- `chronology.md` § What the code did after each decision: "Change to the **Python** of `src/charter`
  … 273 commits". 273 is commits touching any file under `src/charter` since 13 October; touching
  Python it is 214 (123 fixes, 35 features, against the stated 145 and 43).
- "The whole tree grew ninefold in ten months": `src` is 4.7× from 1 March; ninefold is `src` plus
  `tests`. Say which.
- "47 of 354 gate files" (`chronology.md`) and "229 of the 278" (same page): 354 is every `.py` under
  `tests/architectural`, 278 is `test_*.py`. Two populations, unlabelled.
- `chains.md` § 4 "The same branch then deleted more": one of the four packages left through main
  (finding 7).
- `chains.md` § 3: "three real defects" caught by kept gates understates its own source (finding 16).
- `explanations.md` lesson 5 and README finding 2 quote Mission 011's "should never be a requirement"
  as the starting point; governance remained optional for a fresh project to the end (chain 1's own
  "What survived"), so the contrast is weaker than it reads.

---

## Dissent

If every finding above were answered, I would still disagree with the shape of the answer. The draft
takes the commission's three adjectives as facts and supplies a mechanism for each. On the evidence I
could test, none of the three is established for this package in particular: it was a constant fifth
of a codebase that grew fivefold; it persisted until five days after its replacement could be
consumed; and it was removed in under four days at a test and gate cost below the repository's own
average. "Not by one mistake" is true, and it is also a way of not saying the simpler thing the
record supports: governance was the product direction, pursued deliberately by a very small deciding
authority at very high agent throughput through a release-candidate run; the direction on where it
should live was ruled on nine times in four and a half months and changed destination at least
four times; the code followed each ruling within days; and when the direction became "a service" the old implementation was deleted promptly.
That is a history of strategy and rate, not of accreted liability, and it puts the lessons in a
different place (how fast direction can change relative to how fast code is produced) from where the
eight lessons put them (how to write retirement records and gates). I would also keep disagreeing
with the specimen's use: one stale pin, written and fixed inside the same four-day Mission and never
run in between, is evidence about that Mission's test loop, and it has been made to carry a claim
about what a directive generates. Finally, a caution on my own case: the proportion argument shows
the package was not *unusual*, not that the repository's norm (2.7 lines of test per line of source,
278 gate files) is healthy. If the real subject is that norm, this research has not studied it
either, and that would be the honest headline.
