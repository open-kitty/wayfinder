---
title: Publication, founding sources and the elaboration model
description: Publication to GitHub Pages, explicit founding source records, the Architect's elaboration model, and governance aligned with the live repository settings.
doc_status: active
updated: 2026-11-29T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Changelog
kind: Changelog
tags: [publication, founding-baseline, elaboration]
related:
  - operations/repository-governance
  - context/founding-sources
  - plans/architectural-elaboration
  - adr/0001-architectural-authority-and-knowledge-lifecycle
---

# 2026-11-29 — Publication, founding sources and the elaboration model

**The knowledge base can be read as a site.** A workflow renders `docs/` and
publishes it to `https://open-kitty.github.io/wayfinder/` on every push to
`main`. Publication approves nothing: drafts are published as drafts.

## What changed

- **Site project.** `site/` renders `../docs` with `@spec-kitty/doc-toolkit`
  0.7.1. Nothing in `docs/` depends on it.
- **Workflow.** `docs-site.yml` validates, builds and checks links on every pull
  request, and deploys from `main`
  ([publication](../operations/repository-governance.md#publication)).
- **Section registry.** `docs/_meta/sections.yaml` gives the six sections their
  labels and order, as the Doc Kitty convention expects.
- **Links.** Fifteen links from pages to files outside `docs/` are now full
  repository URLs, so they work on the site. Three of them are in ADR-0001, which is accepted: only
  the link targets changed. The Architect permitted editorial corrections that
  keep an accepted decision's meaning, and ADR-0001 now records each one.
- **Founding sources.** [Founding source records](../context/founding-sources.md)
  names the four records that carry founding intent and says how a source
  differs from ratified knowledge. The
  [inception brief](../context/inception-brief.md) and the
  [Architect's rulings of 2026-11-29](../context/architect-rulings-2026-11-29.md)
  are committed as source records.
- **Elaboration model.** The README and
  [architectural elaboration](../plans/architectural-elaboration.md) carry the
  Architect's model of design dependencies: mission definition, coordination
  semantics, execution and outcomes, responsibility allocation, assurance.
- **Attribution and alignment corrected.** Following the Architect's rulings
  (section 2), pages now attribute statements to the founding source that holds
  them, give the sources' own strength where a page had strengthened it, and
  mark wording found in no founding source as a proposal awaiting ratification.
  Review observations about design not yet done are kept in
  [elaboration inputs](../plans/elaboration-inputs.md), not treated as defects.
- **Governance aligned with the repository.** `docs-validate` is a required
  check and the 25 labels are applied; the governance page said both were
  planned.
- **Five answers from the Architect** (Q-09 to Q-13 in
  the [operator's answers](https://github.com/open-kitty/wayfinder/blob/main/docs/research/clear-deck/question-triage.md#the-operators-answers-of-29-november-2026)): other
  domains *must* be expressible; ADR-0001's count of perspectives is corrected
  editorially; pages that hold no architectural knowledge may say so; three
  sentences first recorded in a steer are ratified as intended direction; Charter
  holds restrictions on hierarchy as policy.
- **Reproducible site builds (follow-up).** `site/package-lock.json` is
  committed and the publication workflow installs with `npm ci`; `docs-validate`
  does not use the lockfile. The Architect decided that `docs-build` becomes a
  required check; it is not applied yet. What is known
  about pull requests from forks is recorded under
  [publication](../operations/repository-governance.md#publication).
