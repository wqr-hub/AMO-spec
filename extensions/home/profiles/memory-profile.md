# Home Memory Profile

- Status: Draft
- Proposed version: `amo.home 0.2.0`
- Core record: [memory.schema.json](../../../schemas/core/memory.schema.json)
- Home overlay: [memory.schema.json](../../../schemas/extensions/home/memory.schema.json)

## 1. Purpose

Household Memory stores preferences, habits, location notes, and household rules for future reasoning. It does not store current inventory, replace State, or create `LOCATED_IN` relations.

## 2. Data Placement

Use the Core Memory record schema for the common record. Household classification belongs under:

```text
extensions["amo.home"]
```

| Field | Meaning |
|---|---|
| `profile_version` | Draft Profile version |
| `memory_kind` | `PREFERENCE`, `HABIT`, `LOCATION_NOTE`, or `HOUSEHOLD_RULE` |
| `family_object_id` | Stable household data-boundary ID |
| `subject_object_ids` | Optional subject objects |
| `location_context.space_object_id` | Space reference in a historical location note, not a current relation |

`extensions["amo.home"].storage` belongs only to a Home object's location projection and must not be used in Memory. Presence of that field is a model-confusion error and must be rejected.

## 3. Confirmation and Lifecycle

- `PROPOSED`: a model or system candidate without user confirmation.
- `CONFIRMED`: confirmed by a trusted subject; retain confirmation subject and time.
- `REJECTED`: a candidate explicitly rejected; not equivalent to deleting history.
- `WITHDRAWN`: user or privacy withdrawal; stop recall and shared distribution.
- `EXPIRED`: the real-world validity period has ended.
- `DELETED`: logical record deletion; physical erasure depends on privacy policy.

Application-specific states such as `approved`, `rejected`, and `active` must not be frozen directly as AMO enums. Adapters must publish mappings and unmappable cases.

## 4. Provenance and Sharing

- Memory should preserve source objects, Events, Evidence, or user statements.
- A content hash may support duplicate hints but cannot be the `memory_id`.
- Identical text does not necessarily represent the same memory; family, subject, time, and confirmation context can differ.
- Whether "remember this" defaults to shared recall is a household policy decision, not a Core or Home default.
- Shared recall must re-evaluate authorization. Sharing revocation must clean shared indexes and attachment access.

## 5. Query Boundary

Memory listing and retrieval are read-only. Saving or changing Memory requires an explicit write request, trusted Actor, and successful authorization.

Example location note: "Milk is usually kept on the upper shelf." This is a historical statement, not "Milk is currently on the upper shelf." Answers must identify it as confirmed memory, not current object state.

## 6. Open Questions

- Should Memory have an independent version and Action target addressing model?
- Does household Memory need a separate sharing-scope field, or should Policy fully determine access?
- How should identical content from different sources be merged, shown side by side, or reported as conflicting?
- What minimum audit information survives withdrawal, and for how long?
