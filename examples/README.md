# Examples

Examples support schema validation, interoperability discussion, and regression testing. They are not a formal Package, transport format, or production configuration.

| Path | Content | Validator |
|---|---|---|
| `core/object.json` | Minimal complete Core object | `--kind object` |
| `core/invalid/missing-policy.json` | Invalid object missing a required field | Must fail |
| `home/household.json` | Family, Space, and Item collection | `--kind bundle` |
| `home/household-0.2.0.json` | Legacy Core 0.2.0 compatibility fixture | `--kind bundle --core-version 0.2.0` |
| `home/adjust-inventory.action.json` | Home write Action request | `--kind action` |
| `home/adjust-inventory.result.json` | Successful result matching the request | `--kind result --request` |
| `home/invalid/missing-family.json` | Home Item without a family relation | Must fail |
| `agent/action-request.json` | Core Action request | `--kind action` |
| `agent/connection.json` | Agent connection with hash-only token metadata | `--kind agent-connection` |
| `agent/grant.json` | Family Grant with read/write scopes | `--kind agent-grant` |
| `agent/tool-descriptor.json` | Read-only Tool Descriptor | `--kind tool-descriptor` |
| `agent/tool-result.json` | Partial Tool Result | `--kind tool-result` |
| `agent/provider-capability.json` | Provider capability profile | `--kind provider-capability` |
| `agent/fallback-admission.json` | Admitted read-only fallback | `--kind fallback-admission` |
| `agent/time-context.json` | Trusted server time context | `--kind time-context` |
| `agent/skill-manifest.json` | Read-only Skill Manifest | `--kind skill-manifest` |
| `core/memory-record.json` | Core Memory record | `--kind memory` |
| `core/event-record.json` | Core Event record | `--kind event` |
| `core/evidence-record.json` | Evidence supported by an image region | `--kind evidence` |
| `core/asset.json` | Content-addressed Asset | `--kind asset` |
| `core/region.json` | Stable Region inside an Asset | `--kind region` |
| `core/embedding-reference.json` | Embedding Reference | `--kind embedding` |
| `core/embedding-text.json` | Text embedding for an object name | `--kind embedding` |
| `core/embedding-read-scope.json` | Pre-ranking embedding read scope | `--kind embedding-read-scope` |
| `core/embedding-index-task.json` | Failed vector rebuild task with a canonical Embedding Identity hash | `--kind embedding-index-task` |
| `core/sync-conflict.json` | Deferred field-level synchronization conflict | `--kind sync-conflict` |
| `core/asset-deletion-task.json` | Deletion blocked by an active Asset reference | `--kind asset-deletion-task` |
| `core/approval-record.json` | Exact-input aggregate approval | `--kind approval-record` |
| `core/approval-payload.json` | Canonical payload bound by an approval | `--kind approval-binding --approval-payload ...` |
| `core/approval-context.json` | Required environment/scope/business-date context for complete binding | `--kind approval-binding --approval-context ...` |
| `home/memory-record.json` | Home Memory Profile record | `--kind memory` |
| `home/query-request.json` | Read-only Home query request | `--kind query-request` |
| `home/query-result.json` | Result distinguishing current state, observation, memory, and similarity sources | `--kind query-result` |
| `home/observation.json` | Visual item observation with Asset/Region evidence | `--kind observation` |
| `home/observation-manual.json` | Manual confirmation without a fabricated Asset | `--kind observation` |
| `home/reminder.json` | User attention reminder | `--kind reminder` |
| `home/inventory-read-scope.json` | Server-side inventory read scope | `--kind inventory-read-scope` |
| `home/event-audit.json` | Home audit Event | `--kind event` |
| `home/event-relation.json` | Event targeting a stable Relation ID | `--kind event` |
| `home/same-name-spaces.json` | Same-name, different-ID spaces in one family | `--kind bundle` |
| `home/invalid/memory-using-storage.json` | Object location projection mixed into Memory | Must fail |
| `home/invalid/partial-not-found.json` | Incomplete query falsely claiming `NOT_FOUND` | Must fail |
| `home/invalid/observation-visual-without-asset.json` | Visual observation missing required media | Must fail |

## Usage Boundaries

- Names, timestamps, and permission rules are demonstration data only.
- `household.json` is an object-collection fixture, not an `.amo` Package.
- Schema and baseline Validator success do not prove real authorization, transactions, idempotency, or migration correctness.
- Unknown extensions may be preserved as data but must not be executed.
- Invalid examples must be rejected by automated tests. Do not remove their invalid structure merely to make validation pass.
- Profile examples target the Draft `amo.home 0.2.0` proposal and do not mean the current `extension.json` has released that version.
