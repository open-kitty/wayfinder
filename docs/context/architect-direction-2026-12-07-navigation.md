---
title: Navigation review response and implementation commission
description: The direction of 2026-12-07 to implement grouped site navigation without moving documents, with answers to eight questions and the validation it requires.
doc_status: active
updated: 2026-12-07T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-28T07:56:50Z
type: Context
kind: Reference
tags: [rulings, source-record, navigation, documentation]
authors:
  - The Architect
related:
  - context/founding-sources
  - operations/repository-governance
---

# Navigation review response and implementation commission

> [!NOTE]
> **Source record.** The document "Wayfinder — Navigation review response and
> implementation commission", given by the Architect on 7 December 2026 to the
> agent session that had reviewed the site's navigation at the Architect's
> request. It was issued by an adviser and given and adopted by the
> Architect. The Architect stated that advisers' designations are not
> pertinent to Wayfinder and confirmed removing it from this record
> ([confirmation on pull request #9](https://github.com/open-kitty/wayfinder/pull/9#issuecomment-7490675457)), a departure, for this record
> only, from the 4 December rule to keep designations for provenance. The
> designation is replaced by a neutral phrase in square brackets. The text is
> otherwise unchanged, except that lines that stand alone as titles, and the
> numbered questions, are headings. It
> concerns how the site presents pages. It moves no document, changes no
> address and no status, and ratifies nothing. This page is not edited to
> track later decisions.

## Wayfinder — Navigation review response and implementation commission

Issued by: [an adviser]
Status: Implementation direction for navigation improvements
Scope: Documentation presentation and discoverability

### 1. Assessment

The navigation review is accepted.

The proposed grouping addresses a genuine usability deficiency while respecting the existing direction concerning document locations, source preservation and architectural reconciliation.

Proceed with Option A: grouped navigation without physical document relocation, as a separate change from Operation Cartography PR #8.

The handwritten sidebar is accepted as an interim realisation of the intended information architecture, not as the preferred long-term authoring mechanism.

### 2. Architectural direction

Preserve the distinction between:

* Logical organisation and classification of knowledge.
* Reader navigation and presentation.
* Physical organisation and addressing of documentation artefacts.
* Provenance, authority and lifecycle status of documented knowledge.

These concerns may influence one another, but should not be unnecessarily coupled.

The inability of the current Doc Kitty generated sidebar to express logical groups independently of directories is a toolkit capability limitation. It should not dictate Wayfinder's physical document organisation.

### 3. Answers to the outstanding questions

#### 1. Hand-maintained sidebar

Accepted, subject to automated coverage validation and documented maintenance obligations.

Prefer automatically generated folder-backed groups where they preserve the intended navigation structure and reading order.

Keep the explicit navigation configuration localised and readily replaceable.

#### 2. Shortened labels

The proposed short labels are acceptable.

Preserve original document titles, source content and semantic meaning. Sidebar labels are presentation metadata, not amendments to source records.

#### 3. Decomposition reading order

Place the 7 December domain architecture first, followed by the 29 November decomposition.

This is a navigation and reading-order decision. It does not establish that the earlier decomposition has been superseded or that the newer decomposition has been ratified.

Retain the proposed neutral labelling.

#### 4. Chronological order

Use newest-first ordering for dated Architect's direction records and changelog entries.

Retain meaningful reading order for founding sources, proposals, briefs and architectural material.

#### 5. Unpublished document locations

Preserve the existing locations of the unpublished Cartography documents as well.

Do not introduce physical sub-folders merely to accommodate navigation.

Operation Independent Lives and subsequent architectural elaboration should not incur avoidable path reconciliation work.

#### 6. Research accessibility

Include one clearly labelled external reference to the research collection on GitHub, preferably within the relevant Architecture navigation group.

Do not publish individual research documents or introduce research as a new top-level documentation section.

Preserve the distinction between architectural documentation and supporting research evidence.

#### 7. Persona-based entry points

Proceed with the proposed "Start here, by reader" section on the home page.

Keep it concise. Its purpose is to help readers identify a useful starting point, not to prescribe a mandatory reading sequence.

Prefer links to stable orientation pages and hubs where appropriate.

The four established audience personas remain the basis for these recommendations.

#### 8. Future physical relocation

Do not treat Option B as an inevitable subsequent migration.

Reconsider physical document organisation after semantic reconciliation, and only where relocation provides independent value.

If the toolkit gains suitable logical grouping capabilities, physical relocation may be unnecessary.

### 4. Implementation requirements

Implement the proposed navigation hierarchy, including:

* Orientation material before dated source records.
* Source records grouped by their established kinds.
* Explicit visibility of the three architectural views.
* Separate grouping of the two decomposition generations.
* Distinction between domain descriptions and cross-domain material.
* Clear separation of planning direction, open questions, Charter composition and supporting records.
* Exclusion of templates from the sidebar while preserving their discoverability through relevant hubs.
* Newest-first changelog navigation.
* Concise, meaningful navigation labels.

Reconcile the affected hub pages with the navigation structure.

The hubs remain useful maps for readers accessing the repository directly, independently of the generated site.

Do not duplicate substantial document content merely to support navigation.

### 5. Maintenance and validation

The navigation coverage check must account for the effective sidebar, including automatically generated groups.

Validate that:

* Every published page intended for navigation is represented exactly once.
* Explicitly excluded pages are accounted for.
* No internal navigation entry points to a missing page.
* Automatically generated groups do not introduce duplicates or unintended entries.
* External references are distinguished from published-page inventory entries.
* Navigation remains consistent with the section registry and intended top-level ordering.

The root page and intentionally excluded templates should be handled explicitly.

Avoid brittle validation based solely on textual matching against the sidebar configuration file.

Use existing toolkit facilities and validation infrastructure where practical.

Document the additional maintenance obligations in CONTRIBUTING.md.

### 6. Build and usability qualification

The proposed configuration has not yet been validated through a Wayfinder build.

Before requesting review:

1. Build the site using the deployment-equivalent configuration, including draft publication.
2. Confirm correct base-path and directory-prefix handling.
3. Inspect the rendered sidebar on desktop and mobile.
4. Verify that navigation groups expand appropriately for the current page.
5. Verify previous and next navigation, including transitions between groups.
6. Confirm that existing URLs and deep links remain functional.
7. Run the existing built-links and documentation validation checks.
8. Exercise the principal discovery journeys of all four audience personas.
9. Demonstrate that the coverage check detects an omitted page, duplicate entry and invalid internal destination.

Include representative before-and-after screenshots and report any deviations from the proposed navigation.

Distinguish successful build validation from actual navigation usability.

### 7. Relationship with Operation Cartography

Keep this change independent of PR #8.

The implementation must not introduce broken navigation entries referring to documents that have not yet landed on its target branch.

Establish an explicit integration strategy for the additional Cartography pages.

Prefer a reviewable change against the appropriate current baseline, followed by a small, explicit reconciliation when Cartography lands, rather than coupling architectural acceptance to the navigation improvement.

Coordinate the coverage check accordingly.

Do not merge or modify the architectural content of PR #8 as part of this commission.

### 8. Doc Kitty capability request

Raise a separate capability request with the Doc Kitty maintainers.

Describe the underlying need:

Documentation navigation should support logical grouping and ordering independently of physical directory structure.

Include Wayfinder as a concrete motivating example.

Desired capabilities include:

* Named logical navigation groups.
* Nested groups where appropriate.
* Explicit ordering of groups and pages.
* Support for mixing individually listed pages and automatically populated groups.
* Independent navigation labels and document titles.
* Coverage and consistency validation.
* Preservation of existing generated-sidebar behaviour for consumers who do not use logical grouping.

A page-level grouping field or section-registry grouping configuration may be investigated as candidate realisations.

Do not prescribe either mechanism as the required solution.

The capability request is not a commission to implement toolkit changes. Its design and prioritisation belong to the Doc Kitty maintainers.

### 9. Boundaries

This commission does not authorise:

* Moving or renaming existing documentation files.
* Changing published URLs.
* Editing verbatim source records.
* Ratifying or superseding architectural descriptions.
* Publishing research material.
* Modifying architectural status metadata.
* Implementing changes in Doc Kitty itself.
* Merging the resulting pull request without the applicable review.

Deliver the navigation improvement as a separate pull request, with validation evidence and a reference to the Doc Kitty capability request.

Proceed.
