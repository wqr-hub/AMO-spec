# Home Query Profile

- 状态：Draft
- 建议版本：`amo.home 0.2.0`
- Schemas：

- [query-request.schema.json](../../../schemas/extensions/home/query-request.schema.json)
- [query-result.schema.json](../../../schemas/extensions/home/query-result.schema.json)

## 1. 目的

Home Query 定义家庭空间内容、物品位置和物品搜索的只读业务语义。查询不创建、不更新对象，也不保留执行许可。

## 2. 请求

请求至少应表达：

- 稳定查询身份。
- 查询类型：`SPACE_CONTENTS`、`ITEM_LOCATION` 或 `ITEM_SEARCH`。
- 稳定空间 ID，而不是空间名称。
- `DIRECT` 或 `RECURSIVE` 范围。
- 生命周期、库存和分页约束。
- 适用时的观测时间或对象版本。

可信租户、家庭、Actor 和授权范围不放在可由客户端自证的请求字段中。实现必须从认证和策略上下文取得。

## 3. 结果来源

结果必须区分：

| 来源 | 含义 |
|---|---|
| `CURRENT_STATE` | 当前已提交对象、库存或关系 |
| `CONFIRMED_MEMORY` | 用户确认的历史记忆 |
| `SIMILARITY_CANDIDATE` | 模型或向量相似候选，不是精确命中 |

每个结果项应声明匹配性质 `EXACT`、`SIMILAR` 或 `MEMORY`，并尽可能附带对象版本和观测时间。

## 4. 完整性与未命中

结果必须区分：

- `FOUND`：找到符合条件的结果。
- `NOT_FOUND`：在完整且已授权范围内未找到。
- `NOT_AUTHORIZED`：当前 Actor 无权确认是否存在。
- `NOT_SYNCED`：相关数据尚未同步完整。
- `UNKNOWN`：无法确定结果。

`PARTIAL` 结果必须列出部分原因，例如未同步、授权过滤、索引过期或未解析引用。授权范围之外未命中不能表述为“家里不存在”。

## 5. 候选能力

未来可注册的候选名称包括空间内容查询、物品寻物和库存搜索，但必须先稳定输入/输出、授权条件和结果完整性语义。不得把 `inventory.category_summary`、`memory.list` 等 UI 卡片 ID 或中文意图正则直接写成标准能力。

## 6. 未决问题

- 查询能力是一个通用能力还是多个细粒度能力。
- 分页游标、观测快照和对象版本的一致性保证。
- 相似候选的阈值、模型和重建状态如何暴露。
- 递归空间范围是否沿用 LOCATED_IN，以及未解析空间如何处理。
