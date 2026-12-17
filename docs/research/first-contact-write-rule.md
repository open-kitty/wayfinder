---
okf_version: "0.2"
title: First Contact's write rule and pointer schema
description: "The no-answer write rule from Core PR #8257 (First Contact), with its negative test, and the pointer-schema drift between #8257 and #8317. Evidence only, 17 December 2026."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, core, charter, integration, first-contact, historical-record]
related:
  - research
  - research/operation-bring-down-the-house/findings
  - adr/0007-core-executes-work-and-consumes-established-governance
---

# First Contact's write rule and pointer schema

*Research evidence, 17 December 2026. A short record, kept so that two
findings survive the closing of Core PR #8257. It decides nothing.*

## Why this record exists

Core PR #8257 ("First Contact") is a draft that showed Core can establish
governance in a Charter service and consult it through a generated client. It
will be closed as superseded once Saving Grace's governed integration lands
(the Captain's approval, relayed by the dispatching session on 17 December
2026). Saving Grace's plan for that integration, as relayed and not settled
direction in Wayfinder:

- Charter's published Python client, `openkitty-charter-client` (relayed; no
  version pinned), replaces #8257's locally generated client and its lock
  file.
- The integration adopts an existing activation and consults it. It does not
  establish one and makes no write to Charter (Operation Bring Down the House,
  D-4).
- The integration carries #8257's contract-version handshake and its
  complete rendering. A refusal for a mission type not in force is proposed
  under a new code (relayed; see
  [the pointer-schema drift](#pointer-schema-drift)).

D-4 and D-5 remain open in Wayfinder
([ADR-0007, Not decided here](../adr/0007-core-executes-work-and-consumes-established-governance.md#not-decided-here)),
and the Bring Down the House extension marks departure 3, adopt rather than
establish, **Qualified**
([extension, section 4](./operation-bring-down-the-house/extension.md#4-the-governed-mission-journey)).

What it does not carry, because it writes nothing, is #8257's rule for a write
that gets no answer. That rule, and a schema drift found while comparing the
two PRs, are recorded here.

The live measurements of #8257 (56 to 88 artefacts per action, one read of
0.2 to 0.35 s, 76 KB rendered for `implement`) are already recorded in
[Operation Bring Down the House, findings, section 1.3](./operation-bring-down-the-house/findings.md),
and are not repeated here.

## Sources

| Source | Revision | Use |
|---|---|---|
| Core PR #8257, branch `claude/fc-baseline-client` | [`416b40d7`](https://github.com/open-kitty/spec-kitty/commit/416b40d7fd429ff62f33f6c4b9ab004c09e12881) (adapter), [`fa02a481`](https://github.com/open-kitty/spec-kitty/commit/fa02a4816952f3fb82dd46eb0b5a32ebec02019b) (journey), [`155a5380`](https://github.com/open-kitty/spec-kitty/commit/155a538042f68d6bbf7bfdaf5690e5aa9c491d92) (presentation) | Read and run. These are the commits rebased onto Core `main` `38924dbe` on 17 December 2026; the earlier tip `81edbe85`, which Bring Down the House cites, carried the same changes |
| Core PR #8317, branch `claude/sg3-governance-provider-state` | as of 17 December 2026 (head not pinned in this record) | Read: `src/specify_cli/core/governance_provider.py` |

## The write rule

**Rule.** A write to Charter that gets no answer has an unknown outcome. It is
never sent again blindly. It implements the operator ruling of 14 December 2026
(relayed; not recorded in a Wayfinder source record): a missing response does
not show that a write did not happen.

In #8257 (`src/specify_cli/charter_service/adapter.py`):

- **One attempt per call.** The generated client is configured with
  `retries=0`. urllib3's default retries a failed request up to three more
  times and re-sends a `PUT` or `DELETE`, which could apply a write twice.
- **An explicit timeout on every call.** The generated client sets none of its
  own, so the adapter passes a `(connect, read)` timeout to each operation.
- **A named outcome.** A write with no answer raises
  `CHARTER_WRITE_OUTCOME_UNKNOWN`. Its remedy names what to read back before
  any repeat.
- **Read back by an id Core chose.** The establishing create is create-only
  (`If-None-Match: *`) under an activation id Core chose, and each selection is
  conditional (`If-Match` on the revision). So a write with no answer is
  resolved by reading the activation by that id, not by repeating the write
  (`journey.py`).

**Its negative test.**
`tests/specify_cli/charter_service/test_adapter.py::test_a_write_with_no_answer_is_sent_once_and_its_outcome_is_unknown`
gives a conditional selection `PUT` no answer from a loopback stand-in, then
asserts three things: the code is `CHARTER_WRITE_OUTCOME_UNKNOWN`, the remedy
names the activation to read back, and the stand-in received the `PUT` exactly
once. The #8257 PR body reports that with the transport's retries left on, the
test fails on the duplicated `PUT`. So it detects a re-sent write.

**Limits.** The test runs against a stand-in, not a Charter service, and it
needs the client #8257 generates locally, so it never ran in CI. Charter's
published client was not checked for its retry or timeout defaults. Saving
Grace's session expects that the rule belongs in Core's thin seam around the
client, not in the client's configuration (relayed, not verified).

**Recommendation, for whoever first writes to Charter from Core:** keep the
rule and the test's three assertions.

## Pointer-schema drift

Both PRs use the tracked pointer `.kittify/charter/charter-service.json`, but
with different keys:

| | Writes or reads | Keys |
|---|---|---|
| #8257 `journey.write_pointer` | writes | `activation_id`, `revision`, `arrangement` |
| #8317 `governance_provider.provider_state` | reads | `activation_id`, `revision`, `on_unavailable` (default `refuse`) |

#8317 copies #8257's pointer path and its `CHARTER_*` refusal codes; it does
not import them. #8317's reader takes its keys with `dict.get`, so
an extra `arrangement` key is ignored, and a pointer #8257 wrote reads as
established under the default `refuse` (read in #8317, not run). Saving
Grace's session reports that its planned adopt command writes
`on_unavailable: "refuse"` explicitly (relayed). A fourth code is
proposed: `CHARTER_MISSION_TYPE_NOT_IN_FORCE`, a refusal. In #8317,
`CHARTER_NOT_ESTABLISHED` means the project has no pointer at all, whereas
#8257 also used it for a mission type that is not in force.
