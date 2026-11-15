# AMO Companion Record Schemas

- 状态：Draft
- 适用 Core：0.2.0
- 相关 RFC：[RFC-0003](../proposals/RFC-0003-domain-extension.md)、[RFC-0004](../proposals/RFC-0004-package-format.md)、[RFC-0006](../proposals/RFC-0006-synchronization.md)、[RFC-0007](../proposals/RFC-0007-security-trust.md)、[RFC-0008](../proposals/RFC-0008-home-0.2-profiles.md)

## 1. 目的与边界

Core V0.2.0 的主对象模型已经定义引用字段，但 Evidence、Event、Memory 和 Embedding 的独立记录结构尚未全部定稿。本文为这些配套记录提供可评审的 Draft Schema 约束，重点解决：

- 稳定记录身份。
- 来源、确认、生命周期和时间分离。
- 对象、关系、Asset 与 Region 的显式引用。
- 未知字段保留。
- 记录不是 Core Object、不是 Action，也不能绕过授权。

本文不提升 Core 版本，不要求 `amo.home 0.1.0` 实现全部记录类型，也不定义 Package 归档、传输或同步算法。Schema 通过只表示结构与有限语义一致。

## 2. 通用原则

- 记录类型 **MUST** 使用稳定标识符；内容哈希、显示文本和数据库行号不能自动成为记录身份。
- 记录中的扩展文本、模型输出和引用资源都按数据处理，不能被自动执行为指令。
- 未知字段和未知扩展在读取、迁移和再导出时 **MUST** 尽可能保留。
- 逻辑删除、隐私撤回、访问撤回和同步墓碑是不同概念，不得只用一个布尔值表达。
- 时间必须区分事件发生或现实有效时间与系统记录时间。
- 记录引用只能指向明确声明的对象、关系、记录或 Asset/Region；未经定义不能复用仅允许 `object_id` 的字段。

## 3. Memory

Schema：[`schemas/core/memory.schema.json`](../schemas/core/memory.schema.json)

Memory 保存未来推理可使用的持久上下文，不等于当前 State、库存或 Event 历史。

| 字段 | 说明 |
|---|---|
| `memory_id` | 稳定记忆身份 |
| `memory_type` | Core 级记忆分类，例如 FACT、PREFERENCE、HABIT |
| `scope` | 记忆适用边界，例如 USER、FAMILY、OBJECT |
| `content` | 结构化记忆内容 |
| `related_object_ids` | 明确关联对象 |
| `related_event_ids` / `related_evidence_ids` | 来源或关联记录 |
| `provenance` | 来源类型、来源记录、可选模型信息 |
| `confirmation` | PROPOSED、CONFIRMED 或 REJECTED，及可信确认主体/时间 |
| `validity` | 现实有效区间 |
| `lifecycle` | ACTIVE、WITHDRAWN、EXPIRED 或 DELETED |
| `extensions` | 领域 Profile 载荷 |

`confirmation.status=CONFIRMED` 必须包含确认主体和确认时间。模型置信度不能替代用户确认。`lifecycle.status=WITHDRAWN` 或 `DELETED` 必须记录发生时间；隐私撤回不能自动等同业务对象删除。

Home 的家庭分类和范围规则见 [Memory Profile](../extensions/home/profiles/memory-profile.md)。在 Profile 被接受前，不得新增 `amo.home:MEMORY` 对象类型来复制同一记录。

## 4. Evidence

Schema：[`schemas/core/evidence.schema.json`](../schemas/core/evidence.schema.json)

Evidence 保存支持观察、推断或状态声明的来源信息。Evidence 记录的是声明与来源，不会因为模型置信度高就自动成为已确认状态。

| 字段 | 说明 |
|---|---|
| `evidence_id` | 稳定证据身份 |
| `evidence_type` | 观察、用户确认、AI 推断、传感器或外部来源等分类 |
| `source` | 来源类型，以及适用的记录、Asset 或 Region 引用 |
| `claim` | 被支持的字段、值或对象引用 |
| `confidence` | 可选置信度；未定义校准时不能解释为通用概率 |
| `model` | 可选模型身份和版本 |
| `valid_time` / `recorded_at` | 现实有效区间与记录时间 |

AI 推断、用户确认和已提交状态必须保持可区分。Evidence 中的文本或引用不能成为绕过授权的执行指令。

## 5. Event

Schema：[`schemas/core/event.schema.json`](../schemas/core/event.schema.json)

Event 描述已经发生的事实。Event 可以记录对象、关系或系统目标，但其身份与目标对象身份独立。

| 字段 | 说明 |
|---|---|
| `event_id` | 稳定事件身份 |
| `event_type` | 命名空间事件类型 |
| `target` | 明确目标类型和稳定 ID |
| `actor` | 可信执行或记录主体 |
| `changes` | 字段路径、变化类型及可选前后值 |
| `object_version_before` / `object_version_after` | 适用时的对象状态版本 |
| `action_id` / `correlation_id` | Action 与跨记录关联 |
| `occurred_at` / `recorded_at` | 发生时间与记录时间 |

Event 不应因向量生成、索引重建或 UI 投影而推进业务对象版本。私密变更是否进入共享时间线由 Home/应用策略决定，但脱敏记录不得泄露被撤回的名称、图片、记忆正文或附件引用。

现有 Core 示例使用 `timestamp`；新的独立记录 Schema 使用更明确的 `occurred_at` 与 `recorded_at`。两者映射必须在迁移或兼容适配器中显式声明。

## 6. Asset 与 Region

Schema：

- [`schemas/core/asset.schema.json`](../schemas/core/asset.schema.json)
- [`schemas/core/region.schema.json`](../schemas/core/region.schema.json)

Asset 表示内容寻址的媒体或文件。Region 表示 Asset 内的稳定区域，不是 Core Object，也不能无条件放入仅允许 `object_id` 的 Core Relation。

当前草案使用：

- `content_hash` 声明算法和值。
- `content_reference` 声明可解析资源位置。
- `coordinate_system` 声明坐标类型、原点、轴方向和单位。
- `bbox` 使用 `x_min`、`y_min`、`x_max`、`y_max`，当前测试 Profile 采用 0–1 normalized 坐标。

坐标转换、旋转、多页媒体、视频时间轴和包内资源缺失仍待 Package/Agent 规范解决。实现不得把某个应用的 0–1000 像素约定直接当成跨实现默认值。

图像中的一个 Region 或整张图片都不等于物品身份。Region 与对象关联必须使用显式记录或已定义 Profile 引用。

## 7. Embedding Reference

Schema：[`schemas/core/embedding-reference.schema.json`](../schemas/core/embedding-reference.schema.json)

Embedding Reference 保存检索向量与来源、模型和存储的关联，不是对象的权威状态。

必须能够区分：

- 向量来源是对象、Asset 还是 Region。
- 模型、版本、模态、维度、距离度量和预处理。
- 向量空间、内容摘要和来源版本。
- 可用索引、需重建、过期或无效状态。
- 外部向量引用与记录元数据。

相同维度不表示兼容。模型不可用、重建失败或索引未同步都不能证明来源对象不存在。

## 8. 安全与迁移

- 记录身份不能由内容哈希替代；文本相同不必然是同一条 Memory。
- 记录导入前必须检查身份冲突、未知扩展、引用和大小限制。
- 撤回共享后必须传播到共享检索索引、附件访问和时间线投影，但不必删除实体本身。
- 迁移报告应分别记录对象、关系、独立记录、未解析引用、未知字段和数据损失。
- `.amo` Package 如何封装这些记录仍由 [RFC-0004](../proposals/RFC-0004-package-format.md) 决定。

## 9. 完成门槛

本文转为 Accepted 前至少需要：

1. Memory、Event、Asset、Region 和 Embedding Reference 的跨实现 fixture。
2. Home、Package、Agent、Sync 与 Security 的字段归属一致。
3. 验证器覆盖结构、条件字段和已知语义。
4. 撤回、删除、墓碑、重建和未知记录保真的行为测试。
5. 明确的 Schema 版本与兼容策略。
