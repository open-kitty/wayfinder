# Wayfinder issue triage, 27 December 2026: proposal for the Operator

**Read-only.** Nothing has been changed on GitHub. Every change below waits for the Operator's confirmation of the specific list.
Then it is applied exactly as approved. Each close gets its own reasoned comment with the Claude Code footer.

- **Op:** Wayfinder `01MAV5Q3G7166B698032EGYHTC` (planner-priti), branch `op/issue-triage-2026-12-27`.
- **Squad:** a planner-priti triager and an opposed reviewer (reviewer-renata), both loaded through `spec-kitty agent profile show`.
  `spec-kitty charter context` reported no charter in Wayfinder, so only the built-in directives and DIRECTIVE_056 applied.
- **Baseline:** Wayfinder `main` @ `0510168` (26 Dec), and the live state of all 21 open issues. Re-read at 07:45 UTC: all are still open.
- **Scope.** The scope was narrowed to Wayfinder by the Operator's restructuring of 27 Dec, relayed by the dispatcher:
  "one session per repo, and then a separate cross-repo consistency session triager".
  - The unreviewed first pass for Core, Doc Kitty and Events is on branch `ops/triage-first-pass-2026-12-27` (commit `a6c9843`),
    under `kitty-ops/research/triage-first-pass-2026-12-27/`, as input for the per-repo sessions. It has no PR.
  - The cross-repo label comparison (`labels.md` there) went to the dispatcher for the consistency session.

## 1. Labels and types (Wayfinder only)

- **The label set needs no change.** The live set equals `.github/labels.yml` (34 labels), after the relabel Op `01MAFCG5` of 22 Dec.
  No open issue carries a retired label.
  - Two description quirks went to the consistency session, not proposed here:
    - `priority:P0` carries Core's release-blocking text;
    - `triage:stale` reads "reproduce and close", while the governance page reads it as "check against current knowledge".
- **Native types:** 4 open issues are untyped: #162, #163, #164 and #165, the [Question] items of 26 Dec. They become **Task**, per the 22 Dec mapping (question → Task).
- **`status:triage`:** remove it from #162–#165 once their triage is applied. No decision is pending on their triage itself.
- **`triage:needs-decision`:** applied unevenly today.
  - Add it to #24, #132, #133 and #134, whose only remaining step is a ruling and whose bodies state the options.
  - Do **not** add it to #10. That issue was decided on 29 Nov; what remains is an approval of a prepared change and an admin act, which is not a pending choice.
  - Remove it from #82 only if the Architect closes #82 (see §4).
- **`area:*` additions:**
  - #132: `area:ecosystem`.
  - #133 and #134: `area:presentation`. The reviewer amended #134 from `area:ecosystem`, since Doc Kitty's scope is presentation.
  - #165: `area:workspace` (persistence), beside its `area:ecosystem`.
- **Priority:** no Wayfinder issue has a priority label today, so all 20 kept issues get a first one. No P0 arises: Wayfinder releases nothing, per the governance page.

## 2. Milestones

**Recommendation: no milestones in Wayfinder.** The opposed reviewer refuted the squad's W1–W4 proposal, and I agree.

- The shared taxonomy "covers labels only" (Core's guide), so no ruling extends milestones to Wayfinder.
- The roadmap says Wayfinder "does not plan or track the engineering".
- `docs/plans/open-decisions.md` already orders the questions.
- The proposed W1–W4 had no "Done when". Some were contradicted by their own content: deferred issues sat in "W1 Obstructing questions answered". They would be buckets, which is observable adherence without its benefit (DIRECTIVE_056).

If the Operator wants milestones here anyway, he rules their "Done when" first, and the assignments follow. This is decision **D-1**.

## 3. Per issue

Priority reason legend:
- **obstructs** = an answer that current work waits on: #8538 rebuild, Events 13, Charter rc.12, Doc Kitty consumers.
- **governance** = Wayfinder's own upkeep.
- **later** = exploratory or parked.

| # | Title (short) | Type | Priority (reason) | Disposition | Changes on approval | Evidence |
|---|---|---|---|---|---|---|
| 10 | [Maintenance] docs-build as a required check on `main_protected` | Task | P3 (governance) | **keep**: approval plus an admin act | none; no `triage:needs-decision` | Decided 29 Nov. The prepared change (7 Dec comment) applies on the Architect's approval. The live ruleset (GET, 27 Dec) still requires only `docs-validate`. After applying, update "Checked on 2026-11-29" in repository-governance |
| 11 | [Decision] Required approving reviews on main = 0? | Task | P3 (governance) | keep: awaits the Architect | none | Live ruleset: `required_approving_review_count` is 1, and `require_extra_approval_for_unattributed_changes` is true. 7 Dec: decide with #12 (its parent) |
| 12 | [Decision] Merge-authority section; name maintainers | Task | P3 (governance) | keep: awaits the Architect | none | repository-governance:97 says "None are recorded yet" |
| 14 | [Decision] D-12: page status of historical records | Task | P3 (governance) | keep: awaits the Architect | none | open-decisions "Approval in Wayfinder beyond ADR-0001" still says "Decision required" |
| 15 | [Decision] Glossary Pack/activation/establishment wording | Task | P3 (governance) | **narrow** to the Successor wording | edit body to the residue; drop `needs:reconciliation` if done | Pack and activation are now Decided (Keystone D2/D3; glossary:210/217). Only Successor still reads "Proposed wording" (glossary:480) |
| 24 | [Maintenance] Fold the evolutionary-assessment handbook page | Task | P3 (governance) | keep: awaits the Architect | + `triage:needs-decision` | The Architect asked for it to be tracked (PR #23). The page (351 lines) still sits beside the pages it repeats |
| 40 | [Decision] Restated Charter exchanges and guidance contracts | Task | P3 (later) | **narrow**: Wayfinder owes a re-sort first | re-sort research §10's four questions against the 21–26 Dec rulings, then narrow the body | Section 10 (20 Dec) predates Keystone. Keystone answer 8 already decides notice of upstream revisions (open-decisions:731) |
| 82 | [Question] Release builds: timeout, cache-off, macOS | Task | P3 (release administration) | **D-3**: close or defer Q2 | retitle to Q2; then close or `status:deferred` | Q1 and Q3 were answered (19 Dec comment; ADR-0010). The reviewer reads ADR-0010 decision 5 ("mechanics, not guarantees … stay with the component") as answering Q2. But the 19 Dec narrowing already cited decision 5 and kept Q2 open, so this is the Architect's reading to make |
| 83 | [Question] Policy owner when a governance provider is unavailable | Task | P3 (later) | **defer** | `status:deferred` + "Reopen when: a concrete need establishes richer continuation policy (D7), or Core needs a ruling to retire the transitional `report` (Core #8462)" | open-decisions:1016 "Answered in substance". The key owner was deferred by Keystone D7; `report` is transitional for 4.0.0 |
| 92 | [Question] G-11: helping a team establish its ways of working | Task | — | **close as completed** | close with a comment | Answered by the G-11 dispositions Q1–Q5 (`docs/context/architect-disposition-2026-12-20-g11.md`), confirmed first-hand in the PR #93 landing comment (20 Dec). open-decisions marks the entry Decided. The comment will note that Core #3987, one historical defect it cites, is still open in Core |
| 98 | [Question] Core backlog needs with no owner (Clear Bearings) | Task | P3 (later) | keep for now; **narrow after recording** | comment on #164 (now carries row #3208) and #133 (row #5531), then narrow to rows #5741 and #4903 | No Wayfinder doc yet records the new homes. Narrowing first would lose the needs #98 exists to keep. **D-5** concerns #4903 |
| 130 | [Proposal] Multi-repo workspace support | Feature | P3 (later) | **defer** | `status:deferred` + "Reopen when: a concrete consumer journey or contract shows a coordination need across repositories" | The entry's own condition (open-decisions:1740; Crossroads Q9, reaffirmed 26 Dec). The squad's "when the entry is taken up" was circular |
| 131 | [Proposal] Revise Core's consolidation, worktree and lane design | Feature | P2 (obstructs), **flagged** | keep; **D-2** | none until D-2 | Touches Cloud Kitty's #8538 S4 (consolidation), so it is flagged, not re-prioritised. S1b deletes the incumbent lifecycle, so the revision's value falls daily. Of the Core P0s it cites, only #5464 is still open |
| 132 | [Question] Owner of the Kitty Variation doctrine (doc-kitty vs open-packs) | Task | P2 (obstructs) | keep: awaits the Architect | + `triage:needs-decision`, `area:ecosystem` | No ruling anywhere in docs. Two hand-synced copies drift undetected. Blocks doc-kitty#507 (P2) |
| 133 | [Question] Clear Bearings G1 and Doc Kitty's Missions/Ops pages | Task | P3 (obstructs, cheap) | keep: **D-4** may close it | + `triage:needs-decision`, `area:presentation` | No G1 record in docs/context. The bounds in logical-architecture (interfaces read records directly) answer option 2. Holds doc-kitty#345/#347 |
| 134 | [Question] Doc Kitty scope: listing drafts (D10) and EU DPA/TOM | Task | P3 (obstructs, opt-in work proceeds) | keep: awaits the Architect | + `triage:needs-decision`, `area:presentation` | No ruling. doc-kitty#476 and #400 (P2) proceed opt-in. The Doc Kitty first pass suggests deferring the DPA/TOM part after the wind-down |
| 135 | [Question] Owner of terminology checking after Core's glossary pipeline retires | Task | P2 (obstructs) | keep; **Wayfinder owes the entry first** | none (already `triage:needs-decision`) | The body's expected outcome is an open-decisions entry, and none exists (grep at `0510168`). Draft it with alternatives (a)–(c), then the Architect decides. Holds open-packs#431 |
| 162 | [Question] Lightweight governance and authority provisioning, organisational domain | Task | P2 (obstructs: Charter rc.12 ships a realisation) | keep; **D-6** | type Task; − `status:triage` | G-11 Q4 and open-decisions:2817 ("not now") defer the organisational domain. That the Operator named this objective is relayed only in the issue body |
| 163 | [Question] Multi-agent collaboration via a shared canvas | Task | P3 (later) | keep | type Task; − `status:triage` | Exploratory; needs the messagebox account first. Nothing in flight depends on it |
| 164 | [Question] Where Mission artefacts live vs the event ledgers | Task | P2 (obstructs: Events 13 / 25 Dec persistence rulings) | keep | type Task; − `status:triage`; comment recording that it carries #98 row spec-kitty#3208 | open-decisions:1600 "Where an undertaking's records are kept" holds an Events exception pending this decision |
| 165 | [Question] Shared Git and persistence library | Task | P2 (obstructs: Events-owned persistence) | keep | type Task; − `status:triage`; + `area:workspace` | Events owns persistence (25 Dec rulings). events#417 is open |

**Counts**
- Dispositions: 1 close as completed (#92), 3 narrow (#15, #40, and #98 after recording), 2 defer (#83, #130), 1 to rule (#82), 14 keep.
- Changes: 4 types set, 20 first priorities (6 P2, 14 P3), 8 label additions, 4 `status:triage` removals, 0 milestones.

**Flagged, not re-prioritised:** #131, which touches Cloud Kitty's #8538 S4.

**Closed mid-pass:** none (re-checked 27 Dec 07:45 UTC).

## 4. Decisions that need the Operator (or the Architect)

1. **D-1, milestones.** Should Wayfinder carry milestones at all? The recommendation is no (§2).
2. **D-2, #131 against #8538 S4.** Either S4 (Cloud Kitty) will consume a Wayfinder revision of the consolidation, worktree and lane design, which raises #131 to P1 and makes it time-boxed; or S4's own design supersedes it, and #131 closes as not planned. Better decided before S4's spec settles.
3. **D-3, #82 Q2 (Architect).** Does ADR-0010 decision 5 answer "cache-off: guarantee or proxy?"
   - If yes, close as completed.
   - If not, retitle to Q2 and defer: "Reopen when: an ecosystem release practice is commissioned, or a reproducibility failure occurs."
4. **D-4, #133 (Architect).** Do the bounds in the logical architecture already answer Clear Bearings G1? If yes, #133 closes and doc-kitty#345/#347 are released.
5. **D-5, #98 row spec-kitty#4903.** Is "research external users before setting priorities" product strategy to drop, or a need to keep here?
6. **D-6, #162.** Does naming "lightweight governance and authority provisioning" as a design objective (25–26 Dec, relayed) lift G-11 Q4's deferral of the organisational domain?
7. **Awaiting the Architect:** #10, #11, #12, #14, #24, #132 and #134.
   - **#10** is the cheapest: approving the prepared ruleset change, then an admin act.
   - **#132** has the most effect: two copies of the Kitty Variation doctrine drift today.

## Verified and not verified

- **Verified:**
  - live state of all 21 issues;
  - the live ruleset for `main` (#10, #11);
  - absence of the records cited (#132, #133, #135);
  - the 19 Dec narrowing comment on #82;
  - ADR-0010 decision 5 text;
  - open-decisions and glossary line references at `0510168`.
- **Not verified:**
  - that the Operator named #162–#165 as design objectives (the issue bodies are agent-written relays);
  - Charter rc.12's `authoritySource` (ADR-0097);
  - whether #8538 S4's spec intends to cover consolidation design (#131).
