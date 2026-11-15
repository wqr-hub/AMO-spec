# Home Memory Profile

- 状态：Draft
- 建议版本：`amo.home 0.2.0`
- Core 记录：[memory.schema.json](../../../schemas/core/memory.schema.json)
- Home 覆盖：[memory.schema.json](../../../schemas/extensions/home/memory.schema.json)

## 1. 目的

家庭记忆保存偏好、习惯、位置说明和家庭规则，供未来推理引用。它不保存当前库存，不替代 State，也不生成 `LOCATED_IN` 关系。

## 2. 数据放置

通用 Memory 记录使用 Core 配套 Schema。家庭分类放在：

```text
extensions["amo.home"]
```

示例字段：

| 字段 | 说明 |
|---|---|
| `profile_version` | Profile 草案版本 |
| `memory_kind` | PREFERENCE、HABIT、LOCATION_NOTE 或 HOUSEHOLD_RULE |
| `family_object_id` | 家庭数据边界稳定 ID |
| `subject_object_ids` | 可选的主题对象 |
| `location_context.space_object_id` | 历史位置说明中的空间引用，不是当前关系 |

`extensions["amo.home"].storage` 只属于 Home 对象的位置投影，不能用于 Memory。出现该字段应视为模型混用并拒绝写入。

## 3. 确认与生命周期

- `PROPOSED`：模型或系统候选，未获得用户确认。
- `CONFIRMED`：由可信主体确认，必须保留确认主体和时间。
- `REJECTED`：明确拒绝的候选，不等于删除历史记录。
- `WITHDRAWN`：用户撤回或隐私撤回，应停止召回和共享分发。
- `EXPIRED`：现实有效期结束。
- `DELETED`：记录逻辑删除；实际物理清除由隐私政策决定。

不能把内部数据库的 `approved/rejected/active` 原样冻结为 AMO 枚举。适配器必须给出映射和不可映射项。

## 4. 来源与共享

- Memory 应保留来源对象、Event、Evidence 或用户表达。
- 内容哈希可用于去重提示，但不能作为 `memory_id`。
- 相同文本不必然是同一条记忆；家庭、主体、时间和确认上下文可能不同。
- “帮我记”是否默认共享由家庭策略决定，不能成为 Core 或 Home 默认授权规则。
- 共享召回必须重新评估访问策略；撤回共享应清理共享检索和附件访问。

## 5. 查询边界

记忆列表和检索是只读操作。只有明确的写入请求、可信 Actor 和授权通过后才能保存或修改记忆。

位置记忆示例：“牛奶通常在上层”。这是历史陈述，不是“牛奶现在位于上层”。在回答中应标注为已确认记忆，而不是当前对象状态。

## 6. 未决问题

- Memory 是否应拥有独立版本和 Action 目标寻址。
- 家庭记忆是否需要独立共享范围字段，还是完全依赖可信 Policy。
- 内容相同但来源不同的多条记忆如何合并、并列或提示冲突。
- 撤回后保留的最小审计信息与隐私删除期限。
