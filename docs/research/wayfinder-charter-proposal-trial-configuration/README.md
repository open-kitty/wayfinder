---
okf_version: "0.2"
title: The agent-proposed Wayfinder charter configuration
description: The exact Spec Kitty charter configuration an agent proposed for Wayfinder on 3 December 2026, kept as research evidence with its provenance and checksums.
doc_status: draft
updated: 2026-12-04T00:00:00Z
type: Context
kind: Reference
tags: [research, charter, configuration, historical-evidence]
related:
  - research
  - context/architect-direction-2026-12-03-charter-proposal
  - context/architect-interview-2026-12-04-wayfinder-charter
---

# The agent-proposed Wayfinder charter configuration

> [!WARNING]
> **Research evidence. Not configuration, not guidance, not adopted.** These
> are the exact files an agent composed as a Spec Kitty charter for Wayfinder
> during the [charter proposal trial](../wayfinder-charter-proposal-trial.md).
> No interview took place, and no human, the Architect included, decided any of
> their choices. The Architect stated on 3 December 2026 that the proposed
> charter "has not been adopted"
> ([direction](../../context/architect-direction-2026-12-03-charter-proposal.md)).
> They are kept here, outside any path the tooling reads, so that they cannot
> become operational. "Draft" means unapproved.

## Why they are kept here

On 4 December 2026 the Architect chose to keep the exact proposed
configuration as research evidence, outside any operational configuration
path, and to remove the operational `.kittify/` configuration from pull
request [#7](https://github.com/open-kitty/wayfinder/pull/7)
([answer 3](../../context/architect-interview-2026-12-04-wayfinder-charter.md)). In the
Architect's words: "We are not deferring adoption of these particular files;
we are establishing our intended ways of working independently of their
technical representation."

## The files

Each file is byte-identical to the file proposed at the original path. The
exceptions are `charter.md`, kept as `charter.md.txt` so that the documentation
checks do not read it as a page, and `config.yaml`, kept as `config.yaml.txt` so
that tooling does not pick it up as live configuration. Their content is
unchanged. The relative links in `charter.md.txt` point to the original
location, so they do not resolve here.

| File here | Original path in pull request #7 | SHA-256 |
|---|---|---|
| `charter.yaml` | `.kittify/charter/charter.yaml` | `c41763cf90cb2e5521d13b099a61463e48dd0ef2b367d9da6c9777b2d37418f3` |
| `activation.yaml` | `.kittify/charter/activation.yaml` | `f5c7e57efec9b93121c7dee992e0870079dac8a591e26bfb31d36e6c961c5a9e` |
| `interview/answers.yaml` | `.kittify/charter/interview/answers.yaml` | `a95f1d023b35f0c3cd90b98702ccc1327c855d9f86c387eb1d198167e9ddbedc` |
| `config.yaml.txt` | `.kittify/config.yaml` | `7166fcda6268d132d4f9dc7eb49a0430c82118616c1d76eee6e55489eeae692a` |
| `charter.md.txt` | `.kittify/charter/charter.md` | `c240de40f553bdb87dac90558fa1afcad3af109652eb66797e56ffdbf97f2879` |
| `gitignore-additions.diff` | The proposed addition to `.gitignore` (two folders of Spec Kitty machine-local logs) | `5686cc8e40975311fcb1a7936191a8ad4189e1a1c472af380768f3cb7d240095` |

`interview/answers.yaml` holds answers the agent synthesised from Wayfinder's
records. They are not interview answers given by a human.

## Provenance

| Item | Value |
|---|---|
| Composed by | An agent session, 3 December 2026, under a dispatched brief; revised after three in-session reviews and a three-lens content review |
| Proposed at | Wayfinder pull request #7, branch `proposal/spec-kitty-charter`, commit `aed625d` ("Propose a Spec Kitty charter for Wayfinder, not adopted"), as it stood at `75d648a` |
| Tool | Spec Kitty CLI 4.0.0rc9, installed from source at `open-kitty/spec-kitty@538f41c` (`uv sync --frozen --all-extras`, `uv tool install -e .`, `make sync-packs`). The Architect describes this legacy CLI as incompatible with the packs aligned with the Charter service. |
| Packs resolved | `open-kitty/open-packs@a79c363` (`packs/built-in`, the pin in the CLI's `packs/built-in.source.yaml`) |
| Packs surveyed, not resolved | `open-kitty/open-packs@1c8959f` and `@88c38e6` |
| Commands | `/spec-kitty.charter`; `charter interview --defaults --narrow-activation`, with the synthesised answers then written in place of the defaults; `charter generate --from-interview`; `charter activate … --only` and `charter deactivate` per artifact; hand edits to `charter.yaml` `governance`, `config.yaml` and `charter.md` |
| Charter service | Not run |

How the configuration was composed, what it reused, what was missing and what
friction the tooling showed are recorded in
[the trial](../wayfinder-charter-proposal-trial.md).
