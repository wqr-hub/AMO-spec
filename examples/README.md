# 示例索引

示例用于结构校验、互操作讨论和回归测试，不是正式 Package、传输格式或生产配置。

| 路径 | 内容 | Validator |
|---|---|---|
| `core/object.json` | 最小完整 Core 对象 | `--kind object` |
| `core/invalid/missing-policy.json` | 缺少必填字段的无效对象 | 应失败 |
| `home/household.json` | Family、Space、Item 集合 | `--kind bundle` |
| `home/adjust-inventory.action.json` | Home 写 Action 请求 | `--kind action` |
| `home/adjust-inventory.result.json` | 与请求匹配的成功结果 | `--kind result --request` |
| `home/invalid/missing-family.json` | 缺少家庭关系的 Home Item | 应失败 |
| `agent/action-request.json` | Core Action 请求 | `--kind action` |
| `core/memory-record.json` | Core Memory 记录 | `--kind memory` |
| `core/event-record.json` | Core Event 记录 | `--kind event` |
| `core/evidence-record.json` | 图像区域支持的 Evidence | `--kind evidence` |
| `core/asset.json` | 内容寻址 Asset | `--kind asset` |
| `core/region.json` | Asset 内的 Stable Region | `--kind region` |
| `core/embedding-reference.json` | Embedding Reference | `--kind embedding` |
| `home/memory-record.json` | Home Memory Profile 记录 | `--kind memory` |
| `home/query-request.json` | 只读 Home 查询请求 | `--kind query-request` |
| `home/query-result.json` | 区分当前状态、记忆和相似来源的结果 | `--kind query-result` |
| `home/observation.json` | Asset/Region 物品观察 | `--kind observation` |
| `home/event-audit.json` | Home 审计 Event | `--kind event` |
| `home/event-relation.json` | 以稳定 Relation ID 为目标的事件 | `--kind event` |
| `home/same-name-spaces.json` | 同家庭同名但不同 ID 的空间 | `--kind bundle` |
| `home/invalid/memory-using-storage.json` | 把对象位置投影混入 Memory | 应失败 |
| `home/invalid/partial-not-found.json` | 不完整的查询宣称 NOT_FOUND | 应失败 |

## 使用边界

- 数据中的名称、时间和权限规则仅用于演示。
- `household.json` 是对象集合测试夹具，不是 `.amo` Package。
- 示例通过 Schema 和静态 Validator 不代表真实授权、事务、幂等或迁移正确。
- 未知扩展可以作为数据保留，但不得执行。
- 无效示例应被自动化测试拒绝；不要为了“通过校验”删除其错误结构。
- Profile 示例目标为 `amo.home 0.2.0` 草案，不表示当前 `extension.json` 已发布该版本。
