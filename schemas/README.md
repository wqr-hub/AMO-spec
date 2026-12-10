# Schemas

Schemas are grouped into preview structures, Draft companion records, and Draft Home Profiles. All `$ref` values use local JSON Pointers. The `amo.local` `$id` host marks offline preview schemas.

## Core

| Schema | Status | Purpose |
|---|---|---|
| `core/object.schema.json` | Public Preview | Core Object envelope |
| `core/action-request.schema.json` | Public Preview | Action Request |
| `core/action-result.schema.json` | Public Preview | Action Result |
| `core/memory.schema.json` | Draft | Independent Memory |
| `core/evidence.schema.json` | Draft | Independent Evidence |
| `core/event.schema.json` | Draft | Independent Event |
| `core/asset.schema.json` | Draft | Content-addressed Asset |
| `core/region.schema.json` | Draft | Asset Region |
| `core/embedding-reference.schema.json` | Draft | Embedding metadata and reference |
| `core/embedding-read-scope.schema.json` | Draft | Pre-ranking vector retrieval scope |
| `core/embedding-index-task.schema.json` | Draft | Durable vector index rebuild or deletion task |
| `core/sync-conflict.schema.json` | Draft | Field-level synchronization conflict record |
| `core/asset-deletion-task.schema.json` | Draft | Reference-protected Asset deletion task |
| `core/approval-record.schema.json` | Draft | Exact-input approval record |
| `core/approval-context.schema.json` | Draft | Required caller-supplied environment, scope, and business-date binding context |

## Home

| Schema | Status | Purpose |
|---|---|---|
| `extensions/home.schema.json` | Public Preview 0.1.0 | Home object payload |
| `extensions/home/memory.schema.json` | Draft 0.2.0 Profile | Home memory classification |
| `extensions/home/query-request.schema.json` | Draft 0.2.0 Profile | Read-only Query request with observation filters |
| `extensions/home/query-result.schema.json` | Draft 0.2.0 Profile | Current, observation, memory, and similarity sources with completeness |
| `extensions/home/observation.schema.json` | Draft 0.2.0 Profile | Visual, manual, device, and system item observations |
| `extensions/home/reminder.schema.json` | Draft 0.2.0 Profile | User attention and reminder lifecycle |
| `extensions/home/inventory-read-scope.schema.json` | Draft 0.2.0 Profile | Family, visibility, lifecycle, and quantity read scope |

## Agent

| Schema | Status | Purpose |
|---|---|---|
| `agent/agent-connection.schema.json` | Draft | Authenticated Agent connection and token metadata |
| `agent/agent-grant.schema.json` | Draft | Family/resource Grant with explicit scopes |
| `agent/tool-descriptor.schema.json` | Draft | Registered Tool contract |
| `agent/tool-result.schema.json` | Draft | Structured Tool outcome |
| `agent/provider-capability.schema.json` | Draft | Runtime capability and execution modes |
| `agent/fallback-admission.schema.json` | Draft | Fail-closed Agent fallback decision |
| `agent/time-context.schema.json` | Draft | Trusted server time and timezone context |
| `agent/skill-manifest.schema.json` | Draft | Tool/knowledge/scope manifest for Skills |

No empty `schemas/package/` directory exists before a formal Package schema. See [AMO-Agent.md](../specification/AMO-Agent.md), [AMO-Package.md](../specification/AMO-Package.md), and [AMO-Records.md](../specification/AMO-Records.md).

`core/object.schema.json` accepts Core `0.2.0` and `0.2.1` for read compatibility. Use `tools/validator/validate.py --core-version` when an exact version must be asserted. The legacy fixture is `examples/home/household-0.2.0.json`.
