# amo.home Profiles Proposal

- Status: Draft
- Target extension version: `amo.home 0.2.0` (proposed, not released)
- Related RFC: [RFC-0008](../../../proposals/RFC-0008-home-0.2-profiles.md)

Home Profiles express optional household capabilities while preserving the existing `amo.home 0.1.0` family, space, item, inventory, location, and write-Action contract.

## Profiles

| Profile | Document | Draft Schemas | Purpose |
|---|---|---|---|
| Memory | [memory-profile.md](memory-profile.md) | `schemas/extensions/home/memory.schema.json` | Household memory classification, confirmation, withdrawal, and scope |
| Query | [query-profile.md](query-profile.md) | `schemas/extensions/home/query-request.schema.json`, `query-result.schema.json` | Read-only space contents, item location, and source distinction |
| Observation | [observation-profile.md](observation-profile.md) | `schemas/extensions/home/observation.schema.json` | Image Asset/Region item observation |

## Support Model

- Profiles are optional capabilities. Not every household application needs chat, image recognition, or vector search.
- Implementations declare supported Profiles and subsets instead of claiming complete `amo.home 0.2.0` support.
- An older `0.1.0` Reader may preserve unknown Profile fields but must not execute unknown Actions or treat Profile data as authoritative inventory.
- Profile versions are separate from Core, object `schema_version`, application Package, and implementation versions.
- Draft Profile capability names do not enter the formal registry until inputs, outputs, and authorization rules stabilize.

## Core Boundaries

- Memory is not inventory, and location memory is not a live `LOCATED_IN` relation.
- A query is not a write. Results distinguish current state, confirmed memory, and similarity candidates.
- Sharing revocation is not entity deletion. Tombstones and access withdrawal are distinct.
- Names are not identity. Same-name spaces must not be merged by name.
- Record references preserve stable IDs, direction, provenance, and unresolved status.
