# AMO Synchronization Specification

- Status: Draft
- Related Core: §5.6, §6.4, §11, §27.4
- Related RFC: [RFC-0006](../proposals/RFC-0006-synchronization.md)

## 1. Current Status

AMO Core V0.2.0 does not mandate CRDTs, operation logs, vector clocks, or any synchronization algorithm. `state.version` expresses object state revision but does not define cross-device ordering, merge, or conflict resolution.

## 2. Information to Preserve

- Stable object and relation identity.
- Deletion tombstones and reasons.
- Object state version.
- Stable Event identity, time, Actor, and correlation.
- Unknown fields and extensions with original semantics.
- Direction and properties of unresolved relations.
- Conflict source, resolution result, and audit record.

## 3. Future Specification Questions

- Conflict granularity for one object, relation graphs, Policy, and extension payloads.
- Causal order, concurrent detection, and device clock skew.
- Deletion, restoration, identity merge, and relation reconnection.
- Idempotent import, duplicate Events, and partial recovery.
- Synchronization of encrypted data and permission-revocation propagation.
- Authorization semantics for offline changes when Policy versions change.

## 4. Temporary Implementation Boundary

Existing synchronization architecture may remain until this specification is finalized, but implementations must document conflict resolution and recovery semantics. A larger object version does not imply that the entire relation graph or all extension data is newer.

Cross-device transfer still follows data ownership, export authorization, and Package security boundaries. The repository does not yet provide a synchronization test suite.

## 5. Observation Synchronization Boundary

Observation records are independent evidence facts, not object State or vector index entries. A synchronization implementation should preserve:

- A stable `observation_id` scoped to a family or equivalent tenant boundary.
- A source-event or correlation reference when the source is an event.
- The observation's subject object IDs, context space, observed space, source, type, time, and record time.
- The distinction between a local retry state and a valid synchronized fact.
- Unknown fields and extensions without treating them as executable instructions.
- Device identity and authorization from a trusted boundary, not a client-asserted family or device identifier.

Idempotency rules should be explicit. Repeating the same observation identifier and semantic payload must not create duplicate facts. Reusing an identifier with a different payload must be reported as a conflict. A retry after a temporary failure may use a durable queue, but a vector-index failure must not delete or invalidate the observation fact.

Syncing an observation does not advance an object's `state.version`; a later explicit inventory or location change does. A `NOT_VISIBLE` observation cannot be converted into deletion, absence, or zero quantity by synchronization.

Private observations and attachments must be filtered or encrypted according to the applicable policy. Sharing withdrawal must stop shared distribution and attachment/index access without converting a record-level withdrawal into business-object deletion. Full recovery must state a consistent observation cutoff and distinguish incomplete history from authoritative absence.

## 6. Field-Level Conflict Records

Implementations MAY expose structured field-level conflict records without making one merge algorithm mandatory. A conflict record identifies the target object, relation, or record; the field path; the conflicting candidates; their source identities and versions; and the resolution status.

Schema: [`schemas/core/sync-conflict.schema.json`](../schemas/core/sync-conflict.schema.json)

Conflict records should preserve:

- `conflict_id` and target identity.
- `field_path` and conflict type.
- Base version when available.
- Candidate source, version, observation time, value, and tombstone status.
- Resolution status, strategy, chosen source, reason, and resolution time.

`UNRESOLVED` and `DEFERRED` are valid outcomes. A synchronization engine must not silently choose a local value when the declared strategy requires user confirmation. Delta merge, last-write-wins, tombstone precedence, and evidence-set union are application strategies, not universal Core rules.

## 7. Stable Identity, Tombstones, and Recovery

- Business objects and relations use stable Core IDs. Negative temporary IDs, database row numbers, and local primary keys do not participate in server identity.
- Deletion tombstones are separate from privacy withdrawal, sharing-access withdrawal, and business archival.
- A stale replica must not restore a deleted or withdrawn state.
- Incremental cursor expiry does not imply entity deletion; the receiver must request a snapshot or explicitly report incompleteness.
- A full snapshot declares a cutoff and preserves unresolved references and unknown fields.
- Field-level conflict results, retry state, vector indexing, and audit Events remain distinct from the authoritative object state.
