---
title: "Operation Rosetta: common brief for every researcher"
description: Historical record - the common brief every Operation Rosetta researcher followed - sources, authority order, evidence tags, constraints and output format.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, operation-rosetta, historical-evidence]
sidebar:
  order: 12
  label: "Common brief for researchers"
related:
  - research/operation-rosetta
---

> [!WARNING]
> **Historical research evidence. Not guidance and not architecture.** The brief the coordinating session gave to every researcher. Paths in it are those of the research machine.
> Kept as written; it is not revised to follow later decisions. Read the
> [evidence limitations](./README.md#evidence-limitations) first. "Draft" above
> means unapproved; the record itself is not edited.
> On the Architect's instruction of 7 December 2026 ([pull request
> #8](https://github.com/open-kitty/wayfinder/pull/8#issuecomment-7492597079)),
> advisers' designations are replaced by neutral phrases in square brackets.

# Operation Rosetta: common brief for every researcher

You are one researcher in a bounded, READ-ONLY architectural reconnaissance of the Charter ecosystem, commissioned by the Architect of Spec Kitty to inform the design of Spec Kitty 5.0. Your report will be scrutinised by an external reviewer ("[the adviser]"). It is research evidence, not architecture and not a remediation plan.

## Sources (pinned, read-only worktrees; cite as repo@short-sha path:line)

| Repo | Path | Revision |
|---|---|---|
| open-kitty/spec-kitty-charter (Charter service: Java service, contracts, design docs) | <rosetta-workdir>/src/spec-kitty-charter | acb4b140b |
| open-kitty/open-packs (pack sources: built-in, internal) | <rosetta-workdir>/src/spec-kitty-open-packs | f608be11b |
| spec-kitty/spec-kitty-pack-composer | <rosetta-workdir>/src/spec-kitty-pack-composer | d40a8bac2 |
| open-kitty/wayfinder (intended architecture knowledge base) | <rosetta-workdir>/src/wayfinder | 0c1b32965 |
| open-kitty/spec-kitty (Core CLI; consumer; holds Python charter in src/charter) | <rosetta-workdir>/src/spec-kitty | 5b8f2318c |
| open-kitty/spec-kitty-events (consumer contracts only where needed) | <rosetta-workdir>/src/spec-kitty-events | 1774473df |
| sddevelopment-be/quickstart_agent-augmented-development (historical origins) | <rosetta-workdir>/src/quickstart | 141d273c7 |

Core fetched packs may be absent in the core worktree; read pack content from open-packs.

## Authority order (Architect's Amendment 1)

- The **Charter service's design documents** (spec-kitty-charter: docs/, ADRs, architecture, context, glossary) are the Architect's latest conceptual vision. Treat them as the PRIMARY source of intended Charter semantics, subject to each document's own decision status (proposed / accepted / superseded). Always state that status.
- Historical Core documents and the original "doctrine" stack (quickstart repo, core docs) give provenance and context. They must NOT silently override the newer Charter model.
- "Doctrine" is historical terminology, not a current domain concept. Use established Charter terminology (Charter, Charter Pack, Charter Reference Graph, etc. as the charter repo defines them). Where code still says "doctrine"/"DRG", report the name as found and note it is legacy naming.
- Do not treat an implementation limitation as evidence against the intended conceptual model.
- Conflicting documents are evidence of ambiguity. Report both; do not pick a winner.

## Evidence discipline: tag EVERY substantive finding with exactly one of

- [INTENT] documented conceptual intent (design doc, not a decision record)
- [DECISION] accepted architectural decision (ADR with accepted status; say which)
- [CONTRACT] contractual guarantee (published schema, OpenAPI, contract bundle, conformance fixture)
- [IMPL] observed implementation behaviour of the Charter service or the Python charter (say which)
- [CONSUMER] consumer behaviour (Core CLI, pack composer, events)
- [INFERENCE] your own inference
- [UNCERTAIN] unresolved uncertainty

and where relevant classify a discrepancy as between: intended conceptual semantics / published contracts and schemas / service implementation / consumer implementation / historical decisions.

Give precise references (repo@sha path:line or section heading). Give a reproducible probe (exact command) where practical. Never state as fact something you did not read or run; say "not verified".

## Constraints

- Do NOT edit, commit, push, open issues or PRs in any repository. Do not modify files under <rosetta-workdir>/src. Isolated experiments go ONLY under a new directory you create inside <rosetta-workdir>/probe/.
- Do not propose remediation backlogs, new architectural decisions, or designs for future subsystems. You may state questions that need the Architect's judgement.
- Do not run whole test suites. Small targeted commands only. The `spec-kitty` CLI (4.0.0rc9) is installed; the Java service is probably not runnable here, do not spend long trying.
- Bounded effort: prioritise by architectural significance, not volume. Start from the charter repo's docs index (docs/README.md, docs/adr, docs/architecture, docs/context, docs/glossary, contracts/) before code.

## Output

Write your report to the file named in your assignment (Markdown, plain language, at most about 450 lines). Structure:

1. Scope and revisions inspected (which files you actually read)
2. Findings, ordered by architectural significance, each tagged and referenced. Use tables where they compare things.
3. Discrepancies (intent vs contract vs service vs consumer vs history)
4. Limitations and ambiguities
5. Evidence relevant to Wayfinder design sessions
6. Questions requiring Architect judgement
7. Not verified / could not inspect

Then return to the coordinator a summary of at most 25 lines: the 5 most significant findings with tags, the main discrepancies, and what you could not verify.
