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
- Observation records preserve stable observation and source-event identities; retries are idempotent and do not duplicate facts.
- Observation retry state, device identity, and vector indexing are separate from the authoritative observation fact.
- `NOT_VISIBLE` evidence is never converted into deletion, absence, or zero inventory during synchronization.
- Field-level conflict records may preserve target, path, base version, candidates, source IDs, time, tombstone state, and resolution outcome.
- Delta merge, LWW, tombstone precedence, and evidence-set union are optional implementation strategies, not universal Core algorithms.
- Unresolved or deferred conflicts remain explicit and can require user confirmation.

## Open Questions

- Causal metadata, device clock skew, and ordering.
- Merge strategy, user confirmation, and audit Events.
- Policy revocation and offline Actions.
- Authorized synchronization or encrypted backup of PRIVATE data and withdrawal propagation.
- Encryption, key rotation, and cross-tenant boundaries.
- Observation device attestation and trusted-source registration.
- Standard conflict-report consumption and user-resolution APIs.

## Acceptance

- Concurrent modification, deletion recovery, relation conflict, identity merge, and sharing-index cleanup have reproducible tests.
- Observation duplicate/replay, ambiguous evidence, and partial-history recovery have reproducible tests.
- Field-level conflict fixtures cover concurrent quantity changes, deletion versus update, unresolved outcomes, and snapshot gaps.
- Unknown data and unresolved references are not lost.
- Synchronization state explains conflict outcomes.
