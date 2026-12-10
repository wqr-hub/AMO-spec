# Home Query Profile

- Status: Draft
- Proposed version: `amo.home 0.2.0`
- Schemas:
  - [query-request.schema.json](../../../schemas/extensions/home/query-request.schema.json)
  - [query-result.schema.json](../../../schemas/extensions/home/query-result.schema.json)

## 1. Purpose

Home Query defines read-only semantics for space contents, item location, item search, and observation-backed location questions. A query does not create, update, or delete objects; it does not advance object versions and does not retain execution permission.

## 2. Request

A request should express:

- A stable query identity.
- Query type: `SPACE_CONTENTS`, `ITEM_LOCATION`, or `ITEM_SEARCH`.
- Stable family and space object IDs, not names or database row IDs.
- `DIRECT` or `RECURSIVE` space scope.
- Lifecycle, quantity, space-kind, observed-space, and location-status filters.
- An observation cutoff when a historical view is requested.
- Pagination and optional observation-history limits.

Trusted tenant, family, Actor, and authorization scope do not belong in client-asserted request fields. Implementations obtain them from authentication and policy context.

The current filters include:

- `space_kind`: `ROOM`, `FURNITURE`, `CONTAINER`, or `ZONE`.
- `observed_space_object_id`: filter by stable observed space.
- `location_status`: `CONSISTENT`, `POSSIBLE_MOVED`, `CONFLICTING`, `UNVERIFIED`, or `UNKNOWN`.
- `include_observation_history` and `observation_history_limit`.

## 3. Result Sources

| Source | Meaning |
|---|---|
| `CURRENT_STATE` | Current committed object, inventory, or declared relation |
| `OBSERVATION` | A historical Observation record, not current state |
| `CONFIRMED_MEMORY` | Confirmed historical memory |
| `SIMILARITY_CANDIDATE` | Model or vector similarity candidate, not an exact hit |

Each result states one match kind:

- `CURRENT_STATE` uses `EXACT`.
- `OBSERVATION` uses `OBSERVED`.
- `CONFIRMED_MEMORY` uses `MEMORY`.
- `SIMILARITY_CANDIDATE` uses `SIMILAR`.

An observation result should include its stable `observation_id`, observed space, observation time, source, confidence when available, and `location_status`. It may include an `observations` history. It must not be presented as current state merely because it is the latest observation.

## 4. Declared and Observed Location

Query results may expose both:

- `declared_space_object_id`: the committed `amo.core:LOCATED_IN` target.
- `latest_observed_space_object_id`: the latest usable Observation target.

`last_verified_at` refers to the latest manual or trusted-device verification, not an arbitrary model detection. It is evidence metadata, not an object state version.

Derived `location_status` values are query interpretations:

- `CONSISTENT`: declared and latest observed spaces match.
- `POSSIBLE_MOVED`: the latest observation supports another space but the declared relation remains authoritative.
- `CONFLICTING`: usable evidence points to multiple observed spaces.
- `UNVERIFIED`: no usable observation exists.
- `UNKNOWN`: a required declared or observed location is missing.

These values are not Core object lifecycle statuses and must not be written into `state.status` or `state.values` by a query.

`NOT_VISIBLE` in an Observation does not establish absence, zero quantity, or a moved item. A query may return `UNOBSERVED` coverage when the current scope is not covered; it must not return a complete `NOT_FOUND` for an unauthorized, unsynchronized, or unobserved scope.

Inventory reads should use a server-side read scope for family, visibility, lifecycle, and quantity policy. The Draft scope can include or exclude zero inventory. `EXCLUDE_ZERO` is an application/query policy, not proof that an item is absent. "Not visible" and "zero quantity" remain distinct outcomes.

Schema: [`inventory-read-scope.schema.json`](../../../schemas/extensions/home/inventory-read-scope.schema.json)

## 5. Completeness and Misses

Results distinguish:

- `FOUND`: matching results exist.
- `NOT_FOUND`: no result in a complete, authorized scope.
- `NOT_AUTHORIZED`: the Actor cannot determine whether the data exists.
- `NOT_SYNCED`: relevant data is not fully synchronized.
- `UNKNOWN`: the outcome cannot be determined.

`COMPLETE` means the implementation established the declared scope and authorization boundary. `PARTIAL` must list reasons such as `NOT_SYNCED`, `AUTHORIZATION_FILTERED`, `STALE_INDEX`, `UNOBSERVED`, or `UNRESOLVED_REFERENCES`.

An empty result with partial coverage must not be described as "not in the household."

## 6. Candidate Capabilities

Future registered names may cover space contents, item location, observation history, and inventory search, but inputs, outputs, authorization, and completeness semantics must be stable first. UI card IDs such as `inventory.category_summary` or `memory.list`, and natural-language regular expressions, must not become standard capability names.

## 7. Open Questions

- Is there one generic Query capability or several fine-grained capabilities?
- What consistency guarantees apply to cursors, observation snapshots, and object versions?
- How should similarity thresholds, model identity, and rebuild status be exposed?
- Does recursive space scope follow `LOCATED_IN`, and how are unresolved spaces handled?
- Should inventory read scope be returned in result metadata or remain an internal execution record?
