# RFC-0001: Object Identity

- Status: Draft
- Priority: P0
- Related clauses: Core §5, §18, §21

## Problem

AMO needs stable, globally distinguishable, migratable object identity while accommodating historical IDs. Database row numbers, name matching, or forced new prefixes can break references and continuity.

## Current Proposal

- `object_id` is unique within its identity space and remains stable through updates and moves.
- The recommended form is `amo:<namespace>:<identifier>`, using UUIDv7, ULID, or another collision-resistant identifier.
- Historical stable IDs do not need a new prefix.
- Identity merge preserves old IDs, external IDs, relations, Events, and Evidence provenance.
- Deletion preserves a tombstone or equivalent marker.
- AI similarity must not overwrite confirmed identity without policy permission.
- Display names are not identities. Imported same-name objects retain distinct IDs.

## Open Questions

- Is a global namespace registry required?
- How is the relevant identity space and cross-tenant conflict defined?
- Which ID becomes primary after merge, and how are old IDs represented as aliases?
- How do minimum tombstone fields, retention periods, and privacy erasure interact?

## Acceptance

- Migration preserves `object_id` across databases.
- Old-to-new ID mappings, reference rewrites, and data loss are auditable.
- Unknown external IDs and nested identity metadata round-trip.
- Same-name spaces coexist, and deleting then recreating one produces a new ID.
