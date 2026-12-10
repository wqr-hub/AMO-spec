# RFC-0008: Optional Profiles for amo.home 0.2.0

- Status: Draft
- Priority: P0
- Related clauses: Core §12, §13, §14, §15, §20
- Source: reference-implementation feedback reviews dated 2026-11-15 and 2026-11-30. Original material remains internal.

## Summary

Household memory, space queries, observation records, reminders, timelines, image regions, embedding compatibility, and multi-device withdrawal exceed the `amo.home 0.1.0` minimum. This RFC proposes optional Profiles without putting all application behavior, models, or UI fields into Core.

## Version Strategy

- Core interoperability baseline is `0.2.1`, with read compatibility for `0.2.0`.
- `amo.home 0.1.0` remains valid; existing object types, inventory authority, relation rules, and write Actions do not change.
- Profile target version is `amo.home 0.2.0`; all current Profile schemas and documents are Draft.
- Profile work does not update `extension.json`, `tested_core_versions`, or formal capability registries until Profile inputs, outputs, authorization, and migration tests stabilize. Core compatibility declarations follow the separate Core baseline process.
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

Define read-only requests/results for space contents, item location, item search, and observation-backed location questions.

- Stable space ID and DIRECT/RECURSIVE scope.
- Distinguish current state, observation evidence, confirmed memory, and similarity candidates.
- Distinguish `FOUND`, `NOT_FOUND`, `NOT_AUTHORIZED`, `NOT_SYNCED`, and `UNKNOWN`.
- `PARTIAL` results provide reasons.
- Expose declared and latest observed locations separately.
- Treat `CONSISTENT`, `POSSIBLE_MOVED`, `CONFLICTING`, `UNVERIFIED`, and `UNKNOWN` as query-derived interpretations, not object lifecycle state.
- `NOT_VISIBLE` does not establish absence; unobserved scope is not a complete miss.
- Query does not write, advance versions, or retain execution permission.

Document: [Query Profile](../extensions/home/profiles/query-profile.md)

## Profile C: Observation

Define household item observation across source, subject, context, Asset, Region, and Evidence.

- Asset uses content addressing. Region uses an explicit coordinate system and stable ID.
- Region is not a Core Object and must not be disguised as an object-ID-only relation.
- Image or region names do not identify objects.
- Distinguish visual, manual, device, and system observation kinds.
- Visual observations require media, Region, and detector information; manual or voice confirmations may omit media.
- Preserve subject object IDs, match kind, context space, and observed space separately.
- `RECEIPT` is procurement context and cannot create a visual location observation.
- `NOT_VISIBLE` is scoped evidence, not absence, deletion, or zero quantity.
- Device identity is not established by a client-supplied device field; Security/Agent must authenticate it.
- 3D coordinates require a frame identifier and coordinate system.
- Model candidates and user confirmation are separate.
- Embedding records preserve model, preprocessing, dimensions, and availability.

Document: [Observation Profile](../extensions/home/profiles/observation-profile.md)

## Profile D: Reminder

Define independent household reminders for user attention and follow-up.

- Stable reminder and target object IDs.
- Family boundary and user/family owner scope.
- Trigger type, priority, content, provenance, confidence, dedupe key, and source version.
- ACTIVE, READ, COMPLETED, IGNORED, and EXPIRED lifecycle.
- Reminder changes do not advance object state or mutate inventory.
- Private targets do not enter shared reminder delivery.

Document: [Reminder Profile](../extensions/home/profiles/reminder-profile.md)

## Cross-Domain Allocation

| Topic | Owner |
|---|---|
| Independent Memory/Evidence/Event/Asset/Region/Observation/Reminder/Embedding envelopes | [AMO Records](../specification/AMO-Records.md) |
| Package resources, digests, signatures, import transactions | [RFC-0004](RFC-0004-package-format.md) |
| Agent discovery, query invocation, long-running work | [RFC-0005](RFC-0005-agent-interface.md) |
| Incremental recovery, tombstones, withdrawal propagation, observation idempotency | [RFC-0006](RFC-0006-synchronization.md) |
| Trusted Actor, sharing withdrawal, privacy filtering | [RFC-0007](RFC-0007-security-trust.md) |

## Migration and Testing

- Same-name spaces in one family remain distinct.
- Recreating a deleted same-name space produces a new ID.
- Memory remains separate from inventory, current location, and Event history.
- Unauthorized or unsynchronized queries cannot report absence.
- Repeated observation IDs and source-event IDs are idempotent; a retry does not duplicate a fact.
- Manual and device observations can round-trip without fabricating an Asset.
- Visual observations preserve Asset/Region references and observation time.
- A different-space observation produces `POSSIBLE_MOVED` without changing the declared relation.
- Multi-space evidence can produce `CONFLICTING`; `NOT_VISIBLE` never becomes absence.
- Device observations require authenticated device context and a frame for 3D coordinates.
- Reminder deduplication is idempotent and does not advance target object version.
- Private reminder targets stay out of shared reminder views.
- Sharing withdrawal cleans shared indexes without deleting the business object.
- Unknown records, fields, third-party relation IDs, and unresolved references round-trip.
- Migration reports count objects, relations, independent records, ID mappings, and data loss separately.

## Acceptance

1. Existing `0.1.0` tests remain green.
2. New Record and Profile schemas pass Draft 2020-12 validation.
3. Valid and invalid fixtures cover same-name spaces, Memory misuse, Query completeness, Observation source branches, and 3D frame requirements.
4. Home, Package, Agent, Sync, and Security use compatible reference patterns.
5. At least one implementation round-trips a Profile subset and discloses limitations.
6. Unsupported Profiles are preserved or reported without rejecting the whole Core object.

## Open Questions

- How Manifest declares Profiles and sub-Profiles.
- Whether Memory and Observation need independent Action targets and versions.
- Query granularity and pagination/snapshot consistency.
- Asset/Region coordinate conversion and package resource integrity.
- Release and backward-compatibility criteria for `amo.home 0.2.0`.
