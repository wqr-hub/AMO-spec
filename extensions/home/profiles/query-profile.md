# Home Query Profile

- Status: Draft
- Proposed version: `amo.home 0.2.0`
- Schemas:
  - [query-request.schema.json](../../../schemas/extensions/home/query-request.schema.json)
  - [query-result.schema.json](../../../schemas/extensions/home/query-result.schema.json)

## 1. Purpose

Home Query defines read-only semantics for space contents, item location, and item search. A query does not create or update objects and does not retain execution permission.

## 2. Request

A request should express:

- A stable query identity.
- Query type: `SPACE_CONTENTS`, `ITEM_LOCATION`, or `ITEM_SEARCH`.
- Stable space IDs, not space names.
- `DIRECT` or `RECURSIVE` scope.
- Lifecycle, inventory, and pagination constraints.
- Observation time or object versions when applicable.

Trusted tenant, family, Actor, and authorization scope do not belong in client-asserted request fields. Implementations obtain them from authentication and policy context.

## 3. Result Sources

| Source | Meaning |
|---|---|
| `CURRENT_STATE` | Current committed object, inventory, or relation |
| `CONFIRMED_MEMORY` | Confirmed historical memory |
| `SIMILARITY_CANDIDATE` | Model or vector similarity candidate, not an exact hit |

Each result should state `EXACT`, `SIMILAR`, or `MEMORY`, with object version and observation time when available.

## 4. Completeness and Misses

Results distinguish:

- `FOUND`: matching results exist.
- `NOT_FOUND`: no result in a complete, authorized scope.
- `NOT_AUTHORIZED`: the Actor cannot determine whether the data exists.
- `NOT_SYNCED`: relevant data is not fully synchronized.
- `UNKNOWN`: the outcome cannot be determined.

A `PARTIAL` result must list reasons such as unsynchronized data, authorization filtering, stale indexes, or unresolved references. A miss outside the authorized scope must not be described as "not in the household."

## 5. Candidate Capabilities

Future registered names may cover space contents, item location, and inventory search, but inputs, outputs, authorization, and completeness semantics must be stable first. UI card IDs such as `inventory.category_summary` or `memory.list`, and natural-language regular expressions, must not become standard capability names.

## 6. Open Questions

- Is there one generic Query capability or several fine-grained capabilities?
- What consistency guarantees apply to cursors, observation snapshots, and object versions?
- How should similarity thresholds, model identity, and rebuild status be exposed?
- Does recursive space scope follow `LOCATED_IN`, and how are unresolved spaces handled?
