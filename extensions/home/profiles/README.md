# amo.home Profiles 提案

- 状态：Draft
- 目标扩展版本：`amo.home 0.2.0`（建议，尚未发布）
- 相关 RFC：[RFC-0008](../../../proposals/RFC-0008-home-0.2-profiles.md)

Home Profiles 用于表达家庭领域可选能力，同时保持 `amo.home 0.1.0` 的 FAMILY、SPACE、ITEM_INSTANCE、库存、位置与写 Action 契约不变。

## Profile

| Profile | 文档 | 草案 Schema | 目的 |
|---|---|---|---|
| Memory | [memory-profile.md](memory-profile.md) | `schemas/extensions/home/memory.schema.json` | 家庭记忆分类、确认、撤回和范围 |
| Query | [query-profile.md](query-profile.md) | `schemas/extensions/home/query-request.schema.json`、`query-result.schema.json` | 只读空间内容、寻物和来源区分 |
| Observation | [observation-profile.md](observation-profile.md) | `schemas/extensions/home/observation.schema.json` | 图像 Asset/Region 与物品观察 |

## 支持模型

- Profile 是可选能力，不要求所有家庭应用实现聊天、图像识别或向量检索。
- 实现应声明支持的 Profile 和子集，而不是声称“完整 Home 0.2.0”。
- 旧 `0.1.0` Reader 可以保留未知 Profile 字段，但不能执行未知 Action 或把 Profile 数据当库存权威值。
- Profile 版本与 Core、对象 `schema_version`、应用 Package 和实现版本是不同版本轴。
- Profile 草案中的能力名称在输入、输出和授权规则稳定前不进入正式注册表。

## 核心语义

- 记忆不是库存，位置记忆不是实时 `LOCATED_IN`。
- 查询不是写入，查询结果必须区分当前状态、确认记忆和相似候选。
- 撤回共享不是删除实体；墓碑与访问撤回分别表达。
- 名称不是身份，同名空间不得按名称合并。
- 记录引用必须保留稳定 ID、方向、来源和未解析状态。
