---
okf_version: "0.2"
title: Operation Crime Scene
description: Research on whether practice in the Spec Kitty CLI and Charter service repositories serves observable proxies instead of their intended benefits - two streams, reviews, synthesis.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Context
kind: Hub
tags: [research, crime-scene, research-evidence]
audience:
  - profile: architect
    guidance_text: Start at the synthesis. Its last section lists the decisions that remain open; nothing in the dossier decides them.
  - profile: kitty-maintainer
    guidance_text: The stream report for your component and its review say what was observed and how firmly. No change is authorised by this dossier.
related:
  - research
  - research/independent-lives
---

> [!WARNING]
> **Research evidence. Not guidance and not architecture.** The two research
> streams are complete, each was reviewed in both rounds by a separate reviewer
> subagent with a fresh brief, run from the same session (see the synthesis,
> [section 7.6](./00-synthesis.md#76-what-independence-do-adversarial-subagent-reviews-provide)). The synthesis has been revised after its own review and again
> after the Operation Legacy reports were released, without a second review. The
> dossier awaits review by the Architect. Nothing here is a decision. The
> commission authorises no corrective implementation and no governance
> change.

# Operation Crime Scene

Research commissioned by the operator in December 2026, also called the
Goodhart Agent investigation. It asks whether the Spec Kitty codebase and its
history show engineering practice optimised for observable proxies instead of
their intended benefits, and whether that materially caused accidental
complexity, low-value verification, maintenance burden, disproportionate
enforcement, change friction, misleading assurance, reduced utility or
architectural deterioration.

Two existing implementations were examined, read-only: the Spec Kitty CLI
(`open-kitty/spec-kitty`, called core here) and the Charter service
(`open-kitty/spec-kitty-charter`, called charter here). The commission's rule
for every finding is "Preserve the purpose, not the ritual". It also says: do
not infer motive from artefacts, and do not treat all complexity or
enforcement as bad.

## Reports

| Report | What it is |
|---|---|
| [Synthesis](./00-synthesis.md) | The consolidated write-up: the reconciled findings, the six aggregation questions, the options, the pattern candidates and the open decisions. Revised after review. Not yet reviewed by the Architect. **Start here** |
| [Core report](./core-report.md) | Round 1 of the core stream, with its review in section 11 |
| [Core addendum](./core-addendum.md) | Round 2 of the core stream: three earlier write-ups checked against core, with its review in section 6 |
| [Charter report](./charter-report.md) | Round 1 of the charter stream, with its review in section 10 |
| [Charter addendum](./charter-addendum.md) | Round 2 of the charter stream: the same three write-ups checked against charter, with its review in section 5 |
| [Charter CS2: test-suite inventory](./charter-cs2-tests.md) | Working file: inventory, stratified sample and probes |
| [Charter CS3: churn and change coupling](./charter-cs3-churn.md) | Working file: commit mix, hotspots, coupling and gates |
| [Charter CS4: incident register](./charter-cs4-incidents.md) | Working file, written before the round-1 review, which corrected several of its flags |
| [Charter CS5: mechanisms and governance matrix](./charter-cs5-mechanisms.md) | Working file: what each mechanism guarantees, the full governance-to-behaviour matrix and the ossification sample |
| [Charter review, round 1](./charter-review-round-1.md) | The reviewer subagent's report on the charter report |
| [Charter review, round 2](./charter-review-round-2.md) | The reviewer subagent's report on the charter addendum |
| [Charter: First Light claims checked](./charter-r2-first-light-verification.md) | Round-2 working file |
| [Participant analysis](./participant-analysis.md) | The dispatching session's own analysis of guard friction. **A participant's view, not a research finding** |
| [Adversarial review](./adversarial-review.md) | The reviewer subagent's report on the first draft of the synthesis |
| [Corrections register](./corrections.md) | Where a reviewer changed a finding: in the two streams, in the participant's analysis and in the synthesis; and what the Legacy reports changed |
| [Operation Legacy as a reference](./legacy/README.md) | Added afterwards. Seven reports of the release-qualification effort for core 4.0, read against the findings: [the claims that bear on a finding](./legacy/legacy-correlation.md) and [the release plan read with the findings](./legacy/legacy-release-plan.md). The reports themselves are not kept here |

The core stream's data bundle is under
[`data/core`](https://github.com/open-kitty/wayfinder/tree/main/docs/research/crime-scene/data/core):
the scanner, its summary and the tables the core report cites. They are files,
not pages. The 10.7 MB per-function inventory behind the summary is not kept
here. The core reviews are sections of the core report and addendum; the core
researcher did not keep them as separate files.

## Evidence limitations

- **Baselines.** Core was read at
  `f8affddd25eec14a0a1be8306854dcc25b30a5c1` (`main`, 2026-12-07) with full
  history. Charter was read at `174a07290fb0c8ec7ea5aef2b8abbc6257376431`
  (`main`, 2026-12-08) with full history. Statements about behaviour, issues,
  pull requests and builds are true of those dates unless a report says
  otherwise. They were not re-checked when these pages were written.
- **No session transcripts and no briefs.** The researchers could not see why
  anyone did anything. Motive is not stated. Conduct is read from commits,
  pull-request text, records and timestamps.
- **Read, mostly not run.** Each report says what was run. Probes ran on a few
  chosen files in each repository.
- **Targeted samples are not prevalence.** A probe on files chosen because
  they show a mechanism illustrates the mechanism. It is not a rate.
- **Association is not causation.** No mechanism was shown to cause a defect.
- **This repository was not read by the researchers.** Both were refused read
  access to Wayfinder by their session's permission policy. The
  [Independent Lives dossier](../independent-lives/README.md) was therefore
  not read; only its write-up was, as supplied to them. Claims that exist
  only in that dossier are marked unverifiable in the addenda.
- **Unpublished sources.** The reports of Operation Legacy were not
  available to the researchers or to the review of the synthesis. The
  operator released them afterwards; they were read at second hand and are
  used as earlier understanding, not as a source of truth
  ([Legacy pages](./legacy/README.md)). The report of a second earlier
  investigation, called Excavation by the commission, is still unavailable.
  The core report refers to the architecture recovery assessment in the core
  repository as the nearest visible predecessor; that assessment is separate
  from Legacy.
- **Two researchers, two methods.** The streams measured different things in
  different ways. Their figures are not directly comparable; the synthesis
  says where.
- **Reviewers were not independent of the work in every sense.** Every review
  here was run by a subagent of the session whose work it reviewed, with a
  fresh brief. The synthesis, section 7.6, says what that does and does not
  provide.
- **The aggregation verified nothing in core or charter.** The synthesis was
  checked against the research files only.

## Provenance of the files

The research files reached the aggregating session from the two research
sessions and the dispatching session, and each was checked against its
sender's manifest before use.

| File here | Researcher's file | sha256 as received (first 12) |
|---|---|---|
| `core-report.md` | `report.md` | `9b2c38d94d12` |
| `core-addendum.md` | `addendum.md` | `69d0ef746c90` |
| `charter-report.md` | `crime-scene-charter-report.md` | `bfe1e1f67217` |
| `charter-addendum.md` | `addendum.md` | `9107034c41e0` |
| `charter-cs2-tests.md` | `work/cs2-tests.md` | `d21652402206` |
| `charter-cs3-churn.md` | `work/cs3-churn.md` | `ed6937d7f17a` |
| `charter-cs4-incidents.md` | `work/cs4-incidents.md` | `d7dfeb2c5480` |
| `charter-cs5-mechanisms.md` | `work/cs5-mechanisms.md` | `657f843d8034` |
| `charter-review-round-1.md` | `work/review.md` | `76d224792c50` |
| `charter-r2-first-light-verification.md` | `work/r2-firstlight-verification.md` | `6b7207ff6958` |
| `charter-review-round-2.md` | `work/r2-review.md` | `d99f22c0bac9` |
| `participant-analysis.md` | `orchestrator-friction-analysis.md` | `bc202331f9f4` (no manifest; computed on receipt) |

Each page adds page metadata and two notes above the researcher's text. The
text itself is unchanged except for the marked changes under
[public suitability](#public-suitability). The files under `data/core` are
byte-identical to the core researcher's.

## Public suitability

This repository is public. Before these records were added, they were checked
for what should not be published here.

- **A person's name, login and account id** appeared in three sentences of
  two charter files, in the findings on the gate bypass and on authorship.
  They are replaced by "[the maintainer account]", "[the maintainer]" and
  "one user account". The note at the top of each of those two pages says so.
  Nothing else in those sentences is changed.
- **The commissioning roles are not named** in the synthesis, this page, the
  corrections register or the review. The research files did not name them.
- **Session paths** such as `/home/user/...` are the researchers' own and are
  left as written. They lead nowhere for a reader.
  Two exceptions: the sandbox paths to a scan script and a probe script in
  the charter CS2 file are shortened to `scratchpad/scan.sh` and
  `scratchpad/probe.sh`, and its note says so.
- **Not changed, and for the operator to judge:** the charter working files
  describe the service's branch protection, its gate bypass and the limits of
  its dependency verification in detail. The synthesis lists this as an open
  decision.

## How this sits with the rest of Wayfinder

These are investigation records about existing implementations. They are kept
as written and are not maintained as descriptions of either repository. They
do not say what the intended architecture should contain, and no page of the
intended architecture rests on them. Wayfinder approves no operational work:
the options in the synthesis are inputs for the people who own those
decisions in each component.
