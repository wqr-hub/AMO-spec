# RFC-0008：amo.home 0.2.0 Optional Profiles

- 状态：Draft
- 优先级：P0
- 相关条款：Core §12、§13、§14、§15、§20
- 来源：2026-11-15 参考实现反馈盘点。原始材料由维护者在本地内部规划区保存，不随公开仓库发布。

## 摘要

home-app 的家庭记忆、空间查询、时间线、图像区域、向量兼容和多端撤回经验已超出 `amo.home 0.1.0` 最小集合。本 RFC 提议以可选 Profiles 扩展 Home，而不把家庭应用的所有产品行为、模型或 UI 字段写入 Core。

## 版本策略

- Core 保持 `0.2.0`。
- `amo.home 0.1.0` 继续有效，不修改既有对象类型、库存权威值、关系规则和两个写 Action。
- 提案中的 Profile 目标版本为 `amo.home 0.2.0`，当前所有 Schema 和文档均标记 Draft。
- 在 Profile 输入/输出、授权和迁移测试稳定前，不更新 `extension.json`，不改 `tested_core_versions`，不新增正式注册能力。
- 发布时必须保留 0.1.0 fixtures，并声明支持 Profile 子集。

## Profile A：Memory

建议使用 Core 独立 Memory 记录，家庭分类放在 `extensions["amo.home"]`。

关键约束：

- 稳定 `memory_id` 和家庭范围。
- 区分模型候选、用户确认、拒绝、撤回、过期和删除。
- 位置说明是历史记忆，不生成实时 `LOCATED_IN`。
- `storage` 投影不得用于 Memory。
- 内容哈希只用于去重提示，不是身份。
- 列表和检索只读；写入需要明确授权。

文档：[Memory Profile](../extensions/home/profiles/memory-profile.md)

## Profile B：Query

建议定义只读查询请求/结果，覆盖空间内容、物品位置和物品搜索。

关键约束：

- 使用稳定空间 ID 和 DIRECT/RECURSIVE 范围。
- 结果区分当前状态、确认记忆和相似候选。
- 区分 FOUND、NOT_FOUND、NOT_AUTHORIZED、NOT_SYNCED 和 UNKNOWN。
- PARTIAL 结果必须给出原因。
- 查询不写入、不推进版本，也不保留执行许可。

文档：[Query Profile](../extensions/home/profiles/query-profile.md)

## Profile C：Observation

建议定义 Asset/Region/Observation 的家庭物品观察规则。

关键约束：

- Asset 内容寻址，Region 使用显式坐标系统和稳定 ID。
- Region 不是 Core Object，不能伪装成仅允许 object ID 的关系。
- 整图和区域名称不等于物品身份。
- 模型候选与用户确认分离。
- Embedding 记录保留模型、预处理、维度和可用状态。

文档：[Observation Profile](../extensions/home/profiles/observation-profile.md)

## 跨领域分配

| 主题 | 归属 |
|---|---|
| 独立 Memory/Evidence/Event/Asset/Region/Embedding 封套 | [AMO Records](../specification/AMO-Records.md) |
| Package 资源、摘要、签名与导入事务 | [RFC-0004](RFC-0004-package-format.md) |
| Agent 发现、查询调用与长期任务 | [RFC-0005](RFC-0005-agent-interface.md) |
| 增量恢复、墓碑和撤回传播 | [RFC-0006](RFC-0006-synchronization.md) |
| 信任 Actor、共享撤回与隐私过滤 | [RFC-0007](RFC-0007-security-trust.md) |

## 迁移和测试

要求包括：

- 同一家庭不同空间可以同名且保持独立身份。
- 删除后同名重建获得新 ID，不按名称合并。
- 记忆与库存、当前位置和 Event 历史分离。
- 查询未授权或未同步时不能报告实体不存在。
- 撤回共享清理共享索引，但不把业务对象自动删除。
- 未知记录、未知字段、第三方 relation ID 和未解析引用可保真。
- 迁移报告分别统计对象、关系、独立记录、ID 映射和数据损失。

## 验收标准

1. `0.1.0` 现有测试保持通过。
2. 新 Record 和 Profile Schema 通过 Draft202012 检查。
3. 有效与无效 fixtures 覆盖同名空间、Memory 混用、Query 完整性。
4. Home、Package、Agent、Sync 与 Security 的引用方式一致。
5. 至少一个真实实现完成 Profile 子集往返并披露限制。
6. 未支持的 Profile 被保留或明确报告，不会导致整个 Core 对象拒绝。

## 未决问题

- Profile 是否通过 Manifest 声明，以及如何表达子 Profile。
- Memory 和 Observation 是否需要独立 Action 目标与版本。
- Query 能力粒度和分页/快照一致性。
- Asset/Region 坐标转换与包内资源完整性。
- `amo.home 0.2.0` 的发布门槛和向后兼容声明。
