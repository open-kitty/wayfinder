---
okf_version: "0.2"
title: "Operation Loose Ends: the preserved spec-kitty-tracker 0.5.2 artefact"
description: "Provenance, digests, licence and location of the spec-kitty-tracker 0.5.2 package, kept as historical reference material. Evidence."
doc_status: draft
updated: 2026-12-17T00:00:00Z
type: Context
kind: Reference
tags: [research, tracker, provenance, loose-ends]
related:
  - research
  - research/operation-loose-ends-2026-12
  - research/operation-loose-ends-2026-12/inventory
---

# The preserved spec-kitty-tracker 0.5.2 artefact

*Research evidence, 17 December 2026. Historical reference material, not
a maintained fork and not a dependency.*

## Why it is recorded

Core depends on `spec-kitty-tracker>=0.5.2,<0.6` from PyPI
(`pyproject.toml:81` at Core [`7e57587`][core]). The package's source
repository could not be reached, and the organisation that owns the PyPI
projects is shutting down (Core issue #8285). If PyPI stops serving the
files, the release is the only copy of the design described in the
[inventory](./inventory.md).

## The files

| File | Bytes | sha256 | Uploaded to PyPI |
|---|---|---|---|
| `spec_kitty_tracker-0.5.2-py3-none-any.whl` | 84,955 | `f614967c214cc29b5664572d7bbbee44706ceff22b8106cfa462f3bb84fcc39f` | 2026-09-01T10:00:39Z |
| `spec_kitty_tracker-0.5.2.tar.gz` | 134,006 | `192f56a9247f0e4ea90002a6d9ef25f5c47efa54989c33766c1aca8966eaa1f8` | 2026-09-01T10:00:41Z |

Both were retrieved from PyPI on 17 December 2026. Their digests were
computed after download and match the digests PyPI publishes. PyPI URLs:

- `https://files.pythonhosted.org/packages/5b/ac/69f37ae99cacb50cb4a6e76386fb83704cc3657f2a949630bf626a96dd1d/spec_kitty_tracker-0.5.2-py3-none-any.whl`
- `https://files.pythonhosted.org/packages/cb/8a/60677d184ffc0817c818e369c7a37a62063f5372d3370ad25208a666822e/spec_kitty_tracker-0.5.2.tar.gz`

**Where they are kept.** In this repository, in the
`artefact/` folder beside this page, with the package's
MIT `LICENSE` (identical in the wheel and the sdist; sha256
`0264a536db464c9cb6342630fd795a76012ef6c3a6663d69211319e2da9e2f5b`).
This follows the Captain's decision of 17 December 2026, relayed by the
Custodian Lab dispatcher: keep both files as research material, not on
the documentation site. The whole research collection is excluded from
the site (`exclude: ['research']` in `site/astro.config.mjs`), so neither
the files nor this page is published there. They are kept as received,
for reference; this is not a maintained fork, and nothing depends on
these copies.

To check a copy, run `sha256sum` in the folder and compare with the
table.

## Provenance

**Evidence (PyPI metadata).**

- Author "Spec Kitty Contributors"; licence MIT; requires Python 3.11 or
  later and `httpx>=0.27.0,<1.0.0`.
- Homepage `https://github.com/Priivacy-ai/spec-kitty-tracker`, which no
  longer resolves for this operation.
- Releases: 0.1.0 (2026-03-04), 0.2.0, 0.3.0, 0.4.1, 0.4.2, 0.4.3
  (2026-04-27), 0.5.2 (2026-09-01). No 0.4.0, 0.5.0 or 0.5.1 on PyPI.
- No VCS metadata in either file. The sdist adds a README and 47 test
  files; its README links to architecture and contract documents that
  are not in the sdist.

**Evidence (contents).** The 0.5.x line carries markers of the TRK-M1
programme (TRK-M1-01 to -08) and of an adversarial review hand-back
([history](./history-and-uncertainties.md#relationship-to-the-retired-agent-programme)).

**Licence.** MIT. The copyright line, exactly as in `LICENSE:3`:

> Copyright (c) 2026 Spec Kitty Contributors

The MIT licence permits keeping and redistributing the files with that
notice.

## How it was read

Into a fresh, empty directory; extracted with `unzip` and `tar`; read
with an isolated interpreter (`python3 -I`). Never installed, imported or
run.

[core]: https://github.com/open-kitty/spec-kitty/tree/7e5758778cf831b7a218c6a55375a527bf4a8a65
