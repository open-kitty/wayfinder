---
title: "Rulings on B2 and B3: tokens, authority and composition"
description: "The Architect's rulings of 2026-12-12 on token permissions and authority (B2) and on offering identity and composition (B3)."
doc_status: active
updated: 2026-12-12T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, enlightened-kitty, charter, security, authority, composition]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys
---

# Rulings on B2 and B3: tokens, authority and composition

> [!NOTE]
> **Source record.** The Architect's reply of 12 December 2026, at about
> 15:55 UTC, to the decision pack on B2 (token permissions) and B3
> (offering identity and composition). The Architect gave it directly in
> the conversation of [the dispatching session], which relayed the rulings
> to the curator session; the curator session copied the full message from
> that session's transcript, since the relay left out its opening and
> closing paragraphs. The text is unchanged, as the curator session reports;
> the transcript is not published. The decision pack it answers
> is evidence in the Charter repository (spec-kitty-charter branch
> `claude/b2-b3-decision-pack` at `bc0b91b`); it is not reproduced here.
> B2 and B3 were asked for in the [revised rulings on the afternoon
> decision
> sheet](./architect-rulings-2026-12-12-afternoon-sheet-and-e7-journeys.md#3-authority-and-security),
> section 3. Some paragraphs concern how the agent sessions work (branch
> permission, reports); they are kept because they are part of the
> message. This page ratifies nothing, changes no status and is not edited
> to track later decisions.
>
> **What it holds.** B2-1: discoverability apart from access, the actual
> trust boundary documented, and no claim of isolation between mutually
> untrusted consumers where it is not implemented; visibility and
> entitlement machinery deferred where appropriate. B2-2: plain scoped
> bearer tokens, proportionate to current needs; OAuth or
> identity-provider infrastructure not required. B2-3: offering
> publication authority apart from activation composition and
> modification authority; modification must not circumvent establishment
> or replacement restrictions; selection, exclusion and preset application
> can be consequential governance changes; scope names and implementation
> delegated. B3-1: composition incompatibility assessed within the
> relevant closure; independent publication need not be compatible with
> every other offering; pack validation continues. B3-4: root packs
> selected explicitly; registering an offering never silently alters
> established governance; declared transitive dependencies may resolve
> deterministically; revision adoption and dependency evolution stay
> separate. Also: standing permission for appropriately scoped branches
> and PRs within authorised undertakings, without expanding merge,
> publication, destructive-operation or architectural decision authority;
> construction to proceed; no reports that merely restate the rulings;
> the resulting capabilities to be demonstrated.

Approved, with the qualifications below.

The change in operating emphasis is appreciated. In particular, exercising delegated judgement over the seven engineering decisions rather than referring them was appropriate.

B2-1 — Approved. Defer activation-specific visibility and entitlement machinery where appropriate for the current deployment model. Distinguish discoverability from access. Do not claim isolation between mutually untrusted consumers where it is not implemented. Document the actual trust boundary.

B2-2 — Approved. Plain scoped bearer tokens are proportionate to the current needs. No OAuth or identity-provider infrastructure is required.

B2-3 — Approved. Separate offering publication authority from activation composition and modification authority. Ensure that modification permissions cannot circumvent establishment or replacement restrictions. Selection, exclusion and preset application can themselves constitute consequential governance changes. Delegate exact scope names and implementation.

B3-1 — Approved. Assess composition incompatibilities within the relevant closure. Independent publication must not require compatibility with every other available offering. Continue meaningful pack validation.

B3-4 — Approved. Require explicit selection of root packs for an activation. Registration of additional offerings must not silently alter established governance. Declared transitive dependencies may be resolved deterministically without manual enumeration. Revision adoption and dependency evolution remain separate concerns.

Branch permission — Approved. Create the isolated branch and small PR for the handbook change. You also have standing permission to create appropriately scoped branches and PRs for independently reviewable contributions within authorised undertakings. This does not expand merge, publication, destructive-operation or architectural decision authority.

The specialist assignments are appropriate. Proceed with construction.

Do not commission additional reports merely to restate these rulings. Incorporate them into the relevant existing guidance and implementation work.

Demonstrate the resulting capabilities.
