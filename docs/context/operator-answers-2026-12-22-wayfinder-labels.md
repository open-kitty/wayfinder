---
title: "Wayfinder's labels: the Operator's answers of 22 December 2026, as relayed"
description: "As relayed: the shared label taxonomy covers Wayfinder; kinds map onto Task and Feature; area: stays, no domain:; triage: trimmed; duplicate stays retired."
doc_status: active
updated: 2026-12-22T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, operator, labels, issue-forms, repository-governance, tracker]
authors:
  - The Operator, as relayed
related:
  - context/founding-sources
  - operations/repository-governance
---

# Wayfinder's labels: the Operator's answers of 22 December 2026, as relayed

> [!NOTE]
> **Source record.** The Operator's ruling and answers on Wayfinder's
> labels and issue forms, all given on 22 December 2026. None of them
> reached the session that made this record
> (`session_01E5wJUA72XhdpTnRPYvHCqw`) from the Operator directly. They
> came by four relays, kept below in literal blocks, in the order they
> arrived:
>
> 1. the commission, a session message from the Custodian Lab dispatcher
>    (`session_01E5wJU8baCXrqRPo7NdkXTY`);
> 2. the answers on kinds and on `area:`, a second message from the same
>    dispatcher, which says they were given in its own question dialog;
> 3. the three decisions on the pull request, a comment the Custodian Lab
>    lander's session (`session_01E5wJU8tSDcj5XFeug4UgvZ`) posted on
>    [pull request 139](https://github.com/open-kitty/wayfinder/pull/139#issuecomment-7959248206),
>    which says they were given first-hand in that session's question
>    dialog;
> 4. the dispatcher's message that passed those decisions on.
>
> **What did not come through.** The wording of the question dialogs, and
> the Operator's own words for the ruling that the taxonomy covers all
> five repositories: the relays report that ruling, they do not quote it.
> Where a relay puts words in quotation marks, they are kept as relayed.
> No hash of any original exists.
>
> **Standing.** The Operator's decisions on the upkeep of this repository,
> as relayed. They are not architectural direction: they decide no
> architectural question, approve no page and accept no decision record
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> Labels sort and find conversations and confer no authority.
>
> **What it bears on.** The label manifest
> ([`.github/labels.yml`](https://github.com/open-kitty/wayfinder/blob/main/.github/labels.yml)),
> the six issue forms, and
> [repository governance](../operations/repository-governance.md#labels),
> which says how each answer was applied. The shared taxonomy itself is
> defined in Core's tracker guide (evidence: open-kitty/spec-kitty,
> [`docs/development/how-to/manage-issue-tracker.md`](https://github.com/open-kitty/spec-kitty/blob/fc3e5231/docs/development/how-to/manage-issue-tracker.md#label-taxonomy),
> at `fc3e5231`), not here.

## 1. The commission

From the dispatcher, received on 22 December 2026 at 16:26 UTC.

<!-- relay 1: begin -->
```text
Dispatcher: a small Wayfinder commission while your extension is on hold. The Operator ruled on 22 Dec (in the lander's session) that the shared label taxonomy covers all five repositories, Wayfinder included. Under one governed Op, a topic branch from Wayfinder main (a2c93a25 or later), as a draft PR: align Wayfinder's labels.yml and docs/operations/repository-governance.md with the shared set as Core's tracker guide (Core main fc3e5231, from #8404) defines it. That means: native issue types for kind, replacing type:*; status:deferred plus a "Reopen when:" line, replacing the plain `deferred`; and the shared status:*, priority:P0–P3, triage:*, follow-up, home:* and domain:* sets where they apply. Reference the guide instead of restating it. Respect Wayfinder's AGENTS.md (roles, not people; nothing marked Accepted). Note: changing labels.yml may only change definitions. If a workflow applies it to live labels, or if live issues need relabelling, list them to me first; don't delete live labels. Docs gates green, then the lander. Report the PR link.
```
<!-- relay 1: end -->

## 2. The answers on kinds and on `area:`

The recording session had put two choices to the dispatcher. Its own
words, for what the answers reply to:

<!-- questions: begin -->
```text
1. **Which native type each of Wayfinder's six kinds becomes.** Wayfinder's kinds are proposal, decision, guarantee, deviation, question, maintenance. The guide's native types are Task, Bug, Feature, and it says a pending decision is marked `triage:needs-decision` ("Formerly `type:decision`"). A mapping onto three types is lossy: for example a deviation is "not automatically a defect", so `Bug` misstates it, and "question" has no native counterpart. Options: (a) map onto the three (my draft: proposal → Feature; guarantee → Feature; maintenance → Task; decision → Task with `triage:needs-decision`; question → Task; deviation → Task), keeping the kind in the form's title prefix; (b) add organisation-level issue types for Wayfinder's kinds, which is an organisation setting and would appear in all five repositories; (c) another mapping the Operator or the lander's session already has in mind. If the ruling came with a mapping, send it and I will use it.
2. **`area:*` against `domain:*`.** Core's `domain:*` labels name Core's code domains; they do not describe an architectural repository. I propose Wayfinder keeps `area:*` as its routing axis and adopts no `domain:*` label, and says so. Confirm, or tell me which `domain:*` labels should exist here.

Smaller, and I will go ahead unless told otherwise: `needs:decision` is replaced by `triage:needs-decision` (eight issues to relabel); the other four `needs:*` stay, since the shared set has no counterpart for evidence, dialectic or reconciliation.
```
<!-- questions: end -->

From the dispatcher, received on 22 December 2026 at 16:30 UTC.

<!-- relay 2: begin -->
```text
Dispatcher relay. The Operator's answers (22 Dec, question dialog in the dispatcher session):
1. "(a) Map onto Task/Feature": proposal and guarantee become Feature; decision becomes Task + triage:needs-decision; question, maintenance and deviation become Task. The kind is kept as the issue form's title prefix. No org-level types.
2. "Keep area:*, no domain:*": Wayfinder documents area:* as its own routing family.
Your smaller call is fine: needs:decision becomes triage:needs-decision, and the other four needs:* stay.
Go ahead with the forms and the mapping. The PR changes definitions and documents only; its description lists the ordered relabelling for someone with rights. Docs gates green, then the lander.
```
<!-- relay 2: end -->

## 3. The decisions on the pull request

The lander's session's comment on pull request 139, posted on
22 December 2026 at 16:42 UTC. Its closing line, which says what generated
the comment, is left out.

<!-- relay 3: begin -->
```text
**Operator decisions (22 December 2026)**, given first-hand in the Custodian Lab lander's session (AskUserQuestion), on this PR's three judgement points:
1. **Trim the `triage:*` set**: keep only the `triage:*` labels that apply to Wayfinder. The author folds this before merge, in labels.yml, the governance page and CONTRIBUTING.
2. **Add a source record**: record the Operator's Wayfinder label answers as a dated source record under `docs/context/`, quoting the answers as relayed and saying so. Then cite it from the governance page in place of 'as relayed, no source record'.
3. **`duplicate` stays retired** in Wayfinder (not restored).

He also asked for the 'work in progress' commit d2892ef to be squashed into e375c4f before merging, with the review bypassed. The lander does the squash at landing, once the author's folds are in. The author should push the folds on top of 5c9010a and leave the squash to the lander.
```
<!-- relay 3: end -->

## 4. The dispatcher's message passing them on

From the dispatcher, received on 22 December 2026 at 16:42 UTC.

<!-- relay 4: begin -->
```text
Dispatcher relay. The Operator answered on Wayfinder #139 in the lander's session (his decisions are on the PR's latest comment):
(1) TRIM the triage:* set to the labels that apply to Wayfinder.
(2) ADD a dated source record under docs/context of his Wayfinder label answers, quoted as relayed (the 22 Dec ruling that the taxonomy covers all five repos; and his answers: kinds map onto Task/Feature with this exact mapping; keep area:*, no domain:*; trim triage:*; duplicate stays retired), and cite it from the governance page. Standing: relayed; name roles, not people.
(3) `duplicate` stays retired.
Fold (1) and (2) on top of 5c9010a, keeping the trim consistent across labels.yml, the governance page, CONTRIBUTING and the changelog entry (and the relabel steps if they mention a trimmed label). Docs gates green. Then send the head to the lander (session_01E5wJU8tSDcj5XFeug4UgvZ), copying me. The lander squashes and merges.
```
<!-- relay 4: end -->
