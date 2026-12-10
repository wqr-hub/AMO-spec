# amo.home 0.1.0 Minimal Preview Extension

Compatible with Core 0.2.0-0.2.1 and the 2026-12-10 implementation baseline. The current AMO maintainers hold temporary responsibility; no formal namespace registry exists. This extension is not a declaration that the reference application is implemented.

The `amo.home 0.1.0` Manifest and release scope remain unchanged. Memory, Query, and Observation material adopted on 2026-11-15 is in the [Profiles Draft](profiles/README.md) and [RFC-0008](../../proposals/RFC-0008-home-0.2-profiles.md) and is not a 0.1.0 capability before review.

## Reference Implementation Example: Homiuno

The `home-ai` engineering project powers **Homiuno (Home Inventory AI)**, the first production-oriented reference implementation candidate for `amo.home`. Homiuno is a household inventory and storage assistant that helps a family capture, understand, find, and manage the items in their home through text, images, and Agent workflows.

Homiuno is not the AMO standard and is not itself a certification authority. This section describes the intended adoption model for the application, not a claim that the current application already passes Core, Home, or Agent conformance.

### Application Scenarios

- A household member photographs a shelf, refrigerator, or storage box and asks the Agent to identify and record the visible items.
- Homiuno creates or updates `amo.home:ITEM_INSTANCE` objects, associates them with a household family and storage space, and records recognition Evidence.
- Users ask natural-language questions such as where an item is stored, what is in a refrigerator, or which items are running low. These are read-only queries over current state, confirmed memory, and similarity candidates.
- Homiuno remembers household preferences, habits, and location notes without treating memory as current inventory or a live location relation.
- An authorized Agent adjusts an absolute inventory quantity or moves an item to another stable space ID through the Home Action Contract.
- Family policy, trusted Actor identity, object version checks, idempotency, and Event history protect household data and state changes.
- Supported records can be exported and imported while preserving stable object and relation identity, original observation time, unknown data, and unresolved references.

### How Homiuno Uses amo.home

| Homiuno concept | AMO representation |
|---|---|
| Household data boundary | `amo.home:FAMILY` object |
| Room, cabinet, refrigerator, shelf, or storage box | `amo.home:SPACE` object with `LOCATED_IN` hierarchy |
| Physical item | `amo.home:ITEM_INSTANCE` object |
| Item name, aliases, and historical external IDs | `identity` |
| Current inventory quantity and unit | `extensions["amo.home"].inventory` |
| Current item location | `amo.core:LOCATED_IN` relation |
| Compatibility location projection | `extensions["amo.home"].storage.space_id` |
| Supported Agent operations | `capabilities` |
| Family authorization | `policy` plus trusted application authorization |
| Photo region and recognition result | Draft Asset, Region, and Evidence records |
| Household preference or habit | Draft Memory record and Home Memory Profile |
| Read-only find or contents query | Draft Home Query Profile |
| Inventory adjustment or item move | `amo.home:ADJUST_INVENTORY` or `amo.home:MOVE_ITEM` Action |
| Audit trail | Draft Event record |

### End-to-End Example

1. A user captures a photo of a refrigerator shelf.
2. Homiuno stores the image as an Asset, associates visible areas with stable Regions, and records recognition Evidence.
3. The application resolves or creates an `ITEM_INSTANCE`, preserves its identity, and updates the Home inventory payload.
4. The item's current location is represented by `amo.core:LOCATED_IN`; optional `storage.space_id` remains an atomic compatibility projection.
5. A later question such as "Where is the milk?" invokes a read-only Query Profile flow and distinguishes current state from confirmed historical memory.
6. If a user requests "set the milk quantity to one," the Agent prepares an Action with a trusted Actor, `expected_version`, and idempotency key.
7. The executing service re-evaluates authorization and approval, commits the version change exactly once, and records a related Event.

### Current Status

- Homiuno is a reference implementation candidate, not a certified implementation.
- Existing application object schemas and archive formats must be adapted explicitly to Core and `amo.home`; numeric version labels do not establish interoperability.
- The Memory, Query, and Observation Profiles are Draft extensions beyond the published `amo.home 0.1.0` scope.
- Product-specific UI, prompts, model routing, branding, and internal data structures remain outside the extension specification.
- Behavior evidence, migration reports, security tests, and a compatibility declaration are required before any conformance claim.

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
- **An observation is not current state.** A visual, manual, or device observation can support `POSSIBLE_MOVED`, but it does not overwrite the declared `LOCATED_IN` relation. `NOT_VISIBLE` is scoped evidence, not absence or deletion.
- **A query is not a write.** Space contents, item location, observation history, and memory retrieval are read-only. Query results distinguish current state, observation evidence, confirmed memory, and similarity candidates and do not retain execution permission.
- **Unknown does not mean absent.** When authorization, synchronization, or indexing is incomplete, do not report "not in the household"; return an explicit partial or denial reason.
- **Sharing revocation is not entity deletion.** Sharing access withdrawal, privacy withdrawal, synchronization tombstones, and business deletion are separate concepts.
- **Names are not identity.** Different spaces in one family may share a name. Applications may impose narrower naming rules, but imports of valid external same-name spaces must not merge or silently drop them.
- **Records are not Core Objects.** Memory, Event, Asset, Region, and Embedding Reference use independent record identities and explicit references. Do not create duplicate Home object types to bypass record semantics.
- **A reminder is not object state.** Reminder creation, reading, completion, or expiry does not advance inventory version or change the target lifecycle. Proposed changes require a separate authorized Action.

These interpretations do not add mandatory `amo.home 0.2.0` fields. Profile support subsets, versions, and compatibility declarations remain subject to RFC acceptance.

## Evolution and Validation

The Manifest uses an inclusive lower and exclusive upper version range and currently tests Core 0.2.0 and 0.2.1. An upgrade must document migration rules; changing a version constant is not sufficient.

See the [object schema](../../schemas/extensions/home.schema.json), [household example](../../examples/home/household.json), [same-name fixture](../../examples/home/same-name-spaces.json), [Profiles Draft](profiles/README.md), and [implementation baseline](../../specification/implementation-baseline.md). Schemas validate field types and required values; the Validator adds relation cardinality, references, space cycles, storage projections, record time, and limited Profile semantics. Authorization, idempotency, synchronization, and transactions remain implementation requirements.
