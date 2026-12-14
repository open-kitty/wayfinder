---
okf_version: "0.2"
title: "Operation Parallax: inventory of the roadmap, decision register and open issues"
description: "Wayfinder's roadmap, decision register and open issues on 14 December 2026 at c390458, read before commissions A and B reported. No dispositions."
doc_status: draft
updated: 2026-12-14T00:00:00Z
type: Context
kind: Reference
tags: [research, roadmap, decisions, issues, inventory, parallax]
related:
  - research/operation-parallax-2026-12
  - plans/roadmap
  - plans/open-decisions
  - context/architect-rulings-2026-12-14-roadmap-and-integration
  - research/direction-check-2026-12-14
---

# Operation Parallax: inventory of the roadmap, decision register and open issues

*Research evidence. An inventory, not an assessment.*

> [!NOTE]
> **What this page is.** The starting state for commission C of Operation
> Parallax: what the roadmap says, what the decision register holds open,
> and what is open in Wayfinder's tracker, each as read on 14 December
> 2026. It was written before the direction validation (commission A) and
> the adversarial review (commission B) reported, and on purpose proposes
> no disposition for any issue and no change to the roadmap. Those follow
> in the synthesis. Nothing here is decided or approved.

**Labels.** **[O]** read by this session in a repository or through the
GitHub API at the revision or time given. **[R]** relayed in the
commission and not verified here. **[N]** a factual note by this session
about a mismatch between two records; not a recommendation.

## Sources and revisions

| Source | Revision or time | How read |
|---|---|---|
| Wayfinder `main` | `c390458e21f4fbd7ceb98a85ef6d2712629c257d` | [O] checkout |
| Wayfinder pull request 49, the direction check | Merged 2026-12-14T07:59:43Z | [O] API |
| Wayfinder pull request 50, the reconciled roadmap | Merged 2026-12-14T12:03:33Z | [O] API |
| Wayfinder tracker: open issues, pull requests, labels, milestones, the ruleset for `main` | 2026-12-14, about 12:30Z | [O] API (REST) |
| Core `main` (spec-kitty/spec-kitty) | `55a30704515e71ce613df58826d13754aef7ccee` | [O] head only, by `git ls-remote`; no file read |
| Charter `main` (spec-kitty/spec-kitty-charter) | `0d08a187a71093e9760aeee81e12eaf6552f7d51` | [O] head only, by `git ls-remote`; no file read |
| Charter epic 768 and the Charter and Core trackers | Not read | See [access gaps](#access-gaps) |

The direction check and the roadmap are pinned to Core `4b9b2852379b` and
Charter `b03865580a35`. Both repositories have moved since. [O]

## The roadmap

[The roadmap](../../plans/roadmap.md) at `c390458` is the page of record;
this is a list of what it holds, not a copy. [O]

| Section | Holds | Standing it gives itself |
|---|---|---|
| 1. Established direction | Eleven statements, from "Core adapts to the intended Charter contract" to the Core command line as initial consumer | Decided, each by a named record |
| 2. Where things stand | Core calls no Charter operation; no responsibility transferred in the window; no named baseline; Core issue 7908 | Observed, at the direction check's pins |
| 3. Obligations of an integration | Five completion conditions for an increment; the baseline; settling consequential contract changes before the compatibility commitment; "freeze obligations, not opportunities" | Accepted (R-3), accepted in direction (R-4), with Dispatch and Candidate detail |
| 4. Worth doing on their own | Seven improvements, none a condition of integration | Triage, Observed |
| 5. Undecided | Six groups of semantic questions; "None blocks the first increment; two are needed by a later one" | R-5 in principle, R-6 in direction |
| 6. Obsolete | Nine plans or responsibilities no longer worked to | Decided, Observed, Triage |
| 7. The next increment | Seven steps, 1 to 3 accepted, 4 to 7 the dispatch's intended progression | "intended progression, not compulsory stages" |
| The six rulings | R-1 to R-6 in the Architect's words | Source record |
| Not on this roadmap | A contract 1.0 and a hosted Charter; Events integration; creeds and values as data; any organisational intelligence capability | Left out on purpose |
| Limits | Six, among them that no record of "Drawbridge" was found in this repository | The page's own |

The Architect's rulings R-1 to R-6 are in their
[source record](../../context/architect-rulings-2026-12-14-roadmap-and-integration.md),
which this session read in full. [O]

## The decision register

[Open decisions](../../plans/open-decisions.md) is "the one worklist".
Its entries at `c390458`: [O]

| Group | Entry | What it leaves open |
|---|---|---|
| Decided in direction, with a residue | Refusal, lapse and concurrent attempts | A constraint never conveyed, a referral never answered, a delegation exceeded; unrepeatable work where exclusivity cannot be enforced |
| | Custody, the operational record and the Coordination destination | Who holds the Coordination destination's records; both readings Candidate, "for the first implementation to test" |
| Candidate answer recorded | Who answers for an Undertaking and who accepts a result | The Candidate answer awaits the Architect |
| | Who keeps an established dependency available | As above |
| | How expectations from several contexts combine | As above |
| | What the lightest arrangement keeps | As above |
| | What operational history is authoritative for | As above |
| | Which existing guarantees are supported | As above; who ratifies the set is not settled |
| Can wait for solution design | Charter matters left open on 12 December 2026 | D-A, D-C, D-M; V-A and V-C; and what later rulings of 12 December left |
| | Recipes and binding governance in Charter | One responsibility or two; how Mission Type, Mission definition and Charter revisions relate |
| | The default placement of coordination records | Which arrangement the product offers by default |
| | What an assurance claim establishes | Whether decision authority and identity are represented, asserted or left outside |
| | The contracts Core adapts to | Whether the Charter service's design is the intended contract and where it is described; who describes the Events contract |
| | What the rulings of 14 December leave open | The baseline; ownership on the line between Core and Charter; the domain proposals |
| | Who holds the legality of a change of standing | The holder; the exact rejection-edge semantics |
| | Approval in Wayfinder beyond ADR-0001 | Per-entry approval; delegation; status of pages that hold no architectural knowledge; a status of its own |
| What the design does not yet answer | Four items | Work not done, not decisions waiting |
| Left to solution design | Twenty-one design choices | "none needs an architectural decision first" |

Other pages under [plans](../../plans/README.md) carry questions and
decide nothing: the design session companion (sessions 1 to 7), the
discussion agenda (C1 to C8), the strategic design rulings (C-01 to
C-25, nine open) and the Charter composition questions (CQ-1 to CQ-26).
The plans hub says they were "checked against it for duplicates only,
not triaged entry by entry". This inventory did not triage them either. [O]

**Mismatches between records.** [N]

- The register's "Left to solution design" still lists "which consumer
  of Charter integrates first" as open. The roadmap, section 1, says R-3
  "answers D-14 for the initial integration".
- The register's "Charter matters left open on 12 December 2026" quotes
  as open the "Selection of the initial integration responsibility and
  transitional activation arrangement". R-3 has since ruled the initial
  responsibility. The quotation is the direction's and is history; the
  entry does not say so at that line.
- The register's frontmatter says `updated: 2026-12-13`; its entry on the
  rulings of 14 December was added on the 14th.

## Open issues

Eleven issues were open on 14 December 2026 at about 12:30Z. None has a
milestone (the repository has no milestones), a parent, a sub-issue or
an issue type. Only issue 40 has an assignee, the Architect. No issue is
closed in this repository. [O]

Issues 10 to 16 were opened on 7 December from the closeout of pull
request 9, and each carries one comment, an "Architect disposition"
recorded on the Architect's instruction that day. Issues 17 and 18 came
from the same landing review. The table quotes that disposition and says
what the repository shows today; it proposes nothing.

| # | Title | Labels | The Architect's disposition of 7 December, or origin | State of the matter at `c390458` [O] |
|---|---|---|---|---|
| 10 | Add docs-build as a required status check on ruleset main_protected | `type:maintenance`, `area:wayfinder` | "Prepare the ruleset adjustment for approval." "Apply only on the Architect's approval of this proposal." | The ruleset for `main` still requires only `docs-validate`. The governance page's "Checked on" note is dated 2026-11-29 |
| 11 | Decide whether required approving reviews on main should be 0 | `type:decision`, `area:wayfinder`, `needs:decision` | "Consider together with #12. The technical enforcement should reflect the intended governance arrangement, not determine it." | The ruleset still requires one approving review; merge methods allowed are merge and rebase |
| 12 | Verify the merge-authority section and name maintainers allowed to instruct merges | `type:decision`, `area:wayfinder`, `needs:decision` | "Consider together with #11." | The section still says the page is a draft the Architect has not verified. Cross-referenced with 11 |
| 13 | Decide on consolidating the elaboration page, question catalogue and evidence pointer page | `type:decision`, `area:wayfinder`, `needs:decision` | "Retain, pending semantic reconciliation." | All three pages are where they were: `plans/architectural-elaboration.md`, `plans/design-sessions.md`, `architecture/observed-implementation.md` |
| 14 | D-12: decide the page status of historical records kept as written | `type:decision`, `area:wayfinder`, `needs:decision` | "Retain for explicit architectural consideration." | The question is now the third point of the register's "Approval in Wayfinder beyond ADR-0001". The issue's link to the anchor `#d-12-approval-granularity-delegation-and-page-status` no longer resolves. Historical records still carry `doc_status: draft` |
| 15 | Reconcile glossary entries (Mission, Mission type, Fulfilment, Objective) with the distinctions | `type:decision`, `area:wayfinder`, `needs:decision`, `needs:reconciliation` | "Address progressively during the relevant domain elaboration." | The glossary was rewritten by the reconciliation of 11 December. Mission is a Candidate description, "governance implications remain open"; Mission Type is marked Decided; Goal and Objective are distinguished; Fulfilment, Pack, Activation and Successor have entries |
| 16 | Decide whether the Architect's expletives stay in published diagram labels and quotes | `type:decision`, `area:wayfinder`, `needs:decision` | "Retain as an editorial decision, distinguishing authored explanatory material from preserved source records." | The two pages the issue names left the architecture reference on 11 December. The labels are now only in `research/founding-solution-architecture/`, kept as written, and research is not published on the site. `architecture/logical-architecture.md` no longer carries them |
| 17 | Navigation check: a local run can pass against a stale dist/ | `type:maintenance`, `area:wayfinder` | From the landing review of pull request 9; the Architect ruled it "does not warrant reopening the landed navigation change" | The check script has no freshness test for `dist/`. Not affecting CI, by the issue's own account |
| 18 | Navigation check: per-page checks have no self-test cases | `type:maintenance`, `area:wayfinder` | As 17. "Add a case only where it guards real behaviour (test economy)" | The cases were not re-counted here |
| 24 | Consider consolidating the evolutionary assessment handbook page into the existing pages | `type:maintenance`, `area:wayfinder` | Opened 9 December on the Architect's request to track it; "the Architect decides" | The page is 345 lines beside two pages of 103 and 126 lines |
| 40 | Confirm the restated Charter exchanges and the guidance contracts (PR #34) | none | Opened 12 December; "Nothing here is decided; all of it is Candidate" | A discussion input was added by pull request 45 ([Open Book input](../operation-open-book/wayfinder-issue-40-input.md)). All pages concerned are still drafts |

Issue 40 is the only one of the eleven about the architecture; the other
ten are about this repository's own governance, editorial practice and
tooling. It is also the only one whose second matter, the semantic
collaboration contracts (D-A), is named by the roadmap as undecided. [O]

## Open pull requests and branches

| | State | Touches |
|---|---|---|
| Pull request 48, "research: Operation Pawl and Claw, ratchet friction in Core" | Open, not a draft, opened 13 December on base `ec033e5` | `docs/research/README.md` and two new pages under `docs/research/pawl-and-claw-2026-12/` |
| The pull request of the session formalising the conceptual direction of 14 December | Not yet open when this was read | To be re-checked before the synthesis |

Six branches besides `main` exist on the remote; five have had no commit
since 12 December or earlier, and the sixth is pull request 48's. None
was read. [O]

## Access gaps

- **The Core and Charter trackers.** This session's GitHub access covers
  Wayfinder only. Core and Charter are readable by git, not through the
  API, so Charter epic 768, its milestone "Integration (responsibility
  transfer)" and Core issue 7908 were not read. What the roadmap says of
  them is as it was relayed to the session that prepared it.
- **"Drawbridge".** Its record is not in this repository, and the
  commission asks that it not be pursued. [R]
- **The dispatch "From reconnaissance to realisation" and the two triage
  debriefs** are not in this repository.
- **The Custodian lab's findings** are requested from the dispatching
  session at synthesis.
- **Core and Charter sources.** Not read for this inventory; commissions
  A and B read them.
