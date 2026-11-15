# Schemas

当前 Schema 分为稳定预览结构、Draft 配套记录和 Draft Home Profiles。所有 `$ref` 使用本地 JSON Pointer，`$id` 中的 `amo.local` 仅表示离线预览。

## Core

| Schema | 状态 | 用途 |
|---|---|---|
| `core/object.schema.json` | Public Preview | Core Object 封套 |
| `core/action-request.schema.json` | Public Preview | Action Request |
| `core/action-result.schema.json` | Public Preview | Action Result |
| `core/memory.schema.json` | Draft | 独立 Memory |
| `core/evidence.schema.json` | Draft | 独立 Evidence |
| `core/event.schema.json` | Draft | 独立 Event |
| `core/asset.schema.json` | Draft | 内容寻址 Asset |
| `core/region.schema.json` | Draft | Asset Region |
| `core/embedding-reference.schema.json` | Draft | Embedding 元数据与引用 |

## Home

| Schema | 状态 | 用途 |
|---|---|---|
| `extensions/home.schema.json` | Public Preview 0.1.0 | Home 对象载荷 |
| `extensions/home/memory.schema.json` | Draft 0.2.0 Profile | Home 记忆分类 |
| `extensions/home/query-request.schema.json` | Draft 0.2.0 Profile | 只读 Query 请求 |
| `extensions/home/query-result.schema.json` | Draft 0.2.0 Profile | Query 来源与完整性 |
| `extensions/home/observation.schema.json` | Draft 0.2.0 Profile | Asset/Region 物品观察 |

`schemas/agent/` 和 `schemas/package/` 在正式 Schema 出现前不建立空占位目录。相关草案见 [AMO-Agent.md](../specification/AMO-Agent.md)、[AMO-Package.md](../specification/AMO-Package.md)和 [AMO-Records.md](../specification/AMO-Records.md)。
