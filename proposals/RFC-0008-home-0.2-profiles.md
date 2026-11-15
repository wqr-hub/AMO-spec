# RFC-0008: Optional Profiles for amo.home 0.2.0

- Status: Draft
- Priority: P0
- Related clauses: Core §12, §13, §14, §15, §20
- Source: reference-implementation feedback review dated 2026-11-15. Original material remains internal.

## Summary

Household memory, space queries, timelines, image regions, embedding compatibility, and multi-device withdrawal exceed the `amo.home 0.1.0` minimum. This RFC proposes optional Profiles without putting all application behavior, models, or UI fields into Core.

## Version Strategy

- Core remains `0.2.0`.
- `amo.home 0.1.0` remains valid; existing object types, inventory authority, relation rules, and write Actions do not change.
- Profile target version is `amo.home 0.2.0`; all current Profile schemas and documents are Draft.
- Do not update `extension.json`, `tested_core_versions`, or formal capability registries until inputs, outputs, authorization, and migration tests stabilize.
- Release must preserve 0.1.0 fixtures and declare Profile subsets.

## Profile A: Memory

Use a Core independent Memory record with household classification under `extensions["amo.home"]`.

- Stable `memory_id` and household scope.
- Distinguish proposed, confirmed, rejected, withdrawn, expired, and deleted.
- Location notes are historical memory and do not create live `LOCATED_IN`.
- `storage` projection is invalid in Memory.
- Content hash is a duplicate hint, not identity.
- Listing and retrieval are read-only; writes require explicit authorization.

Document: [Memory Profile](../extensions/home/profiles/memory-profile.md)

## Profile B: Query

Define read-only requests/results for space contents, item location, and item search.

- Stable space ID and DIRECT/RECURSIVE scope.
- Distinguish current state, confirmed memory, and similarity candidates.
- Distinguish `FOUND`, `NOT_FOUND`, `NOT_AUTHORIZED`, `NOT_SYNCED`, and `UNKNOWN`.
- `PARTIAL` results provide reasons.
- Query does not write, advance versions, or retain execution permission.

Document: [Query Profile](../extensions/home/profiles/query-profile.md)

## Profile C: Observation

Define household item observation across Asset, Region, and Evidence.

- Asset uses content addressing. Region uses an explicit coordinate system and stable ID.
- Region is not a Core Object and must not be disguised as an object-ID-only relation.
- Image or region names do not identify objects.
- Model candidates and user confirmation are separate.
- Embedding records preserve model, preprocessing, dimensions, and availability.

Document: [Observation Profile](../extensions/home/profiles/observation-profile.md)

## Cross-Domain Allocation

| Topic | Owner |
|---|---|
| Independent Memory/Evidence/Event/Asset/Region/Embedding envelopes | [AMO Records](../specification/AMO-Records.md) |
| Package resources, digests, signatures, import transactions | [RFC-0004](RFC-0004-package-format.md) |
| Agent discovery, query invocation, long-running work | [RFC-0005](RFC-0005-agent-interface.md) |
| Incremental recovery, tombstones, withdrawal propagation | [RFC-0006](RFC-0006-synchronization.md) |
| Trusted Actor, sharing withdrawal, privacy filtering | [RFC-0007](RFC-0007-security-trust.md) |

## Migration and Testing

- Same-name spaces in one family remain distinct.
- Recreating a deleted same-name space produces a new ID.
- Memory remains separate from inventory, current location, and Event history.
- Unauthorized or unsynchronized queries cannot report absence.
- Sharing withdrawal cleans shared indexes without deleting the business object.
- Unknown records, fields, third-party relation IDs, and unresolved references round-trip.
- Migration reports count objects, relations, independent records, ID mappings, and data loss separately.

## Acceptance

1. Existing `0.1.0` tests remain green.
2. New Record and Profile schemas pass Draft 2020-12 validation.
3. Valid and invalid fixtures cover same-name spaces, Memory misuse, and Query completeness.
4. Home, Package, Agent, Sync, and Security use compatible reference patterns.
5. At least one implementation round-trips a Profile subset and discloses limitations.
6. Unsupported Profiles are preserved or reported without rejecting the whole Core object.

## Open Questions

- How Manifest declares Profiles and sub-Profiles.
- Whether Memory and Observation need independent Action targets and versions.
- Query granularity and pagination/snapshot consistency.
- Asset/Region coordinate conversion and package resource integrity.
- Release and backward-compatibility criteria for `amo.home 0.2.0`.
