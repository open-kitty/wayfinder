# Doctrine

Machine-readable doctrine held in Wayfinder, in the kinds of Charter's packs
contract. Each directory has pages under `docs/` that state the same thing for
a reader.

| Directory | Pages | Status |
|---|---|---|
| `kitty-variation/` | [docs/architecture/kitty-variation/](../docs/architecture/kitty-variation/README.md) | Proposed (open-kitty/wayfinder#132): not approved |

These files carry no approval of their own. They have the standing of the pages
that state them ([ADR-0001](../docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
A change to a file changes its page in the same pull request.

The `kitty-variation/` files were taken from open-kitty/doc-kitty
`doctrine/kitty-variation/` at `802de40`, without its generator header. Wayfinder
packages no pack: it has no `pack.yaml` or manifest.
