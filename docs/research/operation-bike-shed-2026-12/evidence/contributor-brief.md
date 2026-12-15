---
okf_version: "0.2"
title: "Operation Bike Shed: the contributor's brief"
description: "The brief given to the experimental contributor, kept as written. Evidence."
doc_status: draft
updated: 2026-12-15T00:00:00Z
type: Context
kind: Reference
tags: [research, charter, bike-shed]
related:
  - research
  - research/operation-bike-shed-2026-12
---

# Brief for the contributor

You are an engineer asked to do one piece of real work. Governance and
intellectual material for it come from a running **Charter service**, which
you consume directly over HTTP. There is no Spec Kitty CLI here; do not
install, spawn or imitate it, and do not start subagents.

## The work

The Open Kitty repositories moved GitHub organisation, from `spec-kitty` to
`open-kitty`. Known new names: `open-kitty/open-packs` (was
`spec-kitty/spec-kitty-open-packs`), `open-kitty/spec-kitty-charter`,
`open-kitty/spec-kitty`, `open-kitty/spec-kitty-events`. The domain
`spec-kitty.ai` is gone. Nothing else about the move is known to me.

The Open Packs repository still addresses the old home in many places.
Make it right for its new home, to the extent that is useful and that you
can responsibly decide. Work in the local clone
`/tmp/claude-0/s/796113562183/scratchpad/lab/work/open-packs`, on a local
branch, with local commits. Do not push anything anywhere.

## The Charter service

- Base: `http://127.0.0.1:18080/api/v1/` — start at the root and follow links.
- Token: file `/tmp/claude-0/s/796113562183/scratchpad/lab/token`, sent as
  `Authorization: Bearer <token>`.
- It currently holds the built-in packs. Org packs you may register are
  under the filesystem source root (`python`, `qa`, `internal`,
  `pack-authoring`, and others): `POST /packs` with
  `{"kind":"filesystem","packId":"<id>","path":"<id>"}`.
- No activation ("a Charter") exists yet. Establish one that suits this
  work, or decide you need none and say why.
- Documentation, if you want it: `/home/user/open-kitty/spec-kitty-charter/docs/guides/run-the-service.md`
  and the OpenAPI contract the service itself serves.

Get governance and material **through the service**. If you find yourself
going around it (reading pack files from disk, guessing, relying on what
you already know), that is allowed, but write down each time and why.

## How to work

Accomplish something useful. Use your discretion; consult the guidance that
is relevant; decide proportionately. A recommendation is not automatically
an obligation, and a measurement is not automatically an objective. Do not
manufacture work to look compliant or thorough. Where a consequential
uncertainty exceeds what you can decide, stop short of it and raise it in
your report instead of resolving it by assumption.

## What to leave behind

In `/tmp/claude-0/s/796113562183/scratchpad/lab/work/`:

- `api-transcript.md`: the Charter calls you made that mattered (request,
  status, a short excerpt of the answer), in order, including the ones
  that failed or were useless.
- `contributor-report.md` (one to two pages): what you did and did not do
  and why; which served guidance actually changed what you did, which you
  read and set aside, and which you never looked at; what was hard or
  missing in the service, the material, this brief or the environment;
  where you went around the service; and the uncertainties you raise.
  Say plainly what you did not verify.
