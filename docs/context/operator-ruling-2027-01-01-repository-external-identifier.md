---
title: "What other services know a repository by: the ruling of 1 January 2027"
description: "The Operator: each repository has one UUID as its main external identifier, for registration in Charter and Events. It is the existing project.uuid."
doc_status: draft
updated: 2027-01-01T00:00:00Z
type: Context
kind: Reference
tags: [source-record, ruling, identity, charter, events]
authors:
  - The Operator
audience:
  - profile: architect
    guidance_text: The words that say which value identifies a repository across services, and what they leave open.
  - profile: kitty-maintainer
    guidance_text: Which value Charter, Events and Core are to know a repository by, and must not replace.
related:
  - context/founding-sources
  - context/glossary
  - plans/open-decisions
---

# What other services know a repository by: the ruling of 1 January 2027

> [!NOTE]
> **Source record.** The Operator, who holds the Architect role, said this
> first-hand on 1 January 2027, in the session of Spec Kitty Core that prepared
> [pull request 8852](https://github.com/open-kitty/spec-kitty/pull/8852): a
> message, and an answer in that session's question dialog. Another session, the
> one landing Core's pull requests, asked whether to record it here; the Operator
> answered "Yes, draft it". That session copied the text below from the first
> session's transcript. The message also asked for unrelated work, which is left
> out.
>
> The text inside the block hashes to SHA-256
> `c1798681d41907063b07b9f0e4a8dd6b9968a9506eb80fe2005e665781e86c81` (UTF-8, one trailing newline).
>
> **Standing.** Direction. It approves no page and accepts no decision record
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> This page is not edited to track later decisions.

## The ruling

```text
Message of 1 January 2027, 11:28 UTC:

Note: each repository will need an 'activationIdentifier' UUID, which is used as the main external identifier of a repository/project ( registration in charter, events, ....  ) . Be sure we don't accidentally remove/replace that.

Question put to the Operator, answered 1 January 2027, 12:36 UTC:

What is the 'activationIdentifier' you described? No repository or ticket uses that name yet. Two values exist: `project.uuid` in `.kittify/config.yaml` (a UUID made once by `init`) and `activation_id` in `.kittify/charter/charter-service.json` (today a name such as `spec-kitty`, also stored on Events ledger rows). Whatever you choose, PR #8852 would only protect it, not add it.

Answer chosen:

It is project.uuid (Recommended)
```

## What it settles, and what it does not

The recording session's reading, not a ruling.

- **Settled.** A repository has one main external identifier, a UUID, by which
  services such as Charter and Events register it. It is the value Core already
  keeps as `project.uuid` in `.kittify/config.yaml`. It must not be removed or
  replaced by accident.
- **Two identifiers, kept apart.** Charter's activation ID names an established
  governance arrangement
  ([Keystone D2](./architect-handover-2026-12-21-keystone-consolidated.md)).
  This identifier names the repository. "activationIdentifier" was the
  Operator's working name for the second and is easily read as the first.
- **Left open**, and listed in
  [Core issue 8856](https://github.com/open-kitty/spec-kitty/issues/8856): how the
  identifier relates to the `activation_id` that Events ledger rows carry today;
  how a project without one gets it when two clones each add one; and whether the
  key keeps its name. Renaming the key is not what the words above forbid, and
  not something they allow either.

## Where things stand

Evidence from Core at commit `2d6fc988d6`, not intended architecture:

- `spec-kitty init` makes the value once, for a new project, and no longer
  replaces an existing one
  ([glossary of identity fields](https://github.com/open-kitty/spec-kitty/blob/2d6fc988d61a9ddfa20833e92b2cad0dd5db8309/docs/context/identity-fields.md)).
- No service registers a repository by it yet.
