# Home Reminder Profile

- Status: Draft
- Proposed version: `amo.home 0.2.0`
- Schema: [reminder.schema.json](../../../schemas/extensions/home/reminder.schema.json)

## 1. Purpose

Home Reminder records user attention and follow-up needs for household objects. A reminder is an independent record, not object State, inventory quantity, a Memory record, or an Action.

Examples include low inventory, expiration, location verification, maintenance, and user-defined follow-up.

## 2. Record Boundaries

- `reminder_id` is a stable record identity.
- `family_object_id` is the household boundary.
- `owner_scope` binds the reminder to a user or family audience.
- `target_object_id` is a stable Core object ID, not a local row number or display name.
- `trigger_type`, `priority`, `content`, and `source` describe why the reminder exists.
- `dedupe_key` and optional `source_version` support idempotent generation.
- `created_at`, `updated_at`, `read_at`, `completed_at`, and `expires_at` describe the record lifecycle.

Private target objects MUST NOT be exposed through shared reminders. Reminder content must be filtered by the same authorization boundary as the target and source.

## 3. Lifecycle

The Draft lifecycle is:

- `ACTIVE`: available for user attention.
- `READ`: acknowledged but not completed.
- `COMPLETED`: user action or resolution is recorded.
- `IGNORED`: intentionally dismissed for the applicable period.
- `EXPIRED`: no longer actionable.

Lifecycle values belong to the reminder record. They must not be written into the target object's `state.status`.

## 4. Version and State Separation

Creating, reading, completing, or expiring a reminder does not advance the target object's `state.version`. A reminder does not change inventory, location, Policy, or lifecycle state.

If the user confirms a proposed inventory or location change, the application creates a separate Action. The Action advances the object version only under the normal transaction and authorization rules.

## 5. Generation and Deduplication

A reminder source may be a system rule, model inference, user statement, device observation, or external system. Confidence is optional and does not replace user confirmation.

Implementations should define:

- Dedupe scope and key normalization.
- Whether a resolved or ignored reminder suppresses later generation.
- Whether `source_version` changes force a new reminder.
- Retry and re-evaluation behavior.

The Profile does not define scheduling intervals, queue behavior, model scoring, or a global daily-run table.

## 6. Query and Privacy

Reminder listing is read-only. A Query Profile implementation may add reminder results, but source type and lifecycle remain explicit. Reminder delivery and acknowledgement still require authorization.

## 7. Open Questions

- Whether reminder updates need independent record versions.
- Whether reminder acknowledgement is an Action or a record mutation.
- How multi-user family completion and assignment should work.
- How local notification delivery is represented without standardizing platform push APIs.
