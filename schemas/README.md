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

## Home

| Schema | Status | Purpose |
|---|---|---|
| `extensions/home.schema.json` | Public Preview 0.1.0 | Home object payload |
| `extensions/home/memory.schema.json` | Draft 0.2.0 Profile | Home memory classification |
| `extensions/home/query-request.schema.json` | Draft 0.2.0 Profile | Read-only Query request |
| `extensions/home/query-result.schema.json` | Draft 0.2.0 Profile | Query sources and completeness |
| `extensions/home/observation.schema.json` | Draft 0.2.0 Profile | Asset/Region item observation |

No empty `schemas/agent/` or `schemas/package/` directories exist before formal schemas. See [AMO-Agent.md](../specification/AMO-Agent.md), [AMO-Package.md](../specification/AMO-Package.md), and [AMO-Records.md](../specification/AMO-Records.md).
