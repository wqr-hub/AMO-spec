# V0.2.1 Preview Implementation Baseline

Revision identifier: `0.2.1-preview-baseline-2026-12-10`.

This document supplements the Core clauses using the same MUST/SHOULD/MAY semantics. It does not require refactoring application databases and does not define a transport protocol or archive format.

## 1. Structure and Versions

- Core required fields follow §4.2 and Appendix A. Every complete object example MUST satisfy that list.
- `amo_version` is the Core version and `schema_version` is the object schema version. Home objects currently use `0.1.0`, which must not be confused with legacy application schema `1.1` or Package `2.0`.
- Known `amo.home` data MUST satisfy the extension schema. Other extensions are preserved as data; unknown extensions must not be executed or cause rejection of the whole Core object.
- Versions use non-negative integer `MAJOR.MINOR.PATCH` values. Leading zeros, wildcards, and pre-release labels are not accepted. Extension compatibility uses an inclusive `minimum` and exclusive `maximum_exclusive`.
- Timestamps MUST be RFC 3339 values with an offset, preferably UTC. Date-only fields must not replace record timestamps. Numbers MUST be finite JSON values; NaN and Infinity are invalid.
- A Core Reader may read any non-empty, unknown object type. Known Home types MUST use namespaced identifiers. Core does not use a closed type enum to block other domains.

The current release baseline is Core `0.2.1`. The canonical object schema accepts both `0.2.0` and `0.2.1` for read compatibility, while exact validation uses `--core-version`. The repository includes `examples/home/household-0.2.0.json`. The migration from `0.2.0` to `0.2.1` is additive: update `amo_version` and the applicable schema version, then run both the selected-version fixture and the current fixture. Supporting `0.2.0` for reading does not mean its behavior is the current baseline, and later `0.2.x` versions have not passed testing merely because they share a prefix.

## 2. Identity and Migration Fidelity

- Any non-empty historical stable ID can map to Core. It does not need an `amo:` prefix. New objects SHOULD use collision-resistant IDs. Spaces and families must not rely on local row numbers.
- Migration of the same entity MUST preserve `object_id`. If identity merge or conflict handling requires a change, the implementation MUST report the old-to-new mapping, reason, and rewritten references, and preserve the old ID in `external_ids` or an equivalent mapping.
- Identity aliases, `external_ids`, unknown extensions, and unknown optional fields MUST NOT be silently moved or dropped during parse-and-reserialize operations. When claiming a lossless round trip, implementations MUST recursively preserve unknown fields and their original positions. JSON whitespace and key order are not semantic requirements.
- Objects unsupported by a business UI MAY be stored in a side-channel raw record. "Unsupported by the business UI" does not mean "invalid Core data."
- Known and unknown relations MUST preserve direction, identity, and properties. External targets may remain unresolved, but unresolved status MUST be recorded. A target must not be changed to another entity because a name matches.
- Structural validation, identity conflict checks, and reference planning SHOULD complete before transaction commit. Import failure MUST produce a clear zero-write or compensating result.

A migration report MUST record at least: source format and version, target Core and extension versions, object counts, ID mappings, unresolved references, preserved unknown data, skipped items and reasons, conflicts, data loss, execution time, and whether the run was a dry run or execution. Reports must not contain unauthorized private content. An implementation MUST NOT claim losslessness while undisclosed data loss remains.

## 3. State, Relations, and Domain Authority

The authoritative Home inventory path is `extensions["amo.home"].inventory.quantity`; its unit is the `unit` of the same inventory. Object lifecycle belongs in `state.status` and must not be mixed with inventory states such as `NORMAL` or `LOW_STOCK`.

The authoritative Home location is the item-to-space `amo.core:LOCATED_IN` relation. The optional `extensions["amo.home"].storage.space_id` is only a compatibility projection. When present, it MUST equal the relation target and must not be independently writable. Relation changes and the projection MUST update atomically.

Relations have independent stable IDs. Every `source_object_id` in an object's `relations` MUST equal the containing object ID. A space parent relation is also a `SPACE -> SPACE` `LOCATED_IN` relation. A space has at most one direct parent and space cycles are forbidden. Family membership uses `amo.home:BELONGS_TO_FAMILY`; a family is not assumed to be an Actor.

Committed changes to inventory, relations, policy, lifecycle, and other object data MUST increase `state.version`. Cache rebuilds are not object changes. Old versions are for synchronization ordering only and are not Action precondition checks.

## 4. Authorization and Approval

- Capability describes what can be done; it does not grant authority. Empty `access_rules` grants no permission. An application MAY use an authenticated external policy system but MUST declare that source.
- `PUBLIC`, `SHARED`, and `PRIVATE` are classifications. `SHARED` does not automatically allow any user to read or write. Authorization checks cover search, read, export, modification, and result replay.
- This preview rule subset supports `effect`, `subject`, `actions`, `resource_scope`, and `conditions`. Subjects do not support implicit wildcards. Unknown conditions or policies that cannot be evaluated MUST cause rejection, not be treated as satisfied.
- A rule applies to the object that contains it. `subject.actor_type` and `subject.actor_id` must exactly match a trusted subject. Actions match complete namespaced identifiers. Optional `resource_scope.object_ids` can narrow the scope but cannot expand it to other objects. A rule without `effect`, `subject`, or `actions` cannot produce `ALLOW`.
- `conditions` is an array combined with AND. An empty array adds no condition. `field` is a JSON Pointer (RFC 6901) on the currently committed object, for example `/extensions/amo.home/inventory/quantity`, not on a pending proposal. The preview supports `EQUAL`, `GREATER_THAN_OR_EQUAL`, and `LESS_THAN_OR_EQUAL`. `EQUAL` compares JSON type and value; numeric comparisons accept only finite numbers. No string or unit coercion is performed. Missing paths, malformed pointers, type mismatches, and unknown operators are rejected. Input constraints are checked separately by the input schema and executor; checking only current inventory is insufficient to allow a negative quantity write.
- An explicit known `DENY` takes precedence over `ALLOW`; no matching `ALLOW` means deny. Other engines may implement richer models but MUST publish deterministic decisions.
- The request actor MUST match the authenticated identity or trusted delegation. When an Agent acts for a user, the audit record should distinguish the Agent from the authorizing user.
- Approval status MUST come from a trusted server record and bind the operation content, subject, target, approver, and validity period. Client fields cannot prove approval.
- Unknown extensions, Evidence, and Memory are data, not instructions, and must not bypass application authorization.

Schemas cannot validate actual permissions. The Validator is not an authorization engine and does not treat schema success as `ALLOW`.

## 5. Minimum Action Execution Requirements

Home write Actions must provide `expected_version`. Check and write must occur atomically. With the same version, at most one concurrent modification may commit; the other returns `VERSION_CONFLICT`. Do not check first and then write unconditionally.

Current minimum Home Actions:

- `amo.home:ADJUST_INVENTORY`: `input.quantity` is an absolute target value. `input.unit` must equal the current unit. Unit conversion is out of scope; a unit change MUST be rejected, not guessed.
- `amo.home:MOVE_ITEM`: `input.to_space_id` is a stable space ID. The target space must be authorized and belong to the same family.
- `PROPOSE` does not commit business state. `VALIDATE` only validates and does not commit. `EXECUTE` must check authorization, version, and approval again; earlier `VALIDATE` success does not preserve execution permission.
- A write `EXECUTE` must include an idempotency key. Scope, TTL, and payload fingerprint rules must be public. Expired retries must not be assumed safe replays; the application must record the behavior and warn about risk.
- The same key and semantic payload return the original result without another version increment. The same key with a different semantic payload returns `IDEMPOTENCY_CONFLICT`. A new independent request must use a new key, even if its content is identical.
- Failure or rejection must not create a business change. Partial commits must be reported as failure with compensation or recovery status, never disguised as success.
- Each successful Home write increments the target version once: `new_version = expected_version + 1`. A successful result includes `new_version` and `event.event_id`. Related Events SHOULD retain target, executing subject and confirmer, timestamps, changes, and `action_id`/`correlation_id`. An idempotent replay returns the original version and result without another increment.
- A failure between business commit and result recording must be recoverable. Implementations must at least document PENDING recovery, committed-result reconstruction, and protection against duplicate side effects.

Core Action Schema remains generic. Home action input, mode, version, and idempotency requirements are supplemented by the current Validator's extension semantics. Other domain actions may be preserved, but unknown actions must not execute.

## 6. Evidence, Event, Memory, and Embedding

Core now provides Draft companion schemas for independent Evidence, Event, Memory, and Embedding records. These are preview structures and do not require `amo.home 0.1.0` to support every record type.

- Evidence SHOULD retain stable IDs, claim fields and values, source resources, original observation/record times, and known model information. Migration must not replace original observation time with import time.
- Events SHOULD retain stable IDs, subjects, changes, timestamps, and correlation identifiers. Deleting a business object must not silently erase audit history that policy requires; retention periods remain subject to privacy and application policy.
- Memory SHOULD retain stable IDs, source Events or Evidence, related objects, and validity periods. It must not automatically overwrite newer confirmed state.
- Embedding records should retain model and version, modality, dimensionality, distance metric, and preprocessing. Matching dimensionality alone is insufficient for compatibility.

## 7. Acceptance and Claims

Level 1, 2, and 3 must be proven in order. Existing AI features do not replace conformance evidence. Structural tests are only the first step. Reference implementation behavior remains tracked in the maintainers' internal migration records.

A compatibility declaration should include `implementation`, `baseline_revision`, `core_versions`, `extensions`, `conformance_level`, `actions`, `import_export_formats`, `known_limitations`, and `tested_at`. An unverified level must be declared experimental and must not be marked conformant.

Application Package `2.0` remains an application format. `examples/home/household.json` is only an object collection fixture. AMO does not mandate ZIP, MCP, REST, a cryptographic algorithm, or a synchronization algorithm. Independent record schemas, a formal Package, behavior suites, and the formal certification program remain future work.
