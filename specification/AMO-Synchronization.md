# AMO Synchronization Specification

- Status: Not specified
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
