---
okf_version: "0.2"
title: Operation Independent Lives
description: Research in progress on the lifetimes of undertakings, execution environments, contributions, evidence and dependencies, and what Core's execution-layer incidents show.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Hub
tags: [research, independent-lives, research-evidence]
related:
  - research
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The work-package
> reports are complete, the synthesis has been revised after an independent
> adversarial review, and the dossier awaits review by the Architect. Nothing
> here is a decision, and no architectural formalisation has been made from
> it.

# Operation Independent Lives

Research commissioned by the Architect on 7 December 2026
([commission](https://github.com/open-kitty/wayfinder/blob/main/docs/context/architect-response-2026-12-07-cartography-and-independent-lives.md),
sections 3 to 9). It asks whether the operational difficulties seen in the
existing execution layer reveal missing or conflated responsibilities,
inadequate collaboration contracts, implementation defects, or combinations
of these.

## Reports

| Report | Work package |
|---|---|
| [Synthesis](./00-synthesis.md) | The synthesis of all work packages, revised after the independent adversarial review. Not yet reviewed by the Architect. **Start here** |
| [What the research found](./write-up.md) | A write-up for readers who were not in the research, with two incidents told in plain words. It adds no finding |
| [WP1a: Cancelled lanes, dependants and cleanup](./wp1a-incidents-7931-7881.md) | Operational evidence, incidents #7931 and #7881 |
| [WP1b: Acceptance, consolidation and recovery](./wp1b-incidents-8009-7300.md) | Operational evidence, incidents #8009 and #7300; its probe scripts and outputs are under [`probes/wp1b`](./probes/wp1b/) |
| [WP2: Independent lifetimes and the relationships between them](./wp2-semantic-distinctions.md) | Domain-independent semantic investigation |
| [WP3: Capabilities and collaboration guarantees in the execution vertical](./wp3-capabilities-and-guarantees.md) | Capability and guarantee inventory and the incident-to-guarantee correlation; built on the other reports |
| [WP4: Cross-domain scenarios and counterexamples](./wp4-scenarios-and-counterexamples.md) | Scenarios, written independently of WP2 |
| [WP5: The repair-treadmill hypothesis and its competitors](./wp5-causal-investigation.md) | Systems interaction and causal investigation |
| [WP6: Existing realisations in Core](./wp6-existing-realisations.md) | Evolutionary realisation reconnaissance |
| [Evidence register](./evidence-register.md) | Baselines, sources with their status, how each incident was verified, claims resting on one kind of evidence, and which report read which |
| [Independent adversarial review](./adversarial-review.md) | The reviewer's report on the draft synthesis, with twenty claims checked against Core |
| [Corrections after review](./corrections.md) | What the review changed, report by report; the reports are kept as written and carry a correction note |
| [Relayed findings of the release-assurance investigation](./relayed-release-assurance-findings.md) | Findings of an unpublished investigation, relayed by its writer; not checkable by readers |
| [Common brief for researchers](./researcher-common-brief.md) | The brief every researcher followed |

## Evidence limitations

- **Baseline.** Core was read at `831a32710f591b9620091d799cbade1046bcab43`
  (`main`, 2026-12-05). Its history in the research checkout is shallow.
  Statements about behaviour are true of that commit unless a report says
  otherwise.
- **Read, mostly not run.** Researchers read code, tests, records and public
  issue pages. Where something was run, the report says what.
- **A historical defect is not a current defect.** Each report says at which
  commit a defect was observed and whether it was verified at the baseline.
- **Unpublished sources.** The reports of a separate release-assurance
  investigation of Core are not public and were not read by these
  researchers. Its writer relayed a paraphrase of the relevant findings, kept
  as [relayed findings](./relayed-release-assurance-findings.md). A reader
  cannot check that page against the reports. Anything that rests on it alone
  is marked as relayed.
- **Independent researchers.** The reports were written separately and may
  disagree. Disagreements are evidence and are kept.
