# amo.home 0.1.0 Minimal Preview Extension

Compatible with Core 0.2.0 and the 2026-11-11 implementation baseline. The current AMO maintainers hold temporary responsibility; no formal namespace registry exists. This extension is not a declaration that the reference application is implemented.

The `amo.home 0.1.0` Manifest and release scope remain unchanged. Memory, Query, and Observation material adopted on 2026-11-15 is in the [Profiles Draft](profiles/README.md) and [RFC-0008](../../proposals/RFC-0008-home-0.2-profiles.md) and is not a 0.1.0 capability before review.

## Object Scope

- `amo.home:FAMILY`: household data boundary; `identity.name` is the display name. A family is not a USER or ORGANIZATION Actor.
- `amo.home:SPACE`: room, cabinet, refrigerator, shelf, or other storage space. Hierarchy uses `LOCATED_IN`.
- `amo.home:ITEM_INSTANCE`: physical inventory instance. Name, aliases, and external identity belong in `identity`; category, brand, inventory, and other business data belong in `extensions["amo.home"]`.

Independent product catalog items, members, reminders, and shopping lists remain future work. Applications are not required to model them immediately. A new type must not cause a Core Reader to reject the whole object.

## Extension Fields

Every Home object must include `extensions["amo.home"].extension_version="0.1.0"` and object `schema_version="0.1.0"`. An ITEM_INSTANCE must include `inventory.quantity` and a non-empty `inventory.unit`; quantity is a finite non-negative number. `category`, `category_code`, and `brand` are optional.

Items and spaces must have one `amo.home:BELONGS_TO_FAMILY` relation to a FAMILY. An item has at most one direct `LOCATED_IN` relation to a SPACE; no location is allowed. A space has at most one parent SPACE and space cycles are forbidden. Different spaces in the same family may share a name; names are not identity.

`storage.space_id` is an optional compatibility projection and must match `LOCATED_IN` when present. Inventory quantity under `inventory` is authoritative. This preview does not define a `state.values.quantity` projection and Home objects must not emit that key. Unresolved family or location targets may be preserved by a Reader; a Writer must resolve and authorize them before moving an item.

## Capabilities and Actions

- `ADJUST_INVENTORY`: sets an absolute quantity, not a delta. Input uses `quantity` and `unit`; unit conversion is implicit-free and unsupported.
- `MOVE_ITEM`: input uses `to_space_id`; stable IDs are required, not names.

Both Actions use namespaced `action_type`, require `expected_version`, and require an idempotency key for `EXECUTE`. Capabilities include input/output schemas and risk level. Policy, not Capability, grants permission.

## Semantic Boundaries

- **Memory is not inventory.** Memory is future reasoning context, not current State. A location note is a historical statement and must not create or overwrite `amo.core:LOCATED_IN`.
- **A query is not a write.** Space contents, item location, and memory retrieval are read-only. Query results distinguish current state, confirmed memory, and similarity candidates and do not retain execution permission.
- **Unknown does not mean absent.** When authorization, synchronization, or indexing is incomplete, do not report "not in the household"; return an explicit partial or denial reason.
- **Sharing revocation is not entity deletion.** Sharing access withdrawal, privacy withdrawal, synchronization tombstones, and business deletion are separate concepts.
- **Names are not identity.** Different spaces in one family may share a name. Applications may impose narrower naming rules, but imports of valid external same-name spaces must not merge or silently drop them.
- **Records are not Core Objects.** Memory, Event, Asset, Region, and Embedding Reference use independent record identities and explicit references. Do not create duplicate Home object types to bypass record semantics.

These interpretations do not add mandatory `amo.home 0.2.0` fields. Profile support subsets, versions, and compatibility declarations remain subject to RFC acceptance.

## Evolution and Validation

The Manifest uses an inclusive lower and exclusive upper version range and currently tests only Core 0.2.0. An upgrade must document migration rules; changing a version constant is not sufficient.

See the [object schema](../../schemas/extensions/home.schema.json), [household example](../../examples/home/household.json), [same-name fixture](../../examples/home/same-name-spaces.json), [Profiles Draft](profiles/README.md), and [implementation baseline](../../specification/implementation-baseline.md). Schemas validate field types and required values; the Validator adds relation cardinality, references, space cycles, storage projections, record time, and limited Profile semantics. Authorization, idempotency, synchronization, and transactions remain implementation requirements.
