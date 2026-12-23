---
okf_version: "0.2"
title: "Operation Afterimage: the commission, as relayed"
description: "The commission of Operation Afterimage and the Operator's decision on how to conclude it, as relayed to the research session by the Root Dispatcher on 23 December 2026."
doc_status: draft
updated: 2026-12-23T00:00:00Z
type: Context
kind: Reference
tags: [research, commission, afterimage, core, governance]
related:
  - research/operation-afterimage-2026-12
  - research/operation-afterimage-2026-12/debrief
  - adr/0007-core-executes-work-and-consumes-established-governance
audience:
  - profile: architect
    guidance_text: The commission and the concluding instructions as they reached the research session, so that you can check the relay against what you gave.
  - profile: kitty-maintainer
    guidance_text: What the research was asked to do and not to do. It authorises no implementation and adds no release prerequisite.
---

# Operation Afterimage: the commission, as relayed

The Root Dispatcher (`session_019C2Tk4FVcpEaNNTZmcgAVV`) created the research
session (`session_019C2Tk4FB1h9istdkz4LvR9`) on 23 December 2026 with the
commission below, quoted in its message as "Commission (verbatim)". It names
architectural oversight as [the Architect's delegate], the Architect. The research session
did not receive the commission first-hand, and has not compared it with a copy
held elsewhere. It is kept here as relayed. This page is not a source record
and carries no authority of its own.

**How it is reproduced.** The wording is unchanged. Headings are demoted for
Markdown. Everything under "The commission" is relayed text, not this page's
own words.

## The commission

### Context

Operation Saving Grace removed substantial incumbent governance machinery from
Core. The interim #8410 qualification subsequently demonstrated successful
governed operation using independently released Charter and Open Packs
artefacts.

However, successful operation of the successor does not establish that the
displaced responsibilities have been completely retired.

We have previously attempted architectural substitution only to discover that
substantial portions of the original system remained embedded in Core. We
intend to avoid repeating that mistake.

### Research question

Which responsibilities, mechanisms and artefacts associated with incumbent
governance or Charter-owned provisioning remain in Core, and which of them
still serve a legitimate architectural purpose?

### Investigate

- Local governance decisions, policy resolution and competing sources of
  authority.
- Local composition, generation, installation, discovery or provisioning of
  governance artefacts.
- Bundled definitions, defaults, templates, configuration and distribution
  mechanisms.
- Standalone, fallback, bootstrap and upgrade paths that may retain superseded
  behaviour.
- Indirect dependencies, dormant entry points and tests that preserve obsolete
  mechanisms.

Trace actual execution and data flows. Examine both fresh installations and
existing projects where relevant.

### Architectural distinctions

Do not mistake Core's legitimate receiving-executor responsibilities for
governance residue.

Preserve, where justified:

- Consumption of Charter-supplied effective definitions.
- Execution, state management, admissibility and appropriate refusal
  behaviour.
- Provenance and recorded adherence.
- Standalone execution using explicitly supplied definitions.
- Demonstrably necessary migration behaviour.

The existence of a consumer, test or historical requirement is evidence to
investigate, not sufficient justification for permanent retention.

### Expected deliverable

An evidence-backed inventory identifying:

1. Superseded responsibilities and their concrete implementation locations.
2. Legitimate retained capabilities and their justification.
3. Ambiguous cases requiring architectural judgement.
4. Reachability and consequences of proposed removal.
5. A small, ordered retirement proposal, with behavioural verification
   appropriate to each removal.

Include contrary findings and investigation limitations. It is perfectly
acceptable to establish that a suspected liability no longer exists.

### Constraints

- Investigate the actual mainline baseline following #8478.
- Research before implementation.
- No speculative compatibility layers, replacement abstractions or additional
  assurance gates.
- No integration branch.
- No deletion quotas.
- Do not interrupt ongoing S2, lifecycle or consumer qualification work.
- Coordinate with the Custodian Lab without commissioning duplicate research.

Success means understanding what remains, why it remains, and what can
responsibly disappear.

## The dispatcher's notes, summarised

The commission came with notes from the dispatcher. They are summarised here,
not quoted:

- Use a research Op; start only after Core #8478 merges, and record the main
  commit after it as the baseline.
- Run a profile-loaded squad with distinct lenses, one of them opposed and
  arguing for retention. Verify every finding first-hand. Run the installed
  product, with a fresh `init` and an upgrade from rc9.
- Reference points not to be re-opened but tested:
  - the Architect's words of 22 December ("the core's copy needs to be
    removed, the charter is to supply the definition");
  - the Operator's clarification that "Core's copy" means Core's own
    maintained catalogue and provision of definitions, not the definition an
    undertaking recorded;
  - ADR-0007 I-1 and D-1a;
  - Core #8458 as the ungoverned path, never an implicit fallback;
  - Core #8470 as an open Undertaking II question;
  - pack content from Open Packs, Core holding only pins.
- Treat the open pull requests of Operation Shattered Glass and the merged
  Core #8459 as known.
- Deliver a Markdown report; make no code changes and open no pull requests
  or issues; propose any Wayfinder record rather than write it.

## The Operator's decision on concluding, as relayed

After the report was delivered, the dispatcher relayed the Operator's decision
of 23 December 2026, superseding the last instruction above. Summarised, not
quoted:

1. File one Core issue covering the upgrade defect found (the in-flight stop
   missing a default Mission run from `main`) and the omission of the
   incumbent notice from `upgrade --dry-run --json`, with reproduction and
   evidence, and no code change.
2. Conclude the research with an evidence-backed debrief and a Wayfinder pull
   request covering the baseline and scope; the remaining mechanisms; their
   consumers, reachability and ownership; the justification for retaining,
   transferring or retiring each; the R1 to R5 sequence, its dependencies and
   consequences; the guarantees each retirement must keep; and contrary
   findings, uncertainties and unverified assumptions.
3. Record the outstanding decisions in Wayfinder's existing open-questions
   structure, Q1 to Q10 and Core #8470. For Q1, distinguish a default
   hard-coded in Core, one chosen explicitly by the user or project, one
   supplied through Charter's governing context, and standalone execution of
   an explicitly supplied definition. For R2, distinguish governed
   consumption, behaviour when the provider is unavailable, and legitimate
   standalone execution; provider availability must not legitimise a
   competing local source of governance authority.
4. Do not start retirement implementation; the Operator settles the
   questions first.
5. Mark nothing active or Accepted, add no approval stamp, and leave the
   pull request for the Wayfinder lander to land with the Operator's
   confirmation.
