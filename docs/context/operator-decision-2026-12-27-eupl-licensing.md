---
title: "Relicensing the core tools under the EUPL: the Operator's decisions of 27 December 2026"
description: "Spec Kitty core, Charter, Events and Doc Kitty move from MIT to EUPL-1.2 or later by consent in circle; Open Packs stays MIT; licensor, DCO, output exception, objective."
doc_status: active
updated: 2026-12-27T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [source-record, operator, licensing, eupl, governance]
authors:
  - The Operator, first-hand
related:
  - context/founding-sources
  - context/operator-evaluation-2026-12-25-ecosystem-curation
---

# Relicensing the core tools under the EUPL: the Operator's decisions of 27 December 2026

> [!NOTE]
> **Source record.** The Operator gave these answers first-hand on
> 27 December 2026, in the question dialog of the Custodian Lab lander
> (`session_01E5wJU8tSDcj5XFeug4UgvZ`), while it was landing
> open-kitty/.github pull request 11, the governance page's statement of
> how Open Kitty's work is licensed. An agent working for the lander, in
> the same session, wrote this record from the questions and answers as
> that session holds them. They are quoted below in a literal block, in
> the order given. One thing is normalised: an HTML entity is written as
> the character it encodes (`R&D`). The answers are otherwise unchanged,
> spelling included.
>
> The text inside the block hashes to SHA-256
> `49747dac6437e13a6b33abfba33d250483a833ff061a9b066f29c2b9abc96c83` (UTF-8, one trailing newline).
>
> **Standing.** The Operator's decisions on how Open Kitty's own work is
> licensed. They concern community governance, not architecture: they
> approve no page and accept no decision record
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> They are not legal advice, and no lawyer has reviewed them.
>
> **Why it is recorded.** The lander asked whether to record the consent
> decision before the governance page cites it, since it had no written
> record. The Operator answered "Record it in Wayfinder". The governance
> page links here.

## The questions and answers, first-hand

```text
Question: The .github #11 governance page says Open Kitty is moving from MIT to the EUPL-1.2, and that the change is under review. All five product repositories are MIT today. No decision record exists, and no relicensing PR exists yet; Charter #902 is a draft that only prepares for one. The only source is the Op's request text. How should the page describe the licence move?
Answer: decided by community referendum, discussed in circle, no objections were raised.

Question: The review also found claims that are firmer than the EUPL's text. Main points: - It says separate works that only interface with the components are 'not affected', but the EUPL leaves what counts as a derivative work to copyright law (Art. 1), so a pack that copies Charter doctrine could be one. - It says obligations apply only to modified versions offered as a network service. In fact, sharing even unmodified copies obliges you to keep the notices and provide the source (Art. 5), and a combined work may be released under a compatible licence such as the GPL. - 'Improvements flow back to everyone' and 'you do not need our permission' leave out the licence conditions, and Open Packs stays MIT. - Smaller: name no licensor beyond the copyright holders, and rename the 'Evolving this foundation' heading, since the page says there is no foundation. Fold these corrections, normalise the trailers, then merge? CI has no checks here, so I'd rely on the author's local site build.
Answer: fold all, license holder for now is Open Kitty Community and contributors. We also need to add a DCO and DCO agreement in our PR templates for the EUPL repisitories.

Question: I've folded your answers into .github #11 (nothing pushed yet). The licensing part of the governance page now says: - 'The move to the EUPL-1.2 was decided by community referendum: it was discussed in circle, and no objections were raised. Each component listed as transitioning remains under the MIT licence until its licence change is merged and released.' - 'The licensor of the EUPL-licensed components is the Open Kitty Community and contributors: the copyright holders themselves, not a legal entity.' - 'Once a component has moved to the EUPL-1.2, contributions to it are made under the Developer Certificate of Origin 1.1: each commit carries a Signed-off-by line, and the component's pull request template asks contributors to confirm it.' The EUPL wording now follows Articles 1 and 5: obligations apply on distribution or online access, with or without changes; the compatible-licence route is stated; and interface-only works are described as our reading, since the licence leaves that question to copyright law. 'Evolving this foundation' becomes 'Evolving our governance'. Trailers are normalised. The PR templates themselves aren't changed here: no repository is on the EUPL yet. I'd ask the dispatcher to add the DCO sign-off and confirmation to each repository's template in its own relicensing PR. Push this and merge #11 (the repo has no CI checks), with the templates handled in the relicensing PRs?
Answer: First, dispatch a review squad. the main objective is basically:
We want people to build businesses with Open Kitty and our tools. We don't particularly want Open Kitty's community to become somebody else's unpaid R&D department.

Question: Both reviews of .github #11 are back. They say EUPL-1.2 serves your aim, since it closes the proprietary-fork and hosted-service routes that MIT leaves open, but the page never says why. Shall I fold this wording? - State the aim near the licence table: build businesses with the tools; whoever distributes or hosts the core tools shares their changes; Open Packs stays MIT so companies can adapt doctrine freely. - Describe the EUPL correctly: copies and derivatives are shared under the EUPL, with notices, the licence and the source (Art. 5). - Say reciprocity is strong but not absolute, because a combined work may go out under a compatible licence such as MPL. - Last MIT release stays MIT; there is no CLA, so nobody, Open Kitty included, can take the work proprietary. - Name use: the licences grant no right to present a product as Open Kitty or Spec Kitty. - Licensor: the contributors who distribute the components grant the EUPL. Spec Kitty, Inc.'s code keeps its MIT notices, since Spec Kitty, Inc. never granted the EUPL. - The decision becomes 'decided by consent in circle', since 'referendum' means a vote.
Answer: Fold all of it

Question: Spec Kitty and Charter copy templates, command files and doctrine into users' own repositories. Under the EUPL those copied files are part of the licensed work, so a company that ships its repository with them ships EUPL files. That cuts against 'build businesses with it'. What do you want?
Answer: Add an output exception

Question: The consent decision has no written record to cite. Its date isn't recorded, and nothing links to it. Should I record it first?
Answer: Record it in Wayfinder

Question: Which EUPL version should the relicensing use? Article 5 lets a work move to a later EUPL version unless it is marked 'EUPL-1.2 only'.
Answer: 1.2 or later
```

## What was decided

- **The core tools move from MIT to the EUPL, version 1.2 "or later".**
  The components are Spec Kitty core, Charter, Events and Doc Kitty. "1.2
  or later" lets a component move to a later EUPL version, as the EUPL's
  own Article 5 allows; it is not marked "EUPL-1.2 only".
- **It was decided by consent in circle.** The Operator's own words were
  "community referendum, discussed in circle, no objections were raised".
  The lander then proposed rendering this as "decided by consent in
  circle", since "referendum" suggests a vote, and the Operator answered
  "Fold all of it". The governance page uses that rendering. The date of
  the circle's decision is not recorded; 27 December 2026 is when the
  Operator stated it.
- **Open Packs stays MIT,** so that teams and companies can adapt its
  doctrine freely (folded with "Fold all of it").
- **The licensor is "Open Kitty Community and contributors",** "for now",
  in the Operator's words. Open Kitty is not a legal entity. Code that
  Spec Kitty, Inc. released under MIT keeps its MIT notices.
- **Contributions to the EUPL repositories are made under the Developer
  Certificate of Origin 1.1,** with a DCO agreement in each repository's
  pull request template. No contributor licence agreement or copyright
  assignment is asked for (proposed by the lander, folded with "Fold all of
  it").
- **Files that the tools generate or copy into users' projects get an
  output exception,** such as templates, command files and doctrine, so
  that users may ship them on their own terms. The exception text is to be
  drafted in each relicensing pull request and checked by a lawyer.
- **The objective,** verbatim: "We want people to build businesses with
  Open Kitty and our tools. We don't particularly want Open Kitty's
  community to become somebody else's unpaid R&D department."

## What it does not decide

- **No relicensing has happened.** No relicensing pull request has merged
  yet. Each component remains under MIT until its own licence change is
  merged.
- **The exact wording of the output exception** is not decided.
- **No legal entity** is created or named as licensor.
- **The pull request templates** are not changed by this record; each
  repository's relicensing pull request adds the DCO agreement.
