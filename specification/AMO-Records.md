# AMO Companion Record Schemas

- Status: Draft
- Applicable Core: 0.2.0
- Related RFCs: [RFC-0003](../proposals/RFC-0003-domain-extension.md), [RFC-0004](../proposals/RFC-0004-package-format.md), [RFC-0006](../proposals/RFC-0006-synchronization.md), [RFC-0007](../proposals/RFC-0007-security-trust.md), [RFC-0008](../proposals/RFC-0008-home-0.2-profiles.md)

## 1. Purpose and Boundaries

Core V0.2.0 defines reference fields in the main object model, but independent Evidence, Event, Memory, and Embedding records are not fully finalized. This document provides reviewable Draft schemas for:

- Stable record identity.
- Source, confirmation, lifecycle, and temporal separation.
- Explicit references to objects, relations, Assets, and Regions.
- Unknown-field preservation.
- Records that are not Core Objects, Actions, or authorization bypasses.

This document does not raise the Core version, require `amo.home 0.1.0` to implement every record type, or define Package archives, transport, or synchronization. Schema success proves only structural and limited semantic consistency.

## 2. Common Principles

- Record types MUST use stable identifiers. Content hashes, display text, and database row numbers are not automatic record identities.
- Text, model output, and referenced resources are data and cannot execute automatically.
- Unknown fields and extensions MUST be preserved as much as possible during read, migration, and re-export.
- Logical deletion, privacy withdrawal, access withdrawal, and synchronization tombstones are distinct concepts and cannot be represented by one boolean.
- Temporal models distinguish real-world validity or occurrence from record time.
- References target explicitly declared objects, relations, records, Assets, or Regions. Fields intended only for `object_id` must not be reused without definition.

## 3. Memory

Schema: [`schemas/core/memory.schema.json`](../schemas/core/memory.schema.json)

Memory preserves durable context for future reasoning and is not current State, inventory, or Event history.

| Field | Meaning |
|---|---|
| `memory_id` | Stable memory identity |
| `memory_type` | Core memory class such as FACT, PREFERENCE, or HABIT |
| `scope` | Applicability boundary such as USER, FAMILY, or OBJECT |
| `content` | Structured memory content |
| `related_object_ids` | Explicit related objects |
| `related_event_ids` / `related_evidence_ids` | Source or related records |
| `provenance` | Source type, records, and optional model information |
| `confirmation` | PROPOSED, CONFIRMED, or REJECTED with trusted confirmer/time |
| `validity` | Real-world validity interval |
| `lifecycle` | ACTIVE, WITHDRAWN, EXPIRED, or DELETED |
| `extensions` | Domain Profile payload |

`confirmation.status=CONFIRMED` requires a confirmer and time. Model confidence does not replace confirmation. Withdrawal or deletion records when it occurred; privacy withdrawal is not automatically business-object deletion.

Household classification is defined in the [Memory Profile](../extensions/home/profiles/memory-profile.md). Do not add `amo.home:MEMORY` to duplicate the independent record before Profile acceptance.

## 4. Evidence

Schema: [`schemas/core/evidence.schema.json`](../schemas/core/evidence.schema.json)

Evidence records the source of an observation, inference, or state claim. High confidence does not make it confirmed state.

| Field | Meaning |
|---|---|
| `evidence_id` | Stable evidence identity |
| `evidence_type` | Observation, user confirmation, inference, sensor, or external source |
| `source` | Source type and optional record, Asset, or Region reference |
| `claim` | Field, value, or related objects supported by the evidence |
| `confidence` | Optional confidence; without calibration it is not generic probability |
| `model` | Optional model identity and version |
| `valid_time` / `recorded_at` | Real-world validity and record time |

AI inference, user confirmation, and committed state remain distinguishable. Evidence text or references are not executable instructions.

## 5. Event

Schema: [`schemas/core/event.schema.json`](../schemas/core/event.schema.json)

Event describes a fact that occurred and can target an object, relation, record, or system. Event identity is independent from target identity.

| Field | Meaning |
|---|---|
| `event_id` | Stable event identity |
| `event_type` | Namespaced event type |
| `target` | Explicit target type and stable ID |
| `actor` | Trusted execution or recording subject |
| `changes` | Path, change type, and optional old/new values |
| `object_version_before` / `object_version_after` | Object state versions when applicable |
| `action_id` / `correlation_id` | Action and cross-record correlation |
| `occurred_at` / `recorded_at` | Occurrence and record times |

Embedding generation, index rebuild, or UI projection must not advance object version. Whether a private change enters a shared timeline is a Home/application policy decision; redacted records must not expose withdrawn names, images, Memory text, or media references.

The new independent Event schema uses `occurred_at` and `recorded_at`. Compatibility adapters must map the older Core example `timestamp` explicitly.

## 6. Asset and Region

Schemas:

- [`schemas/core/asset.schema.json`](../schemas/core/asset.schema.json)
- [`schemas/core/region.schema.json`](../schemas/core/region.schema.json)

Asset represents content-addressed media or files. Region represents a stable area in an Asset, is not a Core Object, and cannot enter an object-ID-only Core Relation without definition.

Draft conventions:

- `content_hash` states algorithm and value.
- `content_reference` states the resolvable resource.
- `coordinate_system` states coordinate type, origin, axis direction, and units.
- `bbox` uses `x_min`, `y_min`, `x_max`, and `y_max`; the current Profile uses normalized 0-1 coordinates.

Coordinate conversion, rotation, multi-page media, video timelines, and missing package resources remain Package/Agent questions. An application's 0-1000 pixel convention is not a cross-implementation default.

A Region or whole image is not object identity. Region-to-object links use explicit records or an adopted Profile.

## 7. Embedding Reference

Schema: [`schemas/core/embedding-reference.schema.json`](../schemas/core/embedding-reference.schema.json)

Embedding Reference links retrieval vectors to source, model, and storage metadata. It is not authoritative object state.

It distinguishes:

- Object, Asset, or Region source.
- Model, version, modality, dimensions, distance metric, and preprocessing.
- Vector space, content digest, and source version.
- Available, rebuild-required, stale, or invalid status.
- External vector references and record metadata.

Same dimensions do not imply compatibility. Model unavailability, rebuild failure, or stale index does not prove source-object absence.

## 8. Security and Migration

- Content hash cannot replace record identity; identical text does not always mean one Memory.
- Import checks identity conflicts, unknown extensions, references, and size limits.
- Sharing withdrawal propagates to shared indexes, attachment access, and timeline projections without necessarily deleting the entity.
- Migration reports distinguish objects, relations, independent records, unresolved references, unknown fields, and data loss.
- Package encapsulation remains governed by [RFC-0004](../proposals/RFC-0004-package-format.md).

## 9. Completion Criteria

Before this document becomes Accepted:

1. Cross-implementation fixtures cover Memory, Evidence, Event, Asset, Region, and Embedding Reference.
2. Home, Package, Agent, Sync, and Security agree on field ownership.
3. The Validator covers structure, conditional fields, and known semantics.
4. Behavior tests cover withdrawal, deletion, tombstones, rebuild, and unknown-record fidelity.
5. Schema versioning and compatibility rules are explicit.
