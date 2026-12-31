# Agents

Wayfinder is an architectural knowledge repository on the Doc Kitty convention.

- Start at [docs/README.md](docs/README.md).
- On entering new work, use Open Packs' foundation procedure
  [`orient-on-entering-work`](https://github.com/open-kitty/open-packs/blob/71814e0f1eb17c7c8dcbc2da14cd74ab1759f125/packs/foundation/procedures/orient-on-entering-work.procedure.yaml)
  in proportion to the risk of the work; it is available guidance, not a gate.
  Without web access, read it in a clone of open-kitty/open-packs at `71814e0`,
  under `packs/foundation/procedures/`.
- When you put a decision to the Operator or the Architect, see the escalation step of Open Packs' foundation tactic [`autonomous-operation-protocol`](https://github.com/open-kitty/open-packs/blob/9e754b158e816c3f21d59826dfa74ecc48af4667/packs/foundation/tactics/autonomous-operation-protocol.tactic.yaml); available guidance, not a gate.
- Where a Charter service is available, look there for an agent profile and guidance
  that fit the task. This repository has no activation of its own, so what you
  find is reference, not a rule. No Mission or Op is needed to read it.
- `spec-kitty` ships no Mission Type since 4.0.0rc10 and is not connected to Charter
  here. To run a Mission, first add a type, as the
  [upgrade guide](https://open-kitty.github.io/spec-kitty/guides/how-to/installation/upgrade-to-4-0/) describes.
- Work by the [ways of working](docs/operations/ways-of-working.md): who
  decides what, proposing and merging changes, evidence, decisions, challenge,
  language, writing, traceability and attribution.
- Read [CONTRIBUTING.md](CONTRIBUTING.md) for the mechanics of proposing changes.
- Never mark a page `active` or an ADR `Accepted`, and never add an approval
  stamp, on your own initiative: approval belongs to the Architect
  ([ADR-0001](docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
  You may record an approval only on the Architect's explicit instruction, and
  the record must say where that instruction was given.
- Apply the engineering directive
  Purpose before proxy, Charter's
  [`DIRECTIVE_056`](https://github.com/open-kitty/open-packs/blob/f3349a75a4c345549d981d55514cd5baa2a82f6c/packs/foundation/directives/056-purpose-before-proxy.directive.yaml):
  practices serve their benefits, and observable adherence is not a
  substitute for them. Where other guidance conflicts with it, it prevails
  ([repository governance](docs/operations/repository-governance.md#engineering-directive);
  [source record](docs/context/architect-direction-2026-12-08-purpose-before-proxy.md)).
- Evidence from other repositories is cited by path and commit, and marked as
  evidence; it is never intended architecture.

The last three points summarise applicable governance (ADR-0001, the ways of
working and the Architect's direction of 2026-12-08). They are not independent
sources of authority.
