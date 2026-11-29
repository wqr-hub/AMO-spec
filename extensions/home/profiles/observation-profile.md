# Home Observation Profile

- Status: Draft
- Proposed version: `amo.home 0.2.0`
- Related records: [Asset](../../../schemas/core/asset.schema.json), [Region](../../../schemas/core/region.schema.json), [Evidence](../../../schemas/core/evidence.schema.json)
- Schema: [observation.schema.json](../../../schemas/extensions/home/observation.schema.json)

## 1. Purpose

Observation Profile defines stable household observation records. It links a household context, an observed subject, an observation context, optional media, and evidence. It does not define recognition models, prompts, application-specific fingerprint algorithms, or current inventory state.

An Observation is not a Core Object and is not itself a current location or quantity update. It records an event-like fact that may support a later query or confirmation.

## 2. Observation Kinds and Sources

`observation_kind` describes what kind of statement the record contains:

| Kind | Meaning |
|---|---|
| `VISUAL` | A visual observation with media, regions, and a detector |
| `MANUAL` | A user-entered or user-confirmed statement without a required image |
| `DEVICE` | A structured statement from a trusted or to-be-authenticated device |
| `SYSTEM` | An application or system-generated record that is not a user visual confirmation |

`source` describes where the record came from:

| Source | Evidence boundary |
|---|---|
| `MOBILE_PHOTO` | Visual observation from a mobile image |
| `RECEIPT` | Purchase/procurement context; not a visual location observation |
| `MANUAL` | User-provided statement |
| `VOICE` | User-provided voice statement; not visual confirmation |
| `ROBOT_CAMERA` | Device visual or spatial observation |
| `EXTERNAL_DEVICE` | Structured observation from an external system |

`observation_type` describes the change or interpretation:

`DETECTED`, `REIDENTIFIED`, `LOCATION_CHANGED`, `QUANTITY_CHANGED`, `NOT_VISIBLE`, `MANUALLY_CONFIRMED`, `ROBOT_VERIFIED`.

`NOT_VISIBLE` means "not visible in this observation's covered area." It does not mean `ABSENT`, `DELETED`, or zero quantity. A receipt record MUST NOT create a visual location observation; it may support a manual confirmation only.

## 3. Subject and Matching

An Observation identifies its household and the subject objects it supports:

- `family_object_id` is the stable household boundary.
- `subject_object_ids` contains stable Core object IDs, not database row IDs or names.
- `match_kind` states how the subject was matched: `MATCHED_INSTANCE`, `POSSIBLE_MATCH`, `NEW_INSTANCE`, `AMBIGUOUS`, or `UNRESOLVED`.

`MATCHED_INSTANCE` is an explicit claim that a subject was identified as an existing object. `POSSIBLE_MATCH` and `AMBIGUOUS` are candidates. A model similarity score or identical appearance does not establish physical identity. Applications MUST preserve candidate/ambiguous evidence and must not silently merge multiple instances because they look alike.

The subject object type is intentionally not fixed by this Profile. A Home implementation should normally target `amo.home:ITEM_INSTANCE`; other domains may define their own subject types without changing this Profile.

## 4. Context and Location

An Observation distinguishes:

- `context_space_object_id`: the space in which the scan, question, or context occurred.
- `observed_space_object_id`: the stable SPACE object ID supported by this observation.

Both are references only. They do not create or update `amo.core:LOCATED_IN`. The current declared location remains the committed relation until a separately authorized update confirms a move.

An observation from another space can support `POSSIBLE_MOVED`. Multiple simultaneous space observations can support `CONFLICTING`. A query may report both declared and observed locations; it must not silently replace the former with the latter.

## 5. Media, Regions, and Evidence

For `observation_kind=VISUAL`, the record MUST include `asset_id`, at least one Region entry, and detector information. Asset and Region identities remain independent from object identity.

Asset and Region rules:

- An Asset has a stable `asset_id` and verifiable content digest.
- A Region references an Asset and declares coordinate system, origin, direction, and units.
- The Profile uses normalized 0-1 bounding boxes. Applications using pixel or 0-1000 coordinates must convert or preserve the original coordinate system explicitly.
- One image may contain multiple Regions and multiple subjects. Neither a whole image nor a Region label automatically identifies an object.
- Region is not a Core Object. Link it through explicit records, not by reusing object-only Relation fields.

`MANUAL`, `VOICE`, and `SYSTEM` observations may omit Asset, Regions, and detector. A manual location confirmation must not fabricate media to satisfy the visual branch. `evidence_ids`, `observer`, and `confidence` are optional unless another applicable Profile requires them.

## 6. Device and 3D Boundary

Device observations may include `device.device_id` and optional `device.attestation_ref`. A device reference is descriptive evidence; it does not prove that the client is authenticated or trusted. The executing Security/Agent boundary MUST resolve actual device identity and authorization.

`position_3d` is allowed only when it declares `frame_id`, `x`, `y`, and `z`. A coordinate without a frame identifier is not interoperable. Coordinates must not be interpreted as household-global position without a declared frame and coordinate system. Arrays for orientation, dimensions, rotation, and video timelines remain open questions.

## 7. Lifecycle and Time

- `observed_at` is when the observation was made or the user statement was given.
- `recorded_at` is when the record was created or imported.
- `recorded_at` MUST NOT precede `observed_at`.
- `status=VALID` means the fact is usable evidence.
- `WITHDRAWN`, `REJECTED`, and `DELETED` are distinct record-lifecycle outcomes and must not be inferred from confidence.
- A model candidate is not user confirmation. Confidence does not replace confirmation and must not directly advance inventory or relation versions.

## 8. Import and Retrieval

- Missing Assets, broken Region references, or incomplete asynchronous snapshots must produce partial results and cannot be labeled fully portable solely because a test title passed.
- Embedding References preserve Asset/Region source, model signature, and preprocessing version.
- Matching dimensionality does not imply vector compatibility. When a model is unavailable or an index needs rebuilding, preserve the observation record and mark retrieval unavailable.
- Revoking shared attachment access must revoke shared indexes and access without deleting valid private copies in other authorized contexts.
- A query over observations is read-only. Saving or changing an Observation requires an explicit write request, trusted Actor, and successful authorization.

## 9. Open Questions

- Bbox rotation, cropping, multiple pages, and video timelines.
- Entity resolution for repeated items in one image.
- Whether Observation needs an independent version and Action target.
- Resource addressing, signatures, and integrity verification for Asset/Region in `.amo` Packages.
- Device registration and attestation semantics for future robot integrations.
