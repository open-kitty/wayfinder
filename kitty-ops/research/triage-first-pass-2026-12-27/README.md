# Issue triage first pass, 27 Dec 2026: UNREVIEWED evidence

These are the read-only working files of Op `01MAV5Q3G7166B698032EGYHTC` (planner-priti, Wayfinder). They are
handed over as **input** to the per-repository triage sessions, at the Custodian Lab dispatcher's request. They are
**not reviewed**: the opposed review of these rows was stopped when the Operator restructured the work on 27 Dec
("one session per repo, and then a separate cross-repo consistency session triager"). Nothing here was applied to
GitHub, nothing here is a decision, and none of it is intended architecture.

| File | What |
|---|---|
| `squad-brief.md` | The brief every squad member followed (rules, direction as relayed, output schema) |
| `core-A.jsonl` … `core-H.jsonl` | open-kitty/spec-kitty, 662 open issues, one row each, sliced by milestone (A/B: M3; C: M4, M1, M2, M6; D: M8, M13; E: M12; F: M11, M10; G: M7, M9; H: M5 and unmilestoned) |
| `doc-kitty.jsonl` | open-kitty/doc-kitty, 107 open issues |
| `events.jsonl` | open-kitty/spec-kitty-events, 85 open issues, with proposed functional milestones E1–E6 |
| `labels.md` | Cross-repository label and type consistency comparison (proposal) |
| `wayfinder-triage-2026-12-27.md` | **Reviewed** Wayfinder deliverable for the Operator (opposed review applied); `wayfinder.jsonl` and `wayfinder-review.jsonl` are its squad rows and review verdicts |

Baselines: Core `0544370f`, Doc Kitty `e51c060`, Events `c17dc18`, Charter `60e364e`, Open Packs `17607db`, Wayfinder `0510168`.
Issue state was read on 27 Dec 2026 between 07:15 and 07:35 UTC.

Known weaknesses for the reviewing session to test first:

- Many close and supersede proposals rest on work that has **not landed**: Core #8538 S1b is still on its Mission branch,
  and Events PR #443 is a draft. Under Core's tracker guide such issues are "superseded once it lands", not closed now.
- `close-completed` rows should be re-verified by positive evidence on current `main`. Several "keep" rows rely on the
  21 Dec milestone assessments rather than a fresh check.
- P0 candidates left to the Operator: Core #5677 and #7121. Nightly P0s #8573 and #8572 look like false reds.
