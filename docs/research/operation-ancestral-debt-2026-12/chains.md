---
okf_version: "0.2"
title: "Operation Ancestral Debt: seven historical chains"
description: "Seven chains from the history of what Saving Grace removed from Core: need, choice, assumptions, enlargement, cost of change, when the need moved, what survived."
doc_status: draft
updated: 2026-12-22T00:00:00Z
type: Context
kind: Reference
tags: [research, ancestral-debt, core, genealogy, governance, assurance, mission-types, glossary]
related:
  - research/operation-ancestral-debt-2026-12
  - research/operation-ancestral-debt-2026-12/chronology
  - research/operation-ancestral-debt-2026-12/explanations
  - research/common-ground
  - research/governance-responsibility-transfer-2026-12
audience:
  - profile: architect
    guidance_text: How each removed mechanism came to exist and persist, with the decisions of record marked by the role each record names, and counterexamples beside the claims.
  - profile: kitty-maintainer
    guidance_text: The history behind what left Core, chain by chain, each statement tied to a commit, a record or an issue you can open.
  - profile: software-engineer
    guidance_text: Worked cases of a reasonable choice becoming costly to change. Evidence to reason from, not rules.
---

# Operation Ancestral Debt: seven historical chains

*Research evidence. A sample of chains chosen for consequence and
traceability, not a catalogue of every removed line and not a random sample.
Five were traced by delegates of the research session against a common
brief, then read and condensed by the session; two by the session. The
delegates' reports are kept [as returned](./evidence/README.md). Nothing was
run from Core. Words such as gate, floor and shim are explained on the
[hub](./README.md#words-used-here).*

**Labels.** **[Observed]**: read in a repository or through the GitHub API,
not run. **[Record]**: what a specification, decision record, commit message
or issue of the time says, which is evidence of what was stated and not of
what was true. **[Candidate]**: an explanation or judgement this research
offers. **[Decision]**: a recorded decision, with the role its record names.
**In hindsight**: what could have been done in this case, seen from now. It
is written briefly, it is not shown to have been available or cheaper at the
time, and it is not a rule. Counterexample paragraphs are [Observed] unless
marked. "Terms" paragraphs are this research's reading of how existing
vocabulary fits.

**People and roles.** Commit metadata names identities; this page names
roles. Role names are those each Core or Charter record gives: "operator",
"repository owner", "maintainer", or a team. Core's records name more than
one holder of the operator role over the period, so lower-case "an operator
of Core" here is that recorded role and not the Operator of Wayfinder's
[glossary](../../context/glossary.md#responsibility-and-authority). A commit
under a human identity with an agent co-author trailer shows neither who
designed a change nor who approved it. No chain attributes a choice to a
person or to an agent's conduct.

**Records.** Core's decision records, Missions and issues are cited by
identifier; their repository, path and commit are in the
[chronology](./chronology.md#records-cited).

The chains:

1. [Constitution, doctrine, charter](#1-constitution-doctrine-charter): the
   main lineage
2. [Relocation, compatibility and the reference graph](#2-relocation-compatibility-and-the-reference-graph):
   what moved, and what was only renamed
3. [The assurance footprint](#3-the-assurance-footprint)
4. [The count floor](#4-the-count-floor): the example the commission names
5. [Mission Types](#5-mission-types)
6. [The glossary](#6-the-glossary)
7. [A retirement with a stated ending condition](#7-a-retirement-with-a-stated-ending-condition):
   the comparison case

## 1. Constitution, doctrine, charter

The package Saving Grace deleted as `src/charter`: 77,154 lines of Python at
the base. The delegate's full report is
[here](./evidence/chain-t1-doctrine-charter.md).

**Need.** Three needs at three times, and not the same need. Project
principles available to agents, met until February 2026 by a Markdown file
and a prompt ("Constitution should never be a requirement", Mission 011).
Deterministic, validated selection with governance context in prompts
(February; Missions 043 and 044). Reusable governance across an
organisation, which otherwise "must either fork the CLI to embed their
governance standards, or repeat the same configuration in every project"
(April and May; the Mission specification that answered issue 832).
**[Record]**

**Choice.** Core's decision record of 23 February (`2026-02-23-1`): "Store
doctrine as typed, schema-validated repository artifacts and compile
constitution bundles from them", inside the command-line package.
**[Decision; the record as first committed names two teams as deciders]**
The record was written the day after the code landed. Three things followed
from the choice. Authored content and its interpreter shipped in one Python
package. A second copy of the Mission Type trees was added and the first
kept (`e4adfd7c8f`). The constitution became a compiled bundle, and sync,
hashing and freshness checks were added the same day. **[Observed]** That
compiled state, which can go stale, is why those checks were needed.
**[Candidate]**

**Assumptions.** The record states one as a driver: "Keep governance
artifacts local-first and repository-native". It lists moving "doctrine
selection/generation to an external service" as an option not chosen and
gives no separate reasoning against it. **[Record]** One process, one
repository and files on disk were assumed without being written; no service
existed; governance was optional and small. At February's size, about 2,700
lines, the choice looks proportionate. **[Candidate: this research's
judgement]**

**What enlarged it.** A body of work built off main for six weeks landed at
once (pull request 348: 69,822 lines, 41,384 of them in one commit). It
reintroduced scope an accepted Mission had excluded; an issue for a
"rebuild" opened three days later. Then each new requirement was answered
as a new layer in the same package: organisation packs, activation, a
default pack "so that existing users retain all currently available
behavior", consistency checks, a ledger. Duplicates that later needed
reconciling: two Mission Type trees; two charter packages for thirteen days;
activation state in three homes, reconciled by adding a fourth. Three
whole-tree renames in six months. **[Observed]**

**What made it costly to change.** Tests and ratchets as the definition of
done: "Mission work is complete when the 29 failing-first assertions all
turn green, the boundary ratchet's allowlist drops to its documented final
size". **[Record]** A stored list of 236 places where other code reached
into the package, which could only get shorter; shipped migrations for three
legacy layouts, kept unchanged; and, from 3 October to 3 November, Core's
Python as the reference its replacement had to match: "The corpus is the
only gate for the later switch-over". **[Record]** By the base, 632 test
files dedicated to the lineage and 47 gate files named for it.
**[Observed]** Progress was then counted as shortening the list.
**[Candidate]**

**When the need moved.** The needs did not disappear. Their allocation
moved in dated steps: a separate package "extractable in principle"
(2 August); authored content assigned to Open Packs (16 August, true on disk
on 19 October); a service proposed (3 October); replacement ruled (18 and
19 October); service first (3 November); accepted as architecture in
[ADR-0007](../../adr/0007-core-executes-work-and-consumes-established-governance.md)
(16 December). **[Record; the decisions among these, with the role each
names, are in the chronology]** The package kept growing for fifteen days
after replacement was ruled, and from 4 November to the base its net growth
was 185 lines
([chronology](./chronology.md#what-the-code-did-after-each-decision)).
**[Observed]**

**What survived.** The conceptual model: the artefact kinds, profiles with
inheritance, the reference graph, three layers, "Doctrine offers,
charter activates, runtime consumes", deny-list semantics for deactivation. The authored content, in
Open Packs. Guarantees stated in the records: no silent fallback to the
software type; a deactivated artefact stays deactivated; a pack path does
not escape its root; governance optional for a fresh project. Core's own
July records, which describe the liabilities five months before removal.
Not carried: the interview and synthesizer. **[Observed]**

**In hindsight.** Authored material could have been kept apart from its
interpreter from the start, as the decisions of August and of the Charter
service later did. The February preference could have been looked at again
when issue 832 arrived in April. When replacement was ruled in October, the
same record could have said what work on the incumbent was still wanted.
The renames could have come last.

**Counterexamples.** For eight months Core's Python was the only way to meet
recorded needs: governance context in prompts from February, organisation
packs from May. No Core commit was found reading governance from the service
at run time before mid-December. Things were removed promptly where a
decision asked for removal at once: the April excision, a 3,049-line module
cut to 632, the doctrine shim deleted about a month after it was added, 53,179
lines of pack content in October. The package imported only the kernel, an
intended boundary, which earlier research
([Bring Down the House](../operation-bring-down-the-house/README.md)) found
made deletion tractable.

**The April excision as a precedent.** On 14 April a ten-day-old subsystem
was removed outright under "no fallback, no backwards compatibility, just
excise it" (`db451b8fe2`). **[Record]** Nothing had yet grown around it,
which is probably why it was cheap. **[Candidate]** It was also partial.
One excised parameter was back the next day through an unrelated change and
stayed to the end, documented as having "no effect". The general
`references:` field, which did the job of the three named fields that were
removed, went from 47 files to about 150. The extractor that read it grew from 514
lines to 2,166, and the Mission to retire it still read "NOT YET SPECCED" at
the base. **[Observed]** The completeness check was a search for named
strings and ran once, inside the Mission. **[Candidate]**

**Terms.** Competing semantic authorities
([CG-MEC-001](../common-ground/mechanisms-and-models.md#cg-mec-001-competing-semantic-authorities))
fits the duplicates by analogy; the entry is defined across components and
these are inside one. Repair of a superseded responsibility
([CG-MEC-005](../common-ground/mechanisms-and-models.md#cg-mec-005-repair-of-a-superseded-responsibility))
does not fit the October growth: the incumbent was then the only working
provider and the designated reference. Historical Calcification does not fit
well, since the old assumption was reassessed on record in October.
Transitional complexity fits the October growth. Vestigial complexity fits
the returned parameter.

## 2. Relocation, compatibility and the reference graph

Two linked histories: the moves of the governance packages with the
compatibility layers each move left, and the reference graph with the
generator that was to bootstrap it. The delegate's full report is
[here](./evidence/chain-t2-relocation-drg.md). It extends the "five plans
for one move" sequence of
[architectural coherence](../architectural-coherence/README.md).

### The moves

**Need.** Two needs, recorded a few days apart by different parties. One
word for one layer: two words "is not a distinction users need" and
"contradicts the single-canonical-authority principle" (Core decision record
`2026-08-22-2`). And a product concern: "'doctrine' reads badly to an
Anglo-American audience", for words installed into a customer's
infrastructure (issue 3732). **[Record]**

**Choice.** Option B of that record: rename everything, behind aliases,
complete when a count reaches zero: "zero case-insensitive content
occurrences and zero matching tracked pathnames". The smaller option,
renaming the user-facing language only, was set aside because it "leaves
`src/doctrine/`, IDs, config keys and docs as a second authority".
**[Decision; an operator of Core, as that record names the role]** What
followed: a 261-file package move, an occurrence map of 13,344 rows, six
compatibility layers and a guard for the transition. **[Observed]**

**Assumptions.** That the two layers would stay in Core as Python; that a
3.x deprecation window would exist before a hard 4.0 boundary; that
installed projects and outside importers existed and must not break.
**[Candidate; inferred from the record's own options]** The second did not
hold: the first 4.0 release candidate was tagged fifteen days after the move
and no 3.3 was cut. The third was evidenced for persisted project state and
not for Python importers. **[Observed]**

**What enlarged it.** Eleven physical moves of this code between April and
October. The August pair alone: 261 and 102 renames, with 349 and 333 test
files and 35 and 25 gate files edited, then a gate for the stragglers the
moves left ("That tax was paid on #3800, #3806, and #3807"). On 14 October
a seam, two gates and a 236-row list were built for a plan, an external
Python package, that was superseded five days later. **[Observed]**

**What made it costly.** Tests and gates named module paths as strings, so
each move rewrote several hundred of them. A rule in the move's own
specification: lists of permitted exceptions are "retargeted, never deleted
(retiring a token must not silently drop a gate)". Each removal left a gate
asserting absence. And the record that held the aliases' removal conditions
left the tree: a merge joining two lines of development deleted that
decision record and its dossier eight days after they landed. A later record
then says the aliases have "no removal milestone, so in practice they are
permanent" and that the earlier one "is not in the repository". Both
statements were true of the tree at the time. **[Observed]**

**When the need moved.** The naming need was met on 9 October and stands.
The need for a layout of the Python package ended in steps, on 19 October
and 18 December. The alias layers were ended on 6 October: "The old names
are removed, not deprecated". **[Decision; the repository owner, as record
`2026-10-06-2` names the role]**

**What survived.** The vocabulary (Charter Pack, activation preset, active
charter). The property that the package imported only the kernel, kept
across every move by a gate planned before the first rename. The method of
the October ruling: "Persisted project state is rewritten once, not
shimmed". **[Observed]**

**In hindsight.** The smaller option with one upgrade migration for
persisted names is the shape the October ruling reached, six weeks and two
package moves later. Where the code should live was answered three ways in
one quarter (a separate package, a rename, a service), each followed by a
move or a seam.

**"Retire" in a subject line.** The August commit is titled "retire the
doctrine package — relocate to charter/offering". Its diff is 261 renames;
inside the package, 876 lines added and 959 removed; Python went from 20,872
lines to 20,796. What stopped existing was the groundwork for a package
that was "never built/published". The record does not hide this: the Mission
says "This is an architectural refactor, not a term flip", and what it
retires is a word. The ambiguity is in the subject line only. **[Observed]**

It matters for how records are counted. Of 90 commits on these packages
whose subject says retire, remove, excise, delete, prune or drop: one is a
relocation, eight are net removals, seven are replacements that grew the
package, five are mixed and 69 change fewer than 100 lines there. By
subject, about four end a governance capability. **[Observed; one
delegate's classification]** A count of "retirements" taken from subjects
would overstate the retirement of responsibility several times over.
**[Candidate; the 69 small diffs were not read]**

**How much of the work was moving.** Over the governance source, tests and
bundled packs in 2026, 39% of the raw line churn in Python disappears under
rename detection: about 126,800 lines moved untouched, concentrated in
April, August and October. One file lived at four paths in ten months. The
package did not shrink after the August move: 54,130 lines of Python just
before it, 54,776 after the split, 77,154 at the base. **[Observed]**

**The programme's own measure.** The completion test of the August record
reproduces: 48,245 occurrences of the word as counted on its pull request
when the programme began (the record itself gives 48,328 under a narrower
exclusion), 42,407 at the base, 38,506 after Saving Grace. The script that was to
verify zero has no history, and the later waves never ran. **[Observed]**

### The reference graph and its generator

**Need.** Relationships between governance artefacts that can be queried and
validated ("no dangling references, no unknown relation types, no malformed
URNs"), where before they were "implicit inline references scattered across
doctrine artifact YAML files". **[Record]**

**Choice.** A graph file produced by an extractor from the inline fields,
checked for parity with the old context builder, then to become "the
authoritative source" edited directly: "bootstrap-then-authoritative"
(April). **[Record]**

**Assumptions.** That the inline fields were about to be deleted. A one-off
generator used as a parity check is sound on that assumption. **[Candidate]**

**What enlarged it.** The April excision removed three named fields and left
the general `references:` block, which grew from 47 files to about 150. The
extractor that read them grew from 514 lines to 2,166. Some relationships
could not be written in the inline form; they were written by hand a second
time, as 122 entries in a 2,223-line Python file, "so a pure extractor
regeneration never silently regresses". The same content then existed in a
YAML fragment, in Python, and in tests comparing the two. **[Observed]**

**What made it costly.** Byte-identical freshness checks; equality checks in
five test files; runtime code importing general functions from the
"migration" package, three of them private names; and the estimate attached
to the remedy itself, 365 to 390 files. **[Observed]**

**When the need moved.** Core named it on 26 July: the layer "has **two
authorities for one concept**", and "the graph is largely a **build output**
of the surface it was meant to replace". **[Decision; an operator of Core,
record `2026-07-26-1`]** The remedy Mission was left "NOT YET SPECCED —
deliberately" and never started in Core. The same decision was carried out
in the Charter service and Open Packs on 5 to 7 November. For its last
seven weeks Core's freshness check compared an unchanged generator with an
unchanged pinned snapshot. **[Observed]**

**What survived.** The model and its guarantee: typed, validated edges as
the only relationship authority, with the integrity checks now in the
provider and with failing fixtures. The analysis in Core's July record.
**[Observed]**

**In hindsight.** The generator could have gone in the change that made its
output authoritative. The April excision could have removed the format and
not three named fields. General functions could have been kept out of a
package named for a transition.

**Counterexamples.** The graph was a real need and its guarantee was kept;
what was costly was the generator and its hand-written companion, about
4,500 of 11,085 lines. The relocation was planned with care: its one
expected failure lasted a day, the dormant package was deleted and not
carried, and the import shim was registered with a removal target and left
within about a month. The aliases protected real persisted state; the October cutover
still needed a 943-line migration. Removal conditions were recorded; they
were lost in a merge, not omitted. A recorded ruling reversed the alias
approach in 38 days. Two of the eleven moves carried content towards its own
repository, a transfer of responsibility and not churn. Every move traces to
a decision record, an issue ruling or a Mission; no record shows code moved
on an agent's own judgement.

**Residue on main.** Three gates asserting the absence of removed names and
55 cutover fixtures with no reader found remain after the removal. One gate,
unchanged across it, scans a directory that now holds no files; it was not
run here. **[Observed]**

**Terms.** Incidental-verification rigidity
([CG-MEC-017](../common-ground/mechanisms-and-models.md#cg-mec-017-incidental-verification-rigidity-and-refactoring-tolerance))
and structural ossification fit the path-naming tests: the moves preserved
behaviour and the tests failed. Transitional complexity fits the aliases as
designed. Competing semantic authorities (CG-MEC-001) fits the graph and its
generator closely, and Content Duplication as Capability Compensation
([CG-PAT-011](../common-ground/patterns-and-anti-patterns.md#cg-pat-011-content-duplication-as-capability-compensation))
fits the hand-written companion. Vestigial complexity fits the transition
guard, which outlived the package it guarded by a day.

## 3. The assurance footprint

The tests, gates, stored lists and baselines removed with the package: about
two thirds of the removal by lines ([census](./census.md)). The delegate's
full report is [here](./evidence/chain-t3-assurance.md). Operation Shattered
Glass, which is replacing count floors and ratchets under Core issue 8399,
was not reopened.

**Need.** Recurrent defects of one shape: the same fact written in several
places inside the governance package, drifting apart (issues 5409, 5825,
6006, 6496, 2977, 6388, 6741). A concern that rules in prose might not reach
every author: "Subagent-implemented code may not see this charter" (Core's
charter, 6 April). For the boundary gates, preparing the package to be
extracted. **[Record]**

**Choice.** Ratchets and the first governance gates on 19 May. The
generalising rule on 1 July: `DIRECTIVE_043`, required, under which "Adding
a process rule or documentation reminder in response to a recurrent defect
class, without a corresponding structural gate, is non-compliant". Standing
Order 5 as first stated asks for "a NON-VACUOUS call-site gate (concrete
floor + self-mutation test + shrink-only allowlist)". Issue 2196 shows that
1 July wrote down a practice already running. No decision record adopts the
rule itself. **[Record]**

**Assumptions.** That the package would stay in Core, so a gate on its
internal arrangement protected something lasting; that a structural check is
cheaper and surer than review when authors are many; that a gate passing on
an empty subject is a defect of the gate and not a sign the subject has
rightly gone; that a gate costs almost nothing to run. **[Candidate]** The
last was withdrawn by ruling on 30 September and the first in October; the
third was not revisited in the recipe. **[Observed]**

**What enlarged it.** Consolidation Missions ended with "durability gates".
The August relocation produced gates about its own fallout. Rules about
which tests run on a pull request produced gates about tests. The October
split produced a second set of seam and re-export gates beside the first.
Of the 49 gates deleted outright, 16 arrived in August and 17 in October
([dates](./evidence/deleted-gates-intro.txt)); nine after the Charter
repository existed, all within the weeks when Core's Python was the
designated reference for its replacement. **[Observed]**

**What made deletion costly.** The companion recipe says: "The gate must
fail if the live count drops below this floor", and lists "all relevant
calls are removed" as a failure. Under it, eliminating a counted subject is
a red by design. **[Record]** Thirteen of the 49 deleted gates carried such
a count. Lists of permitted exceptions were keyed to file paths and failed
on entries naming deleted files. The rules deciding which tests run for
which change were written out by hand in five files: removing one registry
row "alone reds about 90 CI-wiring tests", and one deletion "surfaced as ~80
failures across ~35 test files" (the Mission's own notes). A 13,787-line
record of 1,973 removed tests was written. Of the 81 landed commits, 37 are
upkeep of gates, tests, records and continuous integration, 28 on a narrow
reading; 72 surviving gate files were edited (88 files in the gate
directory in all) and eight numeric floors re-pinned. **[Observed; the commit classes are one delegate's, and the 81
commits are a curated series]** The record of removed tests may answer a
standing rule, "Never delete a test to make a build pass", though no record
links the two. **[Candidate]**

**How large that cost was.** Not exceptional for this tree. The removal took
16% of gate code and 24% of test Python against 28% of production Python,
and the whole Mission ran three and a half days
([explanations](./explanations.md#the-questions-three-premises)).
**[Observed]**

**When the need moved.** For the 49 gates, on 21 December, with their
subject. **[Observed]** The gates built for extraction lost their purpose
when extraction became deletion. **[Candidate]**

**What survived.** 229 of 278 gate files; 157 were neither deleted nor
edited. Among the fixes that followed the first full run of the gates on the pull
request, its body lists "Real violations fixed in this branch's code": a
migration that removed a copy with a raw unlink outside the destructive
guard, so that a copy a user had edited is now kept (`5758a51e82`); a tree
listing that mishandled non-ASCII paths (`cf0a9bacad`); three bypassed
seams, with "Seven architectural cases" red (`3caa8d8915`); direct imports
the status boundary forbids (`3ef14e5ea1`). Four tests were restored under the
kernel when their real subject turned out to have survived. **[Observed]**

**In hindsight.** A gate's guarantee, its consumer and the consequence of
its removal could have been written when it was added; 46 of 1,973 removal
records carry all three, most written at the last review. The proof that a
scan ran could have been tied to what version control lists, which is the
direction the removal's closeout took. Where a parity gate was the fix, the
reason the second copy had to exist could have been recorded.

**The compensation hypothesis, tested.** The commission's hypothesis is that
compensatory mechanisms gathered around earlier mechanisms instead of
addressing their purpose. Twenty gate families were traced to their
introducing commit and issue; they were chosen for traceability, not at
random, so the counts are not rates. In **nine** the fix removed the
duplicate or routed callers to one authority; in **six** both copies stayed
and a gate kept them in step; **five** were something else (behavioural
enforcement, preventive, or built to make extraction possible).
**[Observed; one delegate's classification]** The simple form of the
hypothesis does not hold for these twenty. **[Candidate]**

What holds is narrower. In all nine removals a gate was added as well, and
all fifteen duplication cases lay inside the governance package or between
it and what it wrote. One issue says of the next defect that it was
"drifting the same way the artifact-kind vocabulary did before #5409".
**[Observed]** That is Compensatory Complexity Accumulation in the
glossary's sense: each fix reduced one instance, and the condition that
produced instances stayed, one package holding twelve artefact kinds, three
tiers and two sub-layers, with a layer rule forbidding the import that would
have let one definition be shared. **[Candidate; not shown that such defects
continued after October]** Whether Core should hold that vocabulary at all
was not a question open to an author before October, when no decision had
yet moved governance out of Core.

**What the removed tests asserted.** A seeded sample of 43 of the 1,147
removed test files, 13 of them deleted gates, one reader: 23 asserted
behaviour, 9 internal arrangement, 4 the shape of a past migration, 3 parity
of two copies, 3 a rule over shipped content, 1 an intended boundary, none a
count as its main assertion. Outside the gate directory the sample is 30 of
1,093 files, of which 20 asserted behaviour, mostly that of an internal
function called directly. A sample of that size cannot tell a majority from
a minority. Among all 49 deleted gates, read at
the depth of their own descriptions: 21 pinned the package's arrangement,
7 parity, 4 an intended boundary, 3 behaviour. **[Observed]**

**Counterexamples.** The gates answered filed defects, three of them
blocking users (an operator told to run a command that "clears nothing … and
there is no exit"). Three of the deleted 49 asserted guarantees a user could
observe. Four boundary gates pinned an intended direction of dependency,
which the glossary excludes from structural ossification; one of them is
named in at least five commits that repaired real boundary violations. The
surface gates were built to move the responsibility out of Core. Earlier
catches by gates since removed or kept: a graph freshness check caught a
stale graph behind which a command blocked (`286ff15b29`); a provenance
check caught a repository test path in a procedure shipped to every consumer
(`d89b1673f9`); a global-state gate caught a hand-written environment
mutation (`a8a7b9f853`). The governance of gates was corrected by recorded
ruling on 14 September, 30 September and 13 December. And in October, 174
distinct agent sessions committed (counted from commit trailers; association
only): a gate is an instruction no session can miss, and on that reading the
gates were a reasonable substitute for shared context whose cost at deletion
is the price of the substitute. **[Candidate]** The benefit of the gates in
defects prevented was not measured by anyone, so this research cannot rank
the two readings.

**Two guarantees with no recorded home.** `test_deny_list_survives_upgrade`
(a user's exclusions survive every migration) and
`test_remediation_effectiveness` (a named remedy clears the check that named
it) are recorded only by naming their deleted subject ("the deleted governance
package"; "the charter runtime (preflight, freshness, lint) deleted with the
governance package"). **[Observed]** Whether the Charter service holds the
equivalents was not checked.

**Terms.** Incidental-verification rigidity (CG-MEC-017) fits the surviving
gates that failed although what they guard was unchanged: the re-pinned
floors and the stale-entry failures. It does not fit the 49 gates deleted
with their subject, and the removal as a whole changed behaviour on purpose.
Assurance debt fits the floors, hand-kept lists and hand-copied routing.
Structural ossification fits the 21 arrangement gates only where the
arrangement was incidental. Inverted assurance
([CG-PAT-013](../common-ground/patterns-and-anti-patterns.md#cg-pat-013-inverted-assurance))
is not established: every traced gate answered a filed defect or a stated
plan. Assurance-induced retention
([CG-MEC-019](../common-ground/mechanisms-and-models.md#cg-mec-019-assurance-induced-retention),
added with this research on the Operator's ask) names the hypothesis that
assurance deters removal; the recipe quoted above is its condition, and
nothing here was shown to have been retained because of its assurance.

## 4. The count floor

The example the commission names: "the reported floor of 156 failed when 152
packages were found". Traced by the research session and corrected after the
opposed review. Operation Shattered Glass has replaced the check; this is
its history only.

**Need.** Mission `ci-coverage-honesty` (25 and 26 September 2026),
requirement
FR-002: "I want every `src/**` package to be exercised by at least one
in-matrix test dir so that no source package is dark on PR/main".
**[Record]**

**Choice.** `tests/architectural/test_src_reachability_guard.py`
(`f290c7c3af`): list the importable packages, compare them with two
committed lists of packages no test reaches, and fail when a new one
appears. Beside that, checks that the listing itself had not silently
collapsed: two named packages that must be present, and one line,
`assert len(packages) > 200`. The Mission's specification asks for the two
lists and mentions no count. **[Observed]**

**Assumptions.** That a collapsed listing would show as a small number.
**[Candidate]** The count was a loose, one-sided bound: about 222 packages
were listed when it was written and about 239 at the base (the opposed
reviewer's re-implementation of the listing, which reproduces the two counts
the record gives; not re-run by the session). Nothing in the Mission's record
ties the line to `DIRECTIVE_043`. **[Observed]**

**For 86 days.** The number was never touched. The names were: one anchor
broke two days later on a legitimate rename (`f5c15f9f88`), and a named
data package was edited on 9 October. In this file's history before the
removal, names needed two edits for ordinary change and the count none; the
removal then edited both. **[Observed]**

**How the count came to fail.** Inside Saving Grace. On the Mission's
branch, commit `f7867c1063` (20 December, 01:56 UTC) lowered the floor; it
reached the landed series as `76775a11e1`: "Floor lowered from > 200 to the
measured count after the cut (core-consumes-only-01MA3P9W, WP05): deleting
charter and glossary left 156 enumerated packages", and the assertion became
`>= 156`, the measured count with no margin. Two more packages left the
branch 39 and 69 minutes later (`5ffe19a88e`, `91081bbe17`), a third through
main's own retirement of the tracker (`cb7f953327`), a fourth at closeout.
The number was therefore false within the hour and stayed false, unmet, for
about 37 hours of work on the branch. It first failed on the pull request's
first complete run of the fast gates, 21 December 15:16 UTC:
`assert 152 >= 156` (job 156879844855 of run 50831480534, head
`bd4733f76b`; 8 failed, 768 passed). Its replacement was authored 22 minutes
later. **[Observed; the four packages are the opposed reviewer's
reconstruction from tree listings]**

**What that shows, and does not.** Nothing was retained and nothing was
obstructed beyond one sixty-second job. The guarantee, no unreached package,
was not at risk at any point: the two lists carry it. **[Candidate]** What
the episode shows is narrower: when a stored number had to change, it was
set to the measured count; and the gate was not run during work on the
branch.

**What survived.** Commit `4eaaa7d48b` kept the guard's purpose "with
wheel-package and named-anchor checks instead of `>= 156`" (pull request
body). **[Decision; the Operator, 21 December, as the pull request body and
Core issue 8399 record]**

**An earlier decision record had analysed a neighbouring case.** Core
record `2026-09-14-1`, accepted twelve days before the guard was written,
adjudicated four count-based ratchets after one "punished the behavior it
exists to encourage". It measured one floor: "23 value-moving commits in 63
days", and of real catches, "0". It drew this distinction: a ceiling on
known debt "has a natural fixed point (zero)", while "A **goodness floor** —
a minimum count of *good* call sites, pinned within a margin of live — has
no fixed point: good call sites grow with the codebase, so the pin must be
chased forever." It deleted that floor and said: "do not re-pin it.
Re-pinning, even to a low and stable value, keeps the concept, the
vocabulary and this ADR alive as load-bearing". It kept other non-vacuity
checks, among them a margin clause on a ceiling. **[Record]**

**Reading.** The floor written on 26 September was not of the kind that
record deleted: it was one-sided, loose and never chased. The act the record
argued against, pinning to the live count, happened once in this file, on
20 December, inside a four-day Mission. In the same failing job a second
gate failed because a count of violations had fallen to zero, "tighten the
floor to the honest live census": that is the margin clause the September
record had kept. So the September reasoning was not "numbers that deletions
move are a liability"; that conclusion was reached on 21 December, when
the Operator ruled that Purpose before proxy overrides the "concrete floor"
wording (Core issue 8399; the charter's own text was still to be amended
when read). **[Candidate]** A first draft of this
chain read the specimen as a lesson that "did not reach the rule that
generates instances". The opposed review showed that reading claimed more
than the record supports, and it is withdrawn.

**In hindsight.** Any proof that a scan ran has to refer to something, and
in this file both forms tried, names and a number, needed hand edits when
the tree changed. The replacement for this guard still uses names: the
packages the build configuration declares, and named anchors. The other
floors that tripped were replaced by a proof that the scan walked what
version control lists, which changes with the tree by itself.

**Terms.** Structural ossification and incidental-verification rigidity
(CG-MEC-017) fit the re-pinned number in a small way. Purpose before proxy
is the directive under which it was replaced
([source record](../../context/architect-direction-2026-12-08-purpose-before-proxy.md)).

## 5. Mission Types

The bundled Mission Types and the configurable surface around them. The
delegate's full report is [here](./evidence/chain-t4-mission-types.md). The
execution machinery that survives belongs to Operation Clockwork's follow-up
and is not assessed here.

**Need.** Two needs in the first record, pulling apart. To "support multiple
domains (software development, research, writing, SEO audits, etc.)", and
for "the existing functionality to continue working exactly as it does
today … Backwards compatibility is critical" (Mission 001, 29 October 2025).
**[Record]**

**Choice.** Extraction, not design: "Software-dev mission extracted from
existing templates", research "defined as proof of concept". **[Record]**
The definition language was the shape of what the software type already
had. Its behavioural fields had no reader: `workflow.phases` and
`validation.checks` are read only by an information display at every sampled
release from v0.6.0 to the base. Mission directories were copied into each
project on initialisation. From February 2026 the step sequence was data,
while "WP-level iteration within 'implement' and 'review' steps is managed
by the CLI bridge layer". **[Observed]**

**Assumptions.** One product and one maintained methodology, with no outside
authority for definitions; variation expected in content, not in lifecycle;
existing users must see no change. Neither Charter nor Open Packs existed.
**[Candidate]**

**What enlarged it.** Six generations of definition, none removed when its
successor arrived. Types that deviated were accommodated by branches on
their identifier: comparisons against a type identifier in `src` number 0 at
v0.6.0, 12 at v2.0.0, 19 at v3.2.0 and 29 at the base, and fell at no
sampled release before Saving Grace. The same Mission Type content sat in
two or more places for 302 days, held together for part of that time by a
byte-equality test. An override tier promised to "a power user" filled with
stale copies of the product's own templates. **[Observed]**

**What made it costly to change.** A migration requirement: "The
`software-dev-default` workflow SHALL produce a byte-identical action
sequence to today's hardcoded sequence". **[Record]** Shipped migrations
held byte-identical, so 19 template forks were "frozen in place" with 69
fingerprints and a guard test. **[Decision; an operator of Core, 22 October,
as commit `8bf146f703` records]** An architecture page that said the runtime
"holds no hardcoded per-type knowledge" while the measurement shows 19
comparisons at that date. **[Observed]**

**A retirement that was re-scoped.** On 21 September a Mission set out to
retire the legacy loader and was re-scoped to "extend, not retire"; the
loader grew from 845 lines to 1,024 that day and was 935 at the base. The record gives the reason: the charter
tier "does **not** carry built-in path/artifact data equivalent to legacy
`mission.yaml`, and the two encode *different concerns*", so retirement "is
the **full #2652 epic** … not this slice". **[Decision; an operator of Core,
as the Mission's specification records]** A first draft of this chain read
this as preservation of the incumbent defeating a retirement. The record
gives a different reason, a successor that could not yet carry the data,
and that reading is withdrawn.

**When the need moved.** The need to run other methodologies grew: an
outside collaborator's merge-request flow in April, a user's own Mission
Type, a `qa` type in September. What moved was who holds and supplies
definitions. Core's record of 14 July: the bundled tree "should eventually
be deleted", with "no hardcoded core knowledge of `software-dev`". The data
left `src` in August and Core in October; the tree itself went in December.
**[Record]**

**What survived.** The authored templates, in Open Packs. A gate that
forbids a silent fallback to the software type. The semantics that Open
Packs' research type now declares. At the result, the 19 remaining
comparisons against a type identifier are all against research or
documentation, most of them marked as transitional limitations. **[Observed]**

**In hindsight.** A field of a definition could have had a reader or been
left out. The January research fix could have read the `paths.deliverables`
field the definition already had. A second, materially different type could
have been tried before generality was claimed.

**An observation that bears on H2.** The proof-of-concept type reused the
software commands. The first recorded end-to-end run of a type that was not
built in came around 1 September 2026, 307 days after the aim was first
stated, and found software development special-cased "at three disjoint
points". In Core's own 866 Missions, 844 are software development and none
uses a custom type or a selected workflow. **[Observed]** A type that reuses
the incumbent's commands would not have exposed such special-casing.
**[Candidate]**

**Counterexamples.** Configurability was a real and externally stated need
from April 2026. Guarding the one path in daily use was reasonable. The
definition did drive templates, path conventions and the step sequence. A
dead generation of the definition language was retired through the ordinary
process in September. Several October fixes already moved a key from type
identifier to step name. The research branches recorded real differences of
the domain; the difficulty was where they were written.

**Two readings kept open.** Operation Clockwork's archaeology left two
readings of the definition-driven layers Saving Grace removed: that they
were useful groundwork, or that they restated the incumbent while the
decisions stayed in code. This history does not choose. It adds one fact:
outside tests, the record shows one type that was not built in, run once.

**Terms.** The Configurable Monolith, or apparent against actual
configurability
([CG-PAT-012](../common-ground/patterns-and-anti-patterns.md#cg-pat-012-the-configurable-monolith)),
fits. The catalogue describes a cycle and has no history for it; here the
cycle is seen four times (January, April, September and October 2026). It
stays a candidate, since each turn also had a proportionate local reason.
The catalogue also mentions a test it could not locate. Two tests could be
it (`test_workflow_software_dev_default_is_byte_stable.py` and
`test_softwaredev_roundtrip.py`); neither is confirmed. Methodological
entanglement
([CG-MEC-002](../common-ground/mechanisms-and-models.md#cg-mec-002-methodological-entanglement))
fits. Inverted assurance does not clearly fit.

## 6. The glossary

`src/glossary`: 6,392 lines, with about 25,000 lines of tests that name it.
The delegate's full report is [here](./evidence/chain-t5-glossary.md).

**Need.** Consistent meaning of terms across agent-produced artefacts, with
ambiguity caught before generation, and an event contract shared with a
hosted service (Mission 041, 16 February 2026). **[Record]** The need
recurs: several tracker issues are one word with several senses, found by
people. **[Observed]**

**Choice.** One Mission in one day: 64 commits, a five-layer blocking
pipeline, four scopes, three strictness modes, eight event types. A review
finding, "Wire pipeline into mission execution", was followed by a commit
that created a function for executors to call and tests that call it. No
executor was changed. **[Observed]**

**Assumptions.** That the command line stands between a step's inputs and
the model's generation, so that it can block. In this product the performer
is an external agent that reads prompts. **[Candidate; no production call
from the command line into a model was found]**

**What enlarged it.** A decision record written a week after the code. A
generated second copy of the vocabulary. Kernel types so that a layering
rule could hold around the uncalled function. A non-blocking scan of every
request (April), a pack kind as a second source of terms with the first
kept (July), a vendored copy (October). **[Observed]**

**What made it costly to change.** Two parity gates and a boundary gate that
made every change of a term a change to several copies; one issue records
that a parity test keeps a seed file "byte-identical to the pack, so neither
copy can change on its own here". **[Record]** A retirement decision that
put retirement last of four Missions, behind a new subsystem that did not
ship. **[Decision; an operator of Core, record `2026-07-21-2`]** A
resolution in September to "accept documented-but-unwired as the steady
state", with tests pinning the wording of the note that says so.
**[Decision; an operator of Core, as the Mission's design note records]**
8,132 lines of tests of modules nothing reached. **[Observed]**

**When the need moved.** At thirteen revisions from its first day to the
base, the pipeline's entry function appears in `src` only as its own
definition and re-exports. **[Observed]** So the blocking implementation
could not have met the need at any point. **[Candidate]** Core's record of
21 July calls it "provably dead" and decides its retirement. The content
moved to documentation pages, to packs, to Open Packs and to Charter's
glossary kind. The last check in Core was retired on 19 December.
**[Decision; the Operator, as the Saving Grace Mission's record gives it]**
Five months separate the first accepted decision to retire from the
deletion.

**What survived.** The curated vocabulary and its serving, in Open Packs and
Charter. Gone from Core: the commands, seed validation, and the observation
at dispatch. A check of work against the vocabulary in force has no home;
the closing notes say "The successor is not yet delivered". **[Observed]**

**In hindsight.** The review's request for wiring could have been met by
changing a caller, or by recording that there was none. The path found dead
in September could have gone then. One home for term content could have
been chosen before a second was added.

**Repair after the decision to retire.** In November two defects were fixed,
with regression tests and in one case a paragraph in the user guide, in
functions that
only the uncalled entry point reaches: fifteen and seventeen weeks after an
accepted decision had called that code dead. The user guide described
blocking as real until the removal. **[Observed]**

**Counterexamples.** About 64% of the final test volume existed eleven days
after the feature: most of the pipeline's tests were written with it, and
the tests that kept growing while the code stood still were those around it
(packs, parity checks, single terms). The April scan was a proportionate
second attempt, small and measured; nothing seeded the store it read. The
import shim of June was registered with a removal target and removed in
33 days. Parity gates gave true signal while two copies existed. And the
five-month gap was not inertia alone: the July decision tied retirement to
delivering a better check first, a sequence meant to keep a guarantee, and
the prerequisite did not ship.

**Terms.** Competing semantic authorities (CG-MEC-001) fits closely. Repair
of a superseded responsibility (CG-MEC-005) fits the November fixes.
Apparent configurability (CG-PAT-012) fits the strictness and scope
settings, documented for users and reachable by no production path. Inverted
assurance (CG-PAT-013) fits the February tests and September wording pins in
outcome; how they came to be written is not established. Assurance debt
fits the 8,132 lines. Structural ossification does not fit: no
behaviour-preserving change was shown to be blocked.

## 7. A retirement with a stated ending condition

A comparison case, traced by the research session. Nine days before Saving
Grace, 102 upgrade migrations and six helper modules were removed in one
change: 124 files, 16,689 lines out, 59 lines in (`b5ad5b5cd8`, 12 December
2026).

**Need.** Carry projects from old versions forward. Migrations accumulated
from the first releases; 141 migration modules were in the tree at the
eighth release candidate. **[Observed]**

**What made the decision simple.** A stated boundary of applicability,
enforced by a refusal: the change before it makes the tool "refuse projects
below the 3.2.7 upgrade floor" (`6a49ef62ce`). With that, the ending
condition could be checked: "A project at the floor has every one of them
settled in its ledger, so they were dead code for every project this release
still upgrades." Twelve migrations below the floor were kept, "each for a
live responsibility named on a comment line". **[Record]**

**It still cost upkeep, on a smaller scale.** The next commit is "retarget
tests and gates at the 3.2.7 upgrade floor": 185 files and 23,923 lines
removed, almost all of them tests (`c2b66f1520`), about 1.4 lines of test for each line of
migration. Two more follow: one to "re-pin the census floor" (`c51ae6b5de`)
and one to drop a listed exception "the census no longer derives"
(`6e754c4097`). **[Observed]**

**Contrast.** No stated ending condition for the governance package was
found in the records read before the rulings of December. Its retirement
was decided in steps from October, each saying "until" without a date.
**[Observed]**

**Limit.** A migration is a unit with one job and few dependants. The
governance package was imported by 138 files outside it
([Bring Down the House](../operation-bring-down-the-house/README.md), at an
earlier revision). Part of the difference is the difference in what was
being retired.

**Terms.** This is Responsibility-based retirement
([CG-PRA-001](../common-ground/remediations.md#cg-pra-001-responsibility-based-retirement))
with its condition written down in advance. It is one case. It is consistent
with a checkable condition making the decision cheap; it does not show that
it makes the tests and lists cheap to bring back into agreement.
