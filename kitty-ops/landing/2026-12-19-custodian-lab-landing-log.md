# Custodian Lab landing log, 19–20 December 2026

Op `01MA89X5SNMR7BZMDJ54G3BGY4` (still open). Ad hoc landing work, not a Mission.
Every merge is a rebase merge pinned to the verified head, on the Operator's direct
confirmation in the lander's session, with a claim comment posted first.

| PR | Merged head | Base branch after | Notes |
|---|---|---|---|
| wayfinder #89 | 28462c06 | cddbda74 | Review bypassed on the Operator's instruction. Two-reviewer pass; one landing fold-in (the record's times; the Events link marked as the relay's), approved by the Operator. |
| wayfinder #90 | 8856b793 | 83f7052e | Review bypassed. Rebased by the lander over 981b87ae (index-row conflicts only; range-diff showed no change to any added line; runbook sha256 b25ff164…c21415 verified). |
| spec-kitty-charter #814 | 7a1c693b | fd21f592 | |
| spec-kitty-events #362 | 0f7d3ff9 | 7ed7ce43 | |
| spec-kitty #8370 | 0374d0b3 | 0a610f50 | |
| wayfinder #95 | 9363134c | 01ab24c6 | Review bypassed. Rebased by the lander over 9934aaa6 with the three held commits from the backup branch; conflict in founding-sources.md only; dispositions hash to f08ea2fb…59ab9759 and 6a14f6cb…9f2df8. |
| spec-kitty-charter #812 | ff66650c | 2a11be03 | Did not overlap #814's changes on main. |
| spec-kitty-charter #811 | cff6fe78 | 2a2fba26 | Merged accepting two caveats from its PR body: `mission accept` refused (SINGLE_BRANCH_REVIEW_NOT_INDEPENDENT); generated clients enforce neither oneOf nor dependentRequired. No file overlap with #812. |

Pending: spec-kitty #8334, held by the dispatcher for a new head (Charter client pin to rc.6).

For the Operator to delete: `backup/provisioning-and-product-composition-2026-12-19-hold` (wayfinder).

Note: `spec-kitty dispatch` in this worktree reported no charter activations and routed to generic-agent.

## Governance notes (added at close)

- Wayfinder has no activated charter (a known repo state), so `spec-kitty dispatch`
  routed this Op to generic-agent without governance context.
- The landing-contributor-prs procedure (open-packs @ 89c55035) was not read: open-packs
  was not attached. The lander worked from its commission.
- Op 01MA7Z6N7JKF48HEVCZPHYC8AH (#95's records) was closed by the dispatcher, not here.
- spec-kitty #8334 is left to a fresh Op opened in spec-kitty.

Landings covered: wayfinder #89, #90, #95; spec-kitty-charter #814, #812, #811;
spec-kitty-events #362; spec-kitty #8370.
