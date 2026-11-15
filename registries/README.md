# AMO Registries

Registries provide a stable preview index for object types, relations, capabilities, evidence, events, and extensions. Registry entry does not grant permission or prove that an implementation supports or has certified the item.

| Registry | File |
|---|---|
| Object Types | [object-types/registry.json](object-types/registry.json) |
| Relation Types | [relation-types/registry.json](relation-types/registry.json) |
| Capabilities | [capabilities/registry.json](capabilities/registry.json) |
| Evidence Types | [evidence-types/registry.json](evidence-types/registry.json) |
| Event Types | [event-types/registry.json](event-types/registry.json) |
| Extensions | [extensions/registry.json](extensions/registry.json) |

## Entry Rules

- `id` is unique within a registry and should use `amo.<domain>:NAME`.
- `status` describes lifecycle, not security approval.
- `since` uses `MAJOR.MINOR.PATCH`; `deprecated_since` and `replaced_by` appear only when applicable.
- Entries link to the defining specification, extension, or Manifest.
- Removing a stable identifier is incompatible. Mark `DEPRECATED` and provide a replacement instead.

Machine checks use [registry.schema.json](registry.schema.json). Formal namespace ownership, review, revocation, and signing processes remain future governance work.
