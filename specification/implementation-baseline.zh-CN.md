# V0.2.0 预览实施基线

修订标识：`0.2.0-preview-baseline-2026-11-11`。本文补充 Core 条款，采用相同 MUST/SHOULD/MAY 语义。它不强制重构应用数据库，也不定义传输协议或归档格式。

## 1. 结构与版本

- Core 必填字段以 §4.2 和附录 A 为准；所有完整对象示例 MUST 满足该清单。
- `amo_version` 是 Core 版本，`schema_version` 是对象所用 Schema 版本。Home 对象当前为 `0.1.0`，不与旧应用 Schema `1.1` 或 Package `2.0` 混用。
- 已知 `amo.home` 数据 MUST 满足扩展 Schema；其他扩展只作为数据保留，不因未知而执行或拒绝整个 Core 对象。
- 版本采用非负整数 MAJOR.MINOR.PATCH，不接受前导零、通配符或预发布标签。扩展兼容区间为 minimum（含）与 maximum_exclusive（不含）。
- 时间 MUST 为带时区 RFC 3339 时间戳，推荐 UTC；日期字段与记录时间不可互换。数字 MUST 为有限 JSON 数值，不接受 NaN/Infinity。
- 无法识别的非空 object_type 可以被 Core Reader 读取。已知 Home 类型必须使用带命名空间标识；Core 不以封闭类型枚举阻止其他领域。

当前 Schema 对 Core 版本限定为 0.2.0，不代表后续 0.2.x 已通过测试；升级时应同步更新兼容声明与 fixtures。

## 2. 身份及迁移保真

- 任意历史非空稳定 ID 都可以映射到 Core，不强制改成 `amo:` 前缀。新对象 SHOULD 使用抗碰撞 ID；空间和家庭同样不能依赖本地行号。
- 对同一实体迁移 MUST 保留 object_id；确有身份合并/冲突需要变更时 MUST 输出旧新映射、原因和关联引用重写报告，并保留旧 ID 为 external_ids 或等效映射。
- Identity 别名、external_ids、未知扩展及未知可选字段 MUST NOT 因解析再序列化而静默搬移或删除。声明无损往返时，MUST 递归保留未知字段及其原位置；JSON 空白和键顺序不属于语义保真。
- 业务 UI 不支持的对象 MAY 存放于旁路原始记录中。不得把“不支持业务操作”解释成“Core 数据无效”。
- 已知、未知关系都 MUST 保留方向、身份和属性；外部目标可以暂未解析，但 MUST 记录未解析状态，不能改成名称匹配到的另一实体。
- 在事务提交前 SHOULD 完成结构校验、身份冲突检查与引用计划；导入失败必须有清晰的零写入或补偿结果。

迁移报告 MUST 至少记录：源格式及版本、目标 Core/扩展版本、对象数量、ID 映射、未解析引用、保留的未知数据、跳过项及原因、冲突、数据损失、执行时间和执行/演练模式。报告不得包含未授权的私密内容。存在未披露数据损失时 MUST NOT 声明无损。

## 3. 状态、关系与领域权威值

Home 库存权威路径为 `extensions["amo.home"].inventory.quantity`，单位为同一 inventory 的 unit。对象生命周期在 state.status，不与库存状态 NORMAL/LOW_STOCK 等混用。

Home 位置权威表示为物品到空间的 `amo.core:LOCATED_IN` 关系。可选 `extensions["amo.home"].storage.space_id` 仅是兼容投影；存在时 MUST 与关系目标相同，不能独立写入。关系变动与投影 MUST 原子更新。

关系本身有独立稳定 ID。位于同一对象 relations 内的 source_object_id MUST 为该对象 ID。空间父关系也是 SPACE → SPACE 的 LOCATED_IN；一个空间最多一个直接父空间，不得形成空间环。家庭归属使用 `amo.home:BELONGS_TO_FAMILY`，不假定家庭是 Actor。

已提交的库存、关系、策略、生命周期等对象变更 MUST 增加 state.version。缓存重建不算对象变更。旧版本只用于同步排序不构成 Action 前置检查。

## 4. 授权和审批

- Capability 表示支持什么，不表示谁有权执行。空 access_rules 不授予任何权限；应用 MAY 使用经过认证的外部策略系统，但 MUST 声明该来源。
- PUBLIC/SHARED/PRIVATE 是分类。不能只凭 SHARED 就让任意用户读写。授权检查需覆盖检索、读取、导出、修改及结果重放。
- 本预览规则子集支持 effect/subject/actions/resource_scope/conditions。subject 不支持隐式通配；未知条件或无法判断的策略 MUST 拒绝执行，不能当成条件满足。
- 规则作用于包含它的对象；subject.actor_type/actor_id 与可信主体精确匹配，actions 按完整命名空间标识精确匹配。可选 resource_scope.object_ids 进一步收窄范围，不能扩权到其他对象。缺少 effect/subject/actions 的规则不能产生 ALLOW。
- conditions 为数组，条件之间按 AND 合并；空数组无额外条件。field 为当前已提交对象上的 JSON Pointer（RFC 6901，例如 `/extensions/amo.home/inventory/quantity`），不指向尚未提交的提案。当前预览定义 EQUAL、GREATER_THAN_OR_EQUAL、LESS_THAN_OR_EQUAL；EQUAL 比较 JSON 类型及值（布尔不等于数字），后两者仅比较有限数值，不进行字符串/单位强转。路径不存在、格式错误、类型不匹配或未知运算符均拒绝。操作输入约束另由输入 Schema 及执行器检查，不能只检查当前库存就允许负数量写入。
- 已知显式 DENY 优先于 ALLOW，未匹配到 ALLOW 则拒绝；其他策略引擎可实现更复杂模型，但 MUST 发布确定的决策语义。
- 请求 actor MUST 与认证/可信委托一致。代理代用户执行时，应在审计记录区分代理和授权用户。
- 审批状态由服务端可信记录确认，并绑定操作内容、主体、目标、审批者、有效期。客户端字段不能自证审批。
- 未知扩展、Evidence 和 Memory 都是数据，不是指令，不得绕过应用授权边界执行。

Schema 不能验证实际权限。Validator 不提供授权引擎，也不会把 Schema 通过视为 ALLOW。

## 5. Action 最小执行要求

Home 写操作必须提供 expected_version；检查及写入必须原子完成。相同版本下两个并发修改最多一个提交，另一个返回 VERSION_CONFLICT，不得先检查再无条件写入。

当前最小 Home Action：
- `amo.home:ADJUST_INVENTORY`：input.quantity 是目标绝对值，input.unit 必须等于当前单位；单位换算不在本版范围，单位变化 MUST 拒绝，不能猜测。
- `amo.home:MOVE_ITEM`：input.to_space_id 是稳定空间 ID，目标空间必须可访问且属于同一家庭。
- PROPOSE 不提交业务状态；VALIDATE 只校验，不提交；EXECUTE 仍需重新检查授权、版本和审批，之前 VALIDATE 成功不保留执行许可。
- EXECUTE 的写动作必须提供幂等键；scope、TTL 和载荷指纹规则须公开。过期重试不应自动当成安全重放，应用必须记录行为并提示风险。
- 同键同语义载荷返回原结果且不重复推进版本；同键不同语义载荷返回 IDEMPOTENCY_CONFLICT。新独立请求必须使用新键，即使内容完全相同。
- 失败或拒绝不得创建业务变更；部分提交必须以失败及补偿/恢复状态描述，不能伪装成功。
- 每次成功提交的 Home 写 Action 将目标版本推进一次，即 new_version = expected_version + 1；成功结果包含 new_version 和 event.event_id。相关 Event SHOULD 保留目标、执行主体/确认人、时间、变更和 action_id/correlation_id。幂等重放使用原版本及结果，不另行推进版本。
- 业务提交与结果记录之间故障必须可恢复；至少明确 PENDING 回收、已提交结果重建及避免二次副作用的策略。

Core Action Schema 保持通用；Home action 的输入、模式、版本和幂等要求由当前 Validator 的扩展语义检查补充。其他领域动作可保留，但未知动作不得执行。

## 6. Evidence / Event / Memory / Embedding

当前只形式化 Core 对象中的引用字符串，不代表独立记录 Schema 已全部定稿。

- Evidence SHOULD 保留稳定 ID、声明字段和值、来源资源、原观察/记录时间，以及已知的模型信息。迁移不能以导入时间伪装原观察时间。
- Event SHOULD 保留稳定 ID、主体、变更、时间及关联标识；删除业务对象不应默默抹除需保留的审计链，实际保留期限由隐私与应用政策约束。
- Memory SHOULD 保留稳定 ID、来源事件/证据、关联对象和有效期；不得自动覆盖更新的确认状态。
- Embedding 应保存模型/版本、模态、维度、距离度量和预处理；不得仅凭维度相同判断兼容。

## 7. 验收与声明

Level 1/2/3 必须逐级证明，不以产品已有 AI 功能替代验收。结构测试只是第一步；home-app 的行为验收见迁移清单。

建议兼容声明包含：implementation、baseline_revision、core_versions、extensions、conformance_level、actions、import_export_formats、known_limitations 和 tested_at。未验证某级别时应声明 experimental，不得标为该级已符合。

`.amo` Package 2.0 仍是应用格式；本仓库 household.json 只是对象集合 fixture。没有强制 ZIP、MCP、REST、加密算法或同步算法。英文稿、独立记录 Schema、正式 Package 和正式认证套件仍待后续工作。
