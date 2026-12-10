# AMO Companion Record Schemas

- Status: Draft
- Applicable Core: 0.2.1
- Related RFCs: [RFC-0003](../proposals/RFC-0003-domain-extension.md), [RFC-0004](../proposals/RFC-0004-package-format.md), [RFC-0006](../proposals/RFC-0006-synchronization.md), [RFC-0007](../proposals/RFC-0007-security-trust.md), [RFC-0008](../proposals/RFC-0008-home-0.2-profiles.md)

## 1. Purpose and Boundaries

Core V0.2.1 defines reference fields in the main object model, but independent Evidence, Event, Memory, and Embedding records are not fully finalized. This document provides reviewable Draft schemas for:

- Stable record identity.
- Source, confirmation, lifecycle, and temporal separation.
- Explicit references to objects, relations, Assets, and Regions.
- Unknown-field preservation.
- Records that are not Core Objects, Actions, or authorization bypasses.
- Observation records that distinguish visual, manual, device, and system evidence.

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

Asset lifecycle and physical resource deletion are separate. A durable deletion task may be retried or cancelled, includes a generation and active-reference count, and must not physically remove an Asset that still has active business references.

Schema: [`schemas/core/asset-deletion-task.schema.json`](../schemas/core/asset-deletion-task.schema.json)

## 7. Observation

Schema: [`schemas/extensions/home/observation.schema.json`](../schemas/extensions/home/observation.schema.json)

Observation records a household-scoped fact about a subject at a time. It is not current State, inventory, a live `LOCATED_IN` relation, or a Core Object.

| Field | Meaning |
|---|---|
| `observation_id` | Stable observation identity |
| `observation_kind` | VISUAL, MANUAL, DEVICE, or SYSTEM |
| `source` | Mobile photo, receipt, manual, voice, robot camera, or external device |
| `observation_type` | Detection, reidentification, movement, quantity, non-visibility, manual confirmation, or robot verification |
| `subject_object_ids` | Stable objects supported by the observation |
| `match_kind` | Existing match, possible match, new instance, ambiguous, or unresolved |
| `context_space_object_id` / `observed_space_object_id` | Context and observed location, not the declared relation |
| `asset_id` / `regions` / `detector` | Required for visual observation, optional for manual or voice statements |
| `evidence_ids` | Evidence records supporting the observation |
| `observer` / `device` | Descriptive subject and device references; actual trust comes from authentication |
| `observed_at` / `recorded_at` | Observation and record times |
| `status` | VALID, WITHDRAWN, REJECTED, or DELETED record lifecycle |

Visual observations require media, Region, and detector information. Manual, voice, and system observations may omit them and must not fabricate an Asset. `NOT_VISIBLE` means not visible in the covered observation scope; it is not absence or deletion. A receipt record cannot create a visual location observation.

The subject may be `amo.home:ITEM_INSTANCE` in a Home implementation, but the record type is not limited to that object type. Device identity and authorization belong to the Security/Agent boundary, not to a client-asserted `device_id`. A 3D position requires a `frame_id` and declared coordinate interpretation.

## 8. Reminder

Schema: [`schemas/extensions/home/reminder.schema.json`](../schemas/extensions/home/reminder.schema.json)

Reminder records user attention and follow-up for an object. It is not object State, inventory, Memory, or an Action.

| Field | Meaning |
|---|---|
| `reminder_id` | Stable record identity |
| `family_object_id` | Household boundary |
| `owner_scope` | User or family audience |
| `target_object_id` | Stable target object |
| `trigger_type` / `priority` | Why the reminder exists and its user priority |
| `content` / `source` | Structured content and provenance |
| `dedupe_key` / `source_version` | Idempotent generation context |
| `status` | ACTIVE, READ, COMPLETED, IGNORED, or EXPIRED |
| Lifecycle timestamps | Created, updated, read, completed, and expiration times |

Creating or changing a reminder does not advance the target object's state version. Private objects and reminder content must not enter shared delivery without authorization. Scheduling and local notification mechanics remain implementation details.

## 9. Embedding Reference

Schema: [`schemas/core/embedding-reference.schema.json`](../schemas/core/embedding-reference.schema.json)

Embedding Reference links retrieval vectors to source, model, and storage metadata. It is not authoritative object state.

It distinguishes:

- Object, object-name, Asset, Region, Memory, or Conversation source.
- Model, version, modality, dimensions, distance metric, and preprocessing.
- Vector space, feature specification, content digest, preprocessing version, and source version.
- Available, rebuild-required, stale, or invalid status.
- External vector references and record metadata.

Same dimensions do not imply compatibility. Model unavailability, rebuild failure, or stale index does not prove source-object absence.

Embedding write must validate the identity and preprocess metadata before inserting into a vector space. `embedding_identity` is the closed canonical compatibility object; unknown metadata belongs in record-level `extensions`, not inside the identity. `identity_hash` is the lowercase hexadecimal SHA-256 digest of its UTF-8 JSON serialization with recursively sorted object keys, no insignificant whitespace, separators `,` and `:`, and non-ASCII characters emitted directly as UTF-8 rather than escaped as `\uXXXX`. Strings are hashed exactly as supplied and MUST NOT be Unicode-normalized before hashing. An index task MUST recompute the digest from the supplied identity and reject a mismatch. A rebuild or index task is a separate operation; its failure, cancellation, or deletion does not change the source object, Evidence, or Memory fact. Cross-space rebuild must use the target vector space and must not silently copy incompatible vectors.

Schema: [`schemas/core/embedding-index-task.schema.json`](../schemas/core/embedding-index-task.schema.json)

## 10. Approval and Read Scope

Approval records bind a content digest, resource scope, environment, approver, approval time, and validity. They support exact-input approval for aggregate or snapshot workflows without standardizing application metrics. `business_date` is optional in the structural Approval Record because not every lifecycle status is date-bound, but it is required for the complete binding check described in [AMO-Security](AMO-Security.md#5-approval-and-idempotency).

Schema: [`schemas/core/approval-record.schema.json`](../schemas/core/approval-record.schema.json)

Embedding read scope filters source type, modality, vector space, status, resource type, and lifecycle before vector ranking. Its required filter arrays MUST be non-empty; implementations that need an unfiltered dimension must omit optional filters or define an explicit future wildcard rather than overloading an empty array. A read scope is a retrieval constraint, not authorization. Business Policy visibility MUST be applied before distance calculation, ranking, or returning vector documents and payloads.

Embedding index tasks are durable operations separate from the Embedding Reference record. A failed `REBUILD` or `DELETE` may require retry, but it must not mutate the source object or turn an existing fact into absence.

Schema: [`schemas/core/embedding-read-scope.schema.json`](../schemas/core/embedding-read-scope.schema.json)

## 11. Security and Migration

- Content hash cannot replace record identity; identical text does not always mean one Memory.
- Import checks identity conflicts, unknown extensions, references, and size limits.
- Sharing withdrawal propagates to shared indexes, attachment access, and timeline projections without necessarily deleting the entity.
- Migration reports distinguish objects, relations, independent records, unresolved references, unknown fields, and data loss.
- Package encapsulation remains governed by [RFC-0004](../proposals/RFC-0004-package-format.md).

## 12. Completion Criteria

Before this document becomes Accepted:

1. Cross-implementation fixtures cover Memory, Evidence, Event, Asset, Region, Observation, Reminder, and Embedding Reference.
2. Observation fixtures cover visual, manual/voice, receipt, device, ambiguous match, and 3D frame branches.
3. Text and image embeddings use compatible vector-space, feature, and preprocessing metadata.
4. Home, Package, Agent, Sync, and Security agree on field ownership.
5. The Validator covers structure, conditional fields, and known semantics.
6. Behavior tests cover withdrawal, deletion, tombstones, rebuild, and unknown-record fidelity.
7. Schema versioning and compatibility rules are explicit.
