# Op 01MAFCG5: the live relabel that #139 left to someone with the rights

Date: 22 Dec 2026. The Operator confirmed the exact list in the triage session the same day. The steps are those in
[the changelog entry of 22 December](../docs/changelog/2026-12-22-shared-label-taxonomy.md#the-work-left-for-someone-with-the-rights-in-order).
They ran through GitHub's REST API, not `scripts/apply-labels.sh`, because the session that ran them cannot use
the GraphQL API that the script's `gh issue list` and `gh pr list` calls need. The effect is the same.

## Steps

1. **Labels from `.github/labels.yml`:** 18 created and 16 updated, 34 in all.
2. **Native types:** Feature on 130 and 131; Task on 10, 11, 12, 14, 15, 24, 40, 82, 83, 92, 98, 132, 133, 134, 135
   and on the closed 13, 16, 17 and 18.
3. **Title prefixes:** `[Decision]` on 11, 12, 14, 15, 40, 13 and 16; `[Maintenance]` on 10, 24, 17 and 18;
   `[Proposal]` on 130 and 131.
4. **`triage:needs-decision`** on 11, 12, 14, 15, 40, 82 and 135. Each was checked first: it is open, and no
   comment records a final decision. #82 lists what remains open.
5. **Retired labels removed from issues:** `type:*` from 20 issues and `needs:decision` from 8, 28 removals in all.
6. **Retired labels deleted** after a full scan found nothing carrying them: `type:proposal`, `type:decision`,
   `type:guarantee`, `type:deviation`, `type:question`, `type:maintenance`, `blocked`, `deferred` and
   `needs:decision`. The other nine retired names (`bug`, `documentation`, `duplicate`, `enhancement`,
   `good first issue`, `help wanted`, `invalid`, `question`, `wontfix`) were already gone.

## Result

The live label set equals the manifest (34 labels), and every issue has a native type. No pull request carried
a label.
