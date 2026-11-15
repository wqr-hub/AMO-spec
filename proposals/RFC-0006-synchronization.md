# RFC-0006: Synchronization

- Status: Draft
- Priority: P1
- Related clauses: Core §5.6, §6.4, §11, §27.4

## Problem

Multi-device and cross-application synchronization needs causal ordering, conflict resolution, deletion propagation, and recovery. Object version alone cannot express concurrent changes to relation graphs or extension data.

## Current Proposal

- Preserve stable object, relation, Event, and tombstone identities.
- Define conflict granularity for object state, relations, and extensions.
- Deletion and identity merge propagate and cannot be silently restored by stale replicas.
- Unknown extensions and unresolved references preserve direction, properties, and provenance.
- Synchronization does not mandate a specific CRDT.
- Object version is separate from transport cursor/sequence. Expired increments do not mean entity deletion.
- Tombstone, privacy withdrawal, sharing-access withdrawal, and business archival are separate states.
- Full recovery declares a consistent cutoff, and sharing withdrawal cleans shared indexes and attachment access without deleting valid private copies.

## Open Questions

- Causal metadata, device clock skew, and ordering.
- Merge strategy, user confirmation, and audit Events.
- Policy revocation and offline Actions.
- Authorized synchronization or encrypted backup of PRIVATE data and withdrawal propagation.
- Encryption, key rotation, and cross-tenant boundaries.

## Acceptance

- Concurrent modification, deletion recovery, relation conflict, identity merge, and sharing-index cleanup have reproducible tests.
- Unknown data and unresolved references are not lost.
- Synchronization state explains conflict outcomes.
