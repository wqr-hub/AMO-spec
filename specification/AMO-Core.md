# AMO Core 核心规范 V0.2.0

> 状态：公开预览版。本文是仓库中唯一维护的 Core 规范正文；配套实施约束见 [V0.2.0 预览实施基线](implementation-baseline.zh-CN.md)。

## 公开预览版——面向 AI 管理对象的开放标准

- **文档状态：** 公开预览版 / 草案
- **版本：** 0.2.0
- **发布日期：** 2026-11-10
- **项目：** AMO — AI Managed Object（AI 管理对象）
- **规范类型：** 核心数据模型规范
- **许可协议：** 规范文档 CC BY 4.0；Schema、代码、测试与示例 Apache-2.0，详见 [`LICENSE`](../LICENSE)
- **仓库名称提案：** `amo-standard`
- **草案修订日期：** 2026-11-11（实施基线修订，不代表稳定版发布）
- **实施配套：** [实施基线](implementation-baseline.zh-CN.md)、[Home Extension](../extensions/home/README.md)。参考实现验收材料由维护者在本地内部规划区管理

本修订的条款、实施基线和 Schema 共同构成当前预览实施基线。Schema 只验证结构，不替代授权、并发、身份稳定性等行为要求；冲突时以条款及实施基线为准并修正 Schema。

---

# 1. 引言

## 1.1 什么是 AMO？

AMO（AI Managed Object，AI 管理对象）是一项开放标准，用于在 AI 应用和 Agent 系统中表示、理解、管理和交换现实世界中的对象及其相关数据。

AMO 旨在建立统一的对象模型，使不同应用、AI 模型和 Agent 能够理解同一个对象，而不依赖某个特定应用的内部数据库结构。

AMO 面向以下场景：

- AI 原生应用。
- AI Agent 和自主工作流。
- 个人与家庭数据管理。
- 企业信息系统。
- 工业设备与资产管理。
- 车辆与智能设备管理。
- 多模态对象识别与检索。
- 跨应用数据交换。

AMO 不是应用框架、数据库、AI 模型或 Agent 执行平台。

它定义的是 AI 管理的数据和对象所共同遵循的语义基础。

## 1.2 核心愿景

**让现实世界中的对象能够在不同 AI 系统之间被理解、管理和迁移。**

兼容 AMO 的系统应使 AI Agent 能够：

1. 发现可用对象及其类型。
2. 理解对象的身份和当前状态。
3. 理解对象之间的关系。
4. 判断对象支持哪些操作。
5. 评估某项操作是否获得授权。
6. 通过明确定义的契约执行获准操作。
7. 保留与对象相关的证据、事件和记忆。
8. 与其他兼容系统交换对象数据。

## 1.3 设计原则

### 通用对象模型

不同行业应能够使用共享的 Core 模型表示其所管理的实体。

### 领域可扩展性

行业特定信息应放在扩展中定义，而不应嵌入 Core 规范。

### 面向 AI 原生场景

数据模型应支持观察、推断、证据、记忆和多模态引用。

### 面向 Agent

对象应公开标准化能力，并支持结构化、经过授权的操作。

### 互操作性

不同实现应能够交换和解释 AMO 对象。

### 数据所有权

数据所有者应保留对访问、导出、可移植性和共享的控制权。

### 实现独立性

AMO 不规定特定数据库、编程语言、AI 模型、云服务提供商或 Agent 框架。

---

# 2. 范围与架构

## 2.1 规范范围

AMO V0.2 定义以下 Core 组件：

|组件|职责|
|---|---|
|Object（对象）|统一的受管理实体|
|Identity（身份）|稳定的对象身份|
|State（状态）|对象当前状态|
|Relation（关系）|对象之间的关系|
|Capability（能力）|对象支持的操作|
|Policy（策略）|访问与授权规则|
|Evidence（证据）|支持某项声明的信息|
|Event（事件）|历史变更和活动记录|
|Memory（记忆）|持久化上下文信息|
|Embedding Reference（向量引用）|AI 向量表示的引用|
|Domain Extension（领域扩展）|行业特定的对象定义|
|Action Contract（操作契约）|标准化的操作请求与结果|
|Versioning（版本管理）|Schema 与对象的演进|

## 2.2 三层架构

AMO 采用三层架构：

```text
+------------------------------------------------------+
|                  应用层                              |
|                                                      |
|  家庭应用 | 企业 | 车辆 | 工业                        |
|  医疗健康 | 工作流 | 个人 AI                         |
+------------------------------------------------------+
                         |
                         v
+------------------------------------------------------+
|              AMO 领域扩展                            |
|                                                      |
|  amo.home | amo.vehicle | amo.enterprise             |
|  amo.industrial | amo.healthcare | amo.workflow      |
+------------------------------------------------------+
                         |
                         v
+------------------------------------------------------+
|                  AMO Core                             |
|                                                      |
|  Object | Identity | State | Relation                |
|  Capability | Policy | Evidence | Event              |
|  Memory | Embedding Reference | Action               |
+------------------------------------------------------+
```

### AMO Core

定义通用对象语义和互操作规则。

### 领域扩展

针对特定行业定义额外的对象类型、属性、关系和能力。

### 应用与参考实现

在实际产品中实现 AMO Core 和选定的领域扩展。

## 2.3 规范边界

AMO Core 不定义：

- 数据库存储引擎。
- 身份认证提供商的具体实现。
- AI 模型架构或训练方法。
- 向量数据库实现。
- 用户界面设计。
- Agent 规划算法。
- 支付处理。
- 行业特定业务工作流。
- 网络传输要求。

这些内容可由应用或配套规范实现。

## 2.4 相关规范

AMO 标准预计将逐步演进为多个相互独立的规范：

|规范|范围|状态|
|---|---|---|
|AMO Core|通用对象模型|V0.2 公开预览版|
|AMO Domain Extension|行业特定扩展|提案阶段|
|AMO Agent|Agent 发现与交互|提案阶段|
|AMO Package|可移植数据包|提案阶段|
|AMO Security|安全与信任要求|提案阶段|
|AMO Synchronization|跨设备和跨系统同步|提案阶段|

本文档定义 Core 基础。本文引入 Action Contract 作为 Core 互操作机制，但不试图定义完整的 Agent 传输协议。

---

# 3. 规范性术语

本规范全文使用以下术语：

- **MUST（必须）**：符合规范的强制要求。
- **MUST NOT（不得）**：禁止事项。
- **SHOULD（应该）**：建议遵循，除非存在有记录的合理理由。
- **SHOULD NOT（不应该）**：不建议采用，除非存在有记录的合理理由。
- **MAY（可以）**：可选事项。
- **Object（对象）**：由 AMO 兼容系统管理的实体。
- **Actor（执行主体）**：执行某项操作的用户、Agent、应用或服务。
- **Extension（扩展）**：在特定命名空间下对 Core 模型进行的补充。
- **Action（操作）**：面向一个或多个对象的结构化操作请求。
- **Evidence（证据）**：支持某项观察、推断或状态声明的信息。
- **Event（事件）**：被记录的发生事项或状态变更活动。
- **Memory（记忆）**：用于理解对象或其环境的持久化上下文信息。

本公开预览版中的规范性措辞是供实现和评审使用的提案，并不表示所有要求都已通过正式标准流程最终确定。

---

# 4. Core 对象模型

## 4.1 对象定义

AMO Object 表示一个可识别的实体，AI 系统或应用能够对其进行理解或管理。

示例包括：

- 家庭物品。
- 车辆。
- 机器。
- 企业资产。
- 文档。
- 与个人相关的资源。
- 软件资源。
- 工作流实体。

每个 Core Object **MUST** 包含：

1. `amo_version`
2. `object_id`
3. `object_type`
4. `schema_version`
5. `identity`
6. `state`
7. `relations`
8. `capabilities`
9. `policy`
10. `created_at`
11. `updated_at`

扩展可以提供其他字段。

## 4.2 规范对象结构

```json
{
  "amo_version": "0.2.0",
  "object_id": "amo:core:01JXYZ123456789",
  "object_type": "amo.core:OBJECT",
  "schema_version": "0.2.0",
  "identity": {
    "name": "Example Object",
    "aliases": [],
    "external_ids": []
  },
  "state": {
    "status": "ACTIVE",
    "version": 1,
    "values": {}
  },
  "relations": [],
  "capabilities": [],
  "policy": {
    "visibility": "PRIVATE",
    "access_rules": []
  },
  "evidence_refs": [],
  "event_refs": [],
  "memory_refs": [],
  "embedding_refs": [],
  "extensions": {},
  "created_at": "2026-11-10T00:00:00Z",
  "updated_at": "2026-11-10T00:00:00Z"
}
```

### 必填字段与可选字段

|字段|是否必填|说明|
|---|---|---|
|amo_version|是|AMO Core 版本|
|object_id|是|稳定的对象标识符|
|object_type|是|规范对象类型|
|schema_version|是|对象使用的 Schema 版本|
|identity|是|身份信息|
|state|是|当前状态|
|relations|是|对象关系|
|capabilities|是|支持的操作|
|policy|是|访问策略|
|evidence_refs|否|证据引用|
|event_refs|否|事件引用|
|memory_refs|否|记忆引用|
|embedding_refs|否|向量引用|
|extensions|否|领域特定数据|
|created_at|是|创建时间戳|
|updated_at|是|最后更新时间戳|

实现可以维护额外的内部元数据，但前提是不得改变标准字段的含义。

## 4.3 对象类型

AMO Core 定义一个通用基础类型：

`amo.core:OBJECT`

更具体的对象类型应该使用带命名空间的标识符。

示例：

```text
amo.core:OBJECT
amo.home:ITEM_INSTANCE
amo.home:SPACE
amo.vehicle:VEHICLE
amo.vehicle:COMPONENT
amo.industrial:EQUIPMENT
amo.enterprise:ASSET
amo.workflow:TASK
```

对象类型在其命名空间内 MUST 具有全局明确性。

实现 MUST NOT 仅仅因为不支持某个扩展，就认定未知对象类型无效。

---

# 5. 对象身份

## 5.1 身份要求

每个 AMO Object MUST 具有稳定且可全局区分的 `object_id`。

该标识符 MUST：

- 在相关 AMO 身份空间内唯一。
- 在常规对象更新过程中保持稳定。
- 不依赖数据库行号。
- 不因对象在空间或系统之间移动而改变。
- 在兼容的导出和导入操作中得到保留。
- 支持外部标识符映射。

## 5.2 推荐标识符格式

推荐的标识符格式：

```text
amo:<namespace>:<identifier>
```

示例：

```text
amo:core:01JXYZ123456789
amo:home:01JXYZ987654321
amo:vehicle:01JABC123456789
```

标识符部分 SHOULD 使用具备抗碰撞能力的标识符方案，例如 UUIDv7 或 ULID。

具体的标识符生成算法由实现自行决定。

## 5.3 Identity 对象

```json
{
  "object_id": "amo:core:01JXYZ123456789",
  "identity": {
    "name": "Milk",
    "canonical_type": "amo.home:ITEM_INSTANCE",
    "aliases": [
      "Fresh Milk",
      "Whole Milk"
    ],
    "external_ids": [
      {
        "system": "inventory-service",
        "value": "item-10001"
      }
    ]
  }
}
```

### 字段定义

|字段|说明|
|---|---|
|object_id|稳定的 AMO 标识符|
|name|人类可读名称|
|canonical_type|规范对象类型|
|aliases|别名|
|external_ids|外部系统中的标识符|

## 5.4 身份解析

实现 SHOULD 支持身份解析。

身份解析用于判断两条记录是否代表同一个现实世界实体。

系统 MAY 使用：

- 精确的外部 ID 匹配。
- 现有 AMO 标识符匹配。
- 语义相似度。
- 图像相似度。
- 领域特定匹配规则。
- 用户确认。

未经明确策略许可，基于 AI 的相似度判断 MUST NOT 自动覆盖已经确认的身份。

## 5.5 身份合并

当两条记录被判定为代表同一实体时，实现 MAY 执行身份合并。

合并 SHOULD 保留：

- 合并后保留的对象 ID。
- 之前使用过的标识符。
- 相关关系。
- 事件历史。
- 证据引用。
- 被合并信息的来源记录。

合并 SHOULD 创建可审计事件。

## 5.6 删除墓碑（Tombstone）

删除对象时，进行同步的系统 SHOULD 保留 tombstone 或等效的删除标记。

```json
{
  "object_id": "amo:core:01JXYZ123456789",
  "status": "DELETED",
  "deleted_at": "2026-11-10T00:00:00Z",
  "deletion_reason": "USER_REQUEST"
}
```

Tombstone 有助于防止已删除对象在同步过程中被意外恢复。

---

# 6. 状态模型

## 6.1 状态定义

State 描述对象当前所处的状态。

AMO Core 将以下内容分开处理：

- 生命周期状态。
- 版本信息。
- 领域特定状态值。

## 6.2 标准状态结构

```json
{
  "status": "ACTIVE",
  "version": 3,
  "values": {
    "condition": "NORMAL"
  },
  "updated_at": "2026-11-10T00:00:00Z"
}
```

### 标准生命周期状态

|状态|含义|
|---|---|
|ACTIVE|对象处于活动状态|
|INACTIVE|对象暂时未激活|
|ARCHIVED|对象被保留，但不再主动管理|
|DELETED|对象已删除|
|UNKNOWN|无法确定生命周期状态|

扩展 MAY 定义额外的领域特定状态值。

## 6.3 状态值

`values` 字段包含对象特定的结构化状态。

AMO Core 不规定通用的业务属性集合。

例如：

```json
{
  "state": {
    "status": "ACTIVE",
    "version": 3,
    "values": {
      "temperature": 24.5
    }
  },
  "extensions": {
    "amo.example": {
      "temperature": 24.5
    }
  }
}
```

行业特定语义 MUST 在相关扩展中定义。上例仅演示投影：假设示例扩展 amo.example 声明 temperature 权威值在自身扩展中，state.values.temperature 为只读同值投影，更新时必须一起原子更新；它不是新增的正式扩展注册。

`state.values` 用于 Core 状态或扩展声明的派生投影，不是规避扩展命名空间的入口。领域特定权威值 MUST 存放在 `extensions[extension_id]`；如投影到 `state.values`，扩展 MUST 定义投影键、来源和一致性规则，MUST NOT 允许两个副本独立写入。当前 Home Extension 的库存权威值为 `extensions["amo.home"].inventory`，不要求在 `state.values` 重复。

## 6.4 状态版本

每次已提交的对象状态变更 MUST 增加状态版本号，包括权威领域值、关系、策略和生命周期的变更；仅重建检索缓存不属于对象变更。

在支持版本感知操作的实现中，MUST 使用该版本支持乐观并发检查。

未经明确的冲突解决策略，实现 MUST NOT 将过期的预期版本视为当前版本。

---

# 7. 关系

## 7.1 关系定义

Relation 描述两个或多个对象之间的语义连接。

关系使 Agent 能够理解对象的上下文和结构。

示例：

- 某件物品属于一个储物空间。
- 一辆车包含某个组件。
- 一台机器安装在某个设施中。
- 一份文档属于某个项目。
- 一个任务依赖另一个任务。

## 7.2 关系结构

```json
{
  "relation_id": "amo:relation:01JREL001",
  "relation_type": "amo.core:RELATED_TO",
  "source_object_id": "amo:core:OBJECT001",
  "target_object_id": "amo:core:OBJECT002",
  "properties": {},
  "created_at": "2026-11-10T00:00:00Z"
}
```

## 7.3 标准关系类型

AMO Core 初步定义以下关系类型：

|关系类型|说明|
|---|---|
|RELATED_TO|一般关联关系|
|CONTAINS|源对象包含目标对象|
|PART_OF|源对象是目标对象的一部分|
|LOCATED_IN|源对象位于目标对象中|
|OWNED_BY|源对象归目标对象所有|
|ASSOCIATED_WITH|一般关联|
|DEPENDS_ON|源对象依赖目标对象|
|REFERENCES|源对象引用目标对象|

扩展 MAY 定义更具体的关系类型。

## 7.4 关系规则

关系 MUST 引用有效的对象标识符。

实现 SHOULD 验证源对象和目标对象是否存在。

如果当前数据包未包含被引用对象，实现 MAY 在导入时保留尚未解析的引用。

关系方向 MUST 明确定义。

例如：

```text
Item --LOCATED_IN--> Refrigerator
```

表示该物品位于冰箱中。

---

# 8. 能力模型

## 8.1 能力定义

Capability 描述对象或系统支持的操作。

能力回答的问题是：

**可以对这个对象执行什么操作？**

Capability 本身并不授予执行该操作的权限。

授权由 Policy 单独管理。

## 8.2 能力结构

```json
{
  "capability_id": "amo.core:READ",
  "description": "Read object information",
  "input_schema": {},
  "output_schema": {},
  "risk_level": "L0"
}
```

## 8.3 初始 Core 能力

|能力|说明|
|---|---|
|READ|读取对象信息|
|UPDATE|更新对象状态|
|DELETE|删除对象|
|RELATE|创建或移除关系|
|OBSERVE|记录观察结果|
|EXPORT|导出对象数据|
|ARCHIVE|归档对象|

扩展 MAY 定义额外能力。

示例：

```text
amo.home:ADJUST_INVENTORY
amo.home:MOVE_ITEM
amo.vehicle:START_ENGINE
amo.industrial:CONTROL_EQUIPMENT
amo.workflow:APPROVE_TASK
```

## 8.4 能力与授权分离

以下三个概念 MUST 保持区分：

|概念|需要回答的问题|
|---|---|
|Capability（能力）|该对象或服务能否执行此操作？|
|Policy（策略）|该 Actor 是否被允许执行此操作？|
|Approval（审批）|是否还需要人工或组织确认？|

MUST NOT 将 Capability 解释为授权许可。

---

# 9. 策略与授权

## 9.1 Policy 定义

Policy 描述与对象相关的访问和操作限制。

Policy 用于判断 Actor 在指定条件下是否可以访问或修改对象。

AMO 定义策略数据模型，但不规定具体的授权引擎。

## 9.2 可见性

初始 Core 可见性取值如下：

|可见性|说明|
|---|---|
|PUBLIC|可供任何获准的外部读取方访问|
|SHARED|与明确指定的群组或受众共享|
|PRIVATE|仅限所有者或获授权主体访问|

可见性是数据分类属性，并不是完整的访问控制决策。

MUST NOT 自动假设 `SHARED` 对象对每位用户都可读。

## 9.3 Policy 结构

```json
{
  "visibility": "PRIVATE",
  "owner": {
    "actor_type": "USER",
    "actor_id": "user-001"
  },
  "access_rules": [
    {
      "effect": "ALLOW",
      "subject": {
        "actor_type": "USER",
        "actor_id": "user-001"
      },
      "actions": [
        "amo.core:READ",
        "amo.core:UPDATE"
      ],
      "conditions": []
    }
  ]
}
```

## 9.4 Actor 类型

初始 Actor 类型：

- USER
- AGENT
- APPLICATION
- SERVICE
- ORGANIZATION
- SYSTEM

扩展 MAY 定义额外的 Actor 类型。

## 9.5 Policy 规则

Policy 规则 SHOULD 包含：

- 规则标识符。
- 效果。
- 主体。
- 操作。
- 资源范围。
- 条件。
- 可选的过期时间。

示例：

```json
{
  "rule_id": "policy-001",
  "effect": "ALLOW",
  "subject": {
    "actor_type": "AGENT",
    "actor_id": "home-agent"
  },
  "actions": [
    "amo.home:ADJUST_INVENTORY"
  ],
  "resource_scope": {
    "object_ids": [
      "amo:home:ITEM001"
    ]
  },
  "conditions": [
    {
      "field": "/extensions/amo.home/inventory/quantity",
      "operator": "GREATER_THAN_OR_EQUAL",
      "value": 0
    }
  ]
}
```

## 9.6 审批要求

高风险操作 SHOULD 支持额外审批。

推荐风险等级：

|等级|说明|示例|
|---|---|---|
|L0|只读|查询对象|
|L1|低风险修改|调整少量库存|
|L2|重要修改|删除重要记录|
|L3|高影响操作|资金转账或工业控制|

风险等级属于描述性分类，不能替代应用自身的安全策略或行业合规要求。

本修订统一使用 `L0`–`L3`。旧值 `LOW` 等只能由记录了映射规则的兼容适配器处理，不能直接作为 Core 风险枚举输出。

## 9.7 授权要求

执行 Action 的 AMO 兼容实现 MUST 评估相关授权策略。

如果无法确认授权，MUST NOT 执行该操作。

策略评估 SHOULD 考虑：

- Actor 身份。
- 目标对象。
- 请求的操作。
- 资源范围。
- 条件。
- 风险等级。
- 审批要求。
- 策略有效期。

AMO 不替代身份认证基础设施。实现仍有责任确认 Actor 的真实性。

---

# 10. 证据模型

## 10.1 Evidence 定义

Evidence 是支持某项观察、推断或状态声明的信息。

AI 系统经常从图像、文本、音频、传感器数据和用户指令中推导信息。

这些推导结果不应被视为与已验证事实等同。

AMO 引入 Evidence，用于保留信息的来源和可靠性上下文。

## 10.2 证据类型

初始证据类别：

|类型|说明|
|---|---|
|OBSERVATION|直接观察到的信息|
|USER_CONFIRMATION|由用户明确确认的信息|
|AI_INFERENCE|AI 生成的解释或推断|
|SENSOR_DATA|来自传感器的信息|
|EXTERNAL_SOURCE|来自外部系统的信息|
|SYSTEM_RECORD|由应用生成的信息|

## 10.3 Evidence 结构

```json
{
  "evidence_id": "amo:evidence:01JEVD001",
  "evidence_type": "AI_INFERENCE",
  "source": {
    "source_type": "IMAGE",
    "asset_id": "amo:asset:PHOTO001"
  },
  "claim": {
    "field": "identity.name",
    "value": "Milk"
  },
  "confidence": 0.96,
  "model": {
    "provider": "example-provider",
    "model_id": "example-vision-model",
    "model_version": "1.0"
  },
  "recorded_at": "2026-11-10T00:00:00Z"
}
```

## 10.4 Evidence 要求

Evidence SHOULD 记录：

- 证据标识符。
- 证据类型。
- 来源信息。
- 声明或观察内容。
- 时间戳。
- 可选的置信度。
- 可选的模型和处理信息。
- 可选的资源引用。

除非生成该置信度的实现定义了校准方式，否则 MUST NOT 将置信度解释为通用概率。

## 10.5 Evidence 与 State

实现 SHOULD 区分：

1. 观察到的信息。
2. AI 推断的信息。
3. 用户确认的信息。
4. 已提交的对象状态。

AI 推断 MUST NOT 在没有明确过程的情况下静默转变为用户确认的事实。

从推断到已提交状态的转换 MUST 遵循应用策略。

---

# 11. 事件模型

## 11.1 Event 定义

Event 记录与对象相关的某个发生事项。

事件为变更和活动提供历史记录。

示例：

- 对象已创建。
- 对象已移动。
- 数量已变更。
- 对象已更新。
- 权限已变更。
- 对象已删除。
- AI 观察结果已记录。

## 11.2 Event 结构

```json
{
  "event_id": "amo:event:01JEVENT001",
  "event_type": "amo.core:OBJECT_UPDATED",
  "object_id": "amo:core:01JXYZ123456789",
  "actor": {
    "actor_type": "USER",
    "actor_id": "user-001"
  },
  "changes": [
    {
      "field": "state.values.quantity",
      "old_value": 3,
      "new_value": 2
    }
  ],
  "timestamp": "2026-11-10T00:00:00Z",
  "correlation_id": "request-001"
}
```

## 11.3 初始 Core 事件类型

|事件类型|说明|
|---|---|
|OBJECT_CREATED|对象已创建|
|OBJECT_UPDATED|对象已更新|
|OBJECT_DELETED|对象已删除|
|OBJECT_ARCHIVED|对象已归档|
|RELATION_CREATED|关系已创建|
|RELATION_REMOVED|关系已移除|
|POLICY_UPDATED|策略已更新|
|OBSERVATION_RECORDED|观察结果已记录|
|ACTION_EXECUTED|操作已执行|

扩展 MAY 定义领域特定事件类型。

## 11.4 Event 要求

Event 创建后 SHOULD 保持不可变。

更正 SHOULD 通过新增事件表示，而不是静默改写历史记录。

Event SHOULD 保留：

- 事件身份。
- 目标对象。
- Actor。
- 时间戳。
- 变更信息。
- 适用时的关联标识符。

分布式系统中的事件排序可能需要额外的同步元数据，这部分由提议中的 AMO Synchronization Specification 处理。

---

# 12. 记忆模型

## 12.1 Memory 定义

Memory 表示帮助 AI 系统理解对象及其环境的持久化上下文信息。

Memory 与 State 和 Event 不同：

|组件|用途|
|---|---|
|State|当前被认为真实或已记录的内容|
|Event|发生过什么|
|Evidence|某项声明为何得到支持|
|Memory|未来推理时应保留哪些上下文|

## 12.2 Memory 结构

```json
{
  "memory_id": "amo:memory:01JMEM001",
  "memory_type": "PREFERENCE",
  "content": {
    "text": "Frequently stores milk in the upper refrigerator shelf."
  },
  "related_object_ids": [
    "amo:home:ITEM001",
    "amo:home:SPACE001"
  ],
  "source_event_ids": [],
  "created_at": "2026-11-10T00:00:00Z",
  "updated_at": "2026-11-10T00:00:00Z"
}
```

## 12.3 Memory 类型

初步建议的类型：

- FACT（事实）
- PREFERENCE（偏好）
- HABIT（习惯）
- CONTEXT（上下文）
- SUMMARY（摘要）
- INSTRUCTION（指令）

扩展 MAY 定义其他记忆类型。

## 12.4 Memory 要求

Memory SHOULD 具有稳定标识符。

在可能的情况下，Memory SHOULD 标明其来源。

适用时，Memory SHOULD 支持过期或有效期元数据。

Memory MUST NOT 自动覆盖更新的、已确认的对象状态。

Memory MAY 从多条 Event 和 Evidence 记录中派生。

---

# 13. 向量引用（Embedding Reference）

## 13.1 目的

Embedding Reference 允许 AMO 兼容系统将对象与向量表示关联，用于语义检索、图像相似度和多模态搜索。

AMO Core 定义引用结构，而不定义 Embedding 算法。

## 13.2 结构

```json
{
  "embedding_id": "amo:embedding:01JEMB001",
  "object_id": "amo:core:01JXYZ123456789",
  "modality": "IMAGE",
  "model": {
    "provider": "example-provider",
    "model_id": "example-embedding-model",
    "model_version": "1.0"
  },
  "dimensions": 1024,
  "vector_reference": {
    "storage_type": "EXTERNAL",
    "reference": "vector://collection/item-001"
  },
  "created_at": "2026-11-10T00:00:00Z"
}
```

## 13.3 支持的模态

初始模态：

- TEXT（文本）
- IMAGE（图像）
- AUDIO（音频）
- VIDEO（视频）
- MULTIMODAL（多模态）
- SENSOR（传感器）

## 13.4 兼容性要求

MUST NOT 仅根据向量维度相同就推断 Embedding 兼容。

实现 SHOULD 保留：

- 模型标识符。
- 模型版本。
- 模态。
- 向量维度。
- 已知时的距离度量。
- 相关的预处理信息。
- 存储引用。

Embedding 数据属于 AI 检索产物，MUST NOT 将其视为对象的权威状态。

---

# 14. 领域扩展规范

## 14.1 扩展原则

AMO Core 的目标是保持稳定并具有广泛适用性。

行业特定字段 SHOULD 通过领域扩展定义。

Extension MUST：

- 具有全局可区分的命名空间。
- 声明自身版本。
- 声明兼容的 Core 版本。
- 定义自身对象类型。
- 定义额外属性。
- 在适用时定义关系和能力。
- 提供 Schema 和示例。

## 14.2 命名空间约定

推荐格式：

```text
amo.<domain>
```

示例：

```text
amo.home
amo.vehicle
amo.industrial
amo.enterprise
amo.healthcare
amo.workflow
amo.iot
amo.education
```

命名空间 MUST 有明确的维护者或责任组织。

## 14.3 Extension Manifest

推荐的 `extension.json`：

```json
{
  "extension_id": "amo.home",
  "name": "AMO Home Extension",
  "version": "0.1.0",
  "description": "Domain extension for household and family objects.",
  "amo_core_compatibility": {
    "minimum": "0.2.0",
    "maximum_exclusive": "0.3.0"
  },
  "tested_core_versions": ["0.2.0"],
  "maintainer": "AMO Community",
  "object_types": [
    "amo.home:ITEM_INSTANCE",
    "amo.home:SPACE"
  ],
  "dependencies": []
}
```

本预览版使用闭下界 `minimum` 和开上界 `maximum_exclusive`，按整数三元组比较版本。上述范围为 `>=0.2.0` 且 `<0.3.0`，不接受通配符、预发布标签或把版本当作小数比较。扩展实际测试过的 Core 版本仍 MUST 在兼容性声明中列出。

## 14.4 扩展数据放置位置

领域特定信息 MUST 放在 `extensions` 字段下。

示例：

```json
{
  "amo_version": "0.2.0",
  "object_id": "amo:core:01JXYZ123456789",
  "object_type": "amo.home:ITEM_INSTANCE",
  "schema_version": "0.1.0",
  "identity": {
    "name": "Milk"
  },
  "state": {
    "status": "ACTIVE",
    "version": 1,
    "values": {}
  },
  "relations": [
    {
      "relation_id": "amo:relation:MILK-FAMILY",
      "relation_type": "amo.home:BELONGS_TO_FAMILY",
      "source_object_id": "amo:core:01JXYZ123456789",
      "target_object_id": "home-family-001",
      "properties": {}
    },
    {
      "relation_id": "amo:relation:MILK-SPACE",
      "relation_type": "amo.core:LOCATED_IN",
      "source_object_id": "amo:core:01JXYZ123456789",
      "target_object_id": "amo:home:SPACE001",
      "properties": {}
    }
  ],
  "capabilities": [],
  "policy": {
    "visibility": "SHARED",
    "access_rules": []
  },
  "extensions": {
    "amo.home": {
      "extension_version": "0.1.0",
      "inventory": {
        "quantity": 2,
        "unit": "box"
      },
      "storage": {
        "space_id": "amo:home:SPACE001"
      }
    }
  },
  "created_at": "2026-11-10T00:00:00Z",
  "updated_at": "2026-11-10T00:00:00Z"
}
```

该示例用于展示扩展边界，家庭和空间目标未随该单对象示例列出；对象集合示例见 examples/home/household.json。

本次修订提供 [Home Extension 最小预览定义](../extensions/home/README.md) 与对应 Schema；其范围不包括全部家庭业务。

## 14.5 未知扩展

不识别某个扩展的实现：

- 在执行无损导入/导出时 MUST 保留其原始数据。
- SHOULD 明确提示该扩展不受支持。
- MUST NOT 静默丢弃未知扩展字段。
- MUST NOT 假定未知扩展数据可以安全执行。
- 在展示或查询 Core 级信息时 MAY 忽略不支持的字段。

## 14.6 扩展版本管理

每个扩展 MUST 维护自己的版本。

扩展版本 SHOULD 遵循语义化版本规范：

```text
MAJOR.MINOR.PATCH
```

- MAJOR：存在破坏性的 Schema 或语义变更。
- MINOR：向后兼容的新增内容。
- PATCH：文档或非破坏性修正。

扩展升级 MUST 记录迁移要求。

---

# 15. Action Contract（操作契约）

## 15.1 目的

AMO Action 为请求对象操作提供结构化机制。

Action Contract 使不同 Agent 和应用能够与 AMO 兼容系统通信，而不必依赖应用特定的命令格式。

AMO Core 定义 Action 数据结构和基本执行语义。

完整的 Agent 发现和传输接口留待提议中的 AMO Agent Specification 定义。

## 15.2 Action 生命周期

符合规范的执行工作流 SHOULD 遵循以下顺序：

```text
解析目标对象
    |
    v
检查 Capability（能力）
    |
    v
评估授权策略
    |
    v
验证前置条件
    |
    v
评估审批要求
    |
    v
执行 Action
    |
    v
记录 Event
    |
    v
返回执行结果
```

如果强制性的授权或审批检查失败，实现 MUST NOT 执行 Action。

## 15.3 Action Request（操作请求）

```json
{
  "action_id": "amo:action:01JACTION001",
  "action_type": "amo.core:UPDATE",
  "target": {
    "object_id": "amo:core:01JXYZ123456789"
  },
  "actor": {
    "actor_type": "AGENT",
    "actor_id": "assistant-001"
  },
  "input": {
    "state.values.quantity": 2
  },
  "preconditions": {
    "expected_version": 3
  },
  "execution": {
    "mode": "EXECUTE",
    "idempotency_key": "request-001"
  },
  "approval": {
    "required": false
  },
  "requested_at": "2026-11-10T00:00:00Z"
}
```

## 15.4 Action 类型

初始 Core Action：

|Action|说明|
|---|---|
|CREATE|创建对象|
|READ|读取对象|
|UPDATE|更新对象|
|DELETE|删除对象|
|ARCHIVE|归档对象|
|RELATE|创建或更新关系|
|UNRELATE|移除关系|
|OBSERVE|记录观察结果|
|EXPORT|导出对象信息|

扩展 MAY 引入领域特定 Action。

## 15.5 执行模式

初始执行模式：

|模式|说明|
|---|---|
|PROPOSE|生成操作提案，但不执行|
|VALIDATE|验证操作，但不提交变更|
|EXECUTE|执行请求的操作|

实现 MAY 通过扩展引入其他模式。

## 15.6 前置条件

Preconditions 描述执行前必须满足的条件。

示例：

```json
{
  "preconditions": {
    "expected_version": 3,
    "expected_status": "ACTIVE"
  }
}
```

如果必要的前置条件不满足，操作 MUST NOT 被静默应用。

实现 SHOULD 返回结构化冲突结果。

## 15.7 幂等性

Action SHOULD 包含幂等键。

对于使用相同幂等键重复提交的请求，实现 SHOULD 确保不会意外地多次执行同一个状态变更操作。

实现 MUST 记录幂等性的作用范围和保留时长。

实现 MUST 区分“重试同一请求”和“再次发起内容相同的新请求”。对保留期内同一作用域、同一键但不同语义载荷，MUST 拒绝并返回 `IDEMPOTENCY_CONFLICT`。作用域 MUST 绑定租户或等效安全边界；每次重放结果前仍 MUST 验证当前调用方权限。实现 MUST 定义载荷规范化和指纹规则，不得仅用业务内容哈希代替独立请求身份。

## 15.8 审批

示例：

```json
{
  "approval": {
    "required": true,
    "status": "PENDING",
    "approver": {
      "actor_type": "USER",
      "actor_id": "user-001"
    }
  }
}
```

初始审批状态：

- NOT_REQUIRED（无需审批）
- PENDING（待审批）
- APPROVED（已批准）
- REJECTED（已拒绝）
- EXPIRED（已过期）
- CANCELLED（已取消）

对于需要审批的操作，实现 MUST 在执行前验证审批结果。

客户端提交的 `approval.status=APPROVED` 不是可信审批凭证。服务端 MUST 将可信审批记录绑定到操作语义、目标、发起主体、审批人和有效期；操作内容变化或审批失效时 MUST 重新审批。实际执行主体 MUST 从认证上下文或经过验证的委托解析，不能目信任请求中的 actor。

## 15.9 Action Result（操作结果）

```json
{
  "action_id": "amo:action:01JACTION001",
  "status": "SUCCEEDED",
  "target": {
    "object_id": "amo:core:01JXYZ123456789"
  },
  "result": {
    "updated_fields": [
      "state.values.quantity"
    ],
    "new_version": 4
  },
  "event": {
    "event_id": "amo:event:01JEVENT001"
  },
  "executed_at": "2026-11-10T00:00:00Z"
}
```

## 15.10 Action 状态

|状态|说明|
|---|---|
|ACCEPTED|请求已接受|
|PENDING_APPROVAL|等待审批|
|RUNNING|执行中|
|SUCCEEDED|执行成功完成|
|FAILED|执行失败|
|REJECTED|请求被拒绝|
|CONFLICT|前置条件或版本冲突|
|CANCELLED|请求已取消|

## 15.11 错误结构

```json
{
  "action_id": "amo:action:01JACTION001",
  "status": "FAILED",
  "error": {
    "code": "AUTHORIZATION_DENIED",
    "message": "Actor is not authorized to update this object.",
    "details": {}
  }
}
```

初始标准错误代码：

|代码|说明|
|---|---|
|OBJECT_NOT_FOUND|目标对象不存在|
|INVALID_OBJECT|对象结构无效|
|UNKNOWN_ACTION|不支持该 Action|
|CAPABILITY_UNAVAILABLE|能力不可用|
|AUTHENTICATION_REQUIRED|需要 Actor 身份认证|
|AUTHORIZATION_DENIED|Actor 未获得授权|
|APPROVAL_REQUIRED|需要审批|
|APPROVAL_REJECTED|审批被拒绝|
|PRECONDITION_FAILED|前置条件未满足|
|VERSION_CONFLICT|对象版本冲突|
|IDEMPOTENCY_CONFLICT|幂等键被不一致地重复使用|
|VALIDATION_ERROR|输入验证失败|
|EXECUTION_FAILED|操作执行失败|
|UNSUPPORTED_EXTENSION|不支持所需扩展|

实现 MAY 提供额外错误代码。

## 15.12 事务与补偿

AMO Core 不要求使用统一的分布式事务协议。

实现 SHOULD 说明其 Action 是否具有原子性。

对于多步骤操作，实现 MAY 使用补偿或回滚策略。

即使某些中间步骤已经完成，失败的操作 MUST NOT 被报告为成功。

状态变更及期望版本检查 MUST 处于同一原子提交边界，或由等效机制保证无检查后写入竞争。接受的状态变更 MUST 推进目标对象版本，包括领域权威值、关系、策略及生命周期变更；仅更新检索缓存不要求推进版本。实现 MUST 提供业务提交与幂等结果记录之间的故障恢复策略，不能将已提交动作永久留在无法恢复的执行中状态。具体数据库、事务或 outbox 机制由实现选择。

---

# 16. 数据质量与时间语义

## 16.1 数据来源

实现 SHOULD 保留重要数据的来源。

可能的数据来源包括：

- 用户输入。
- AI 推断。
- 外部 API。
- 传感器观察。
- 导入的数据。
- 系统生成的数据。

## 16.2 时间信息

AMO 区分信息在何时有效，以及系统在何时记录了该信息。

推荐字段：

|字段|含义|
|---|---|
|valid_time|该信息在现实世界中适用的时间|
|recorded_at|系统记录该信息的时间|
|updated_at|记录最后更新的时间|

示例：

```json
{
  "claim": {
    "field": "state.values.temperature",
    "value": 24.5
  },
  "valid_time": {
    "from": "2026-11-09T10:00:00Z",
    "to": null
  },
  "recorded_at": "2026-11-10T00:00:00Z"
}
```

该模型支持历史重建和延迟数据写入。

## 16.3 信息冲突

当多个来源提供相互冲突的值时，实现 SHOULD 保留相关来源信息和时间戳。

系统 SHOULD NOT 仅仅因为 AI 模型后来产生了不同推断，就静默丢弃用户已确认的值。

冲突解决规则可以由领域扩展或应用策略定义。

---

# 17. 安全与隐私原则

## 17.1 通用要求

AMO 实现 SHOULD 遵循以下原则：

- 最小权限。
- 明确授权。
- 数据最小化。
- 用户可控的数据导出。
- 安全处理未知扩展。
- 可审计的状态变更操作。
- 将数据访问权限与执行权限分离。

## 17.2 敏感数据

扩展 MAY 根据自身敏感性要求对数据进行分类。

必要时，实现 SHOULD 支持字段级限制。

标记为 `PRIVATE` 的对象 SHOULD NOT 通过不受限制的搜索、导出或 Agent 接口暴露。

## 17.3 导入安全

实现 AMO Package 或导入功能的应用 SHOULD 防范：

- 路径遍历。
- 格式错误的 JSON。
- 超大归档文件。
- 解压炸弹。
- 意外的可执行内容。
- 恶意扩展载荷。
- 未经授权的资源访问。
- 标识符冲突。

## 17.4 数字签名与加密

AMO Core 不强制指定某种密码学算法。

提议中的 AMO Security Specification SHOULD 定义：

- 数据包签名。
- 完整性验证。
- 可选加密。
- 密钥管理注意事项。
- 可信发布者元数据。
- 签名验证行为。

校验和可以检测意外变更，但它本身不能独立证明发布者身份真实可信。

## 17.5 信任边界

导入的对象数据 MUST 被视为数据，而不是可执行指令。

Agent MUST NOT 在未经应用自身验证和授权控制的情况下，执行导入对象、扩展、记忆或证据记录中的任意内容。

---

# 18. 版本管理与兼容性

## 18.1 版本格式

AMO Core 使用：

```text
MAJOR.MINOR.PATCH
```

示例：

- `0.2.0`
- `0.2.1`
- `0.3.0`
- `1.0.0`

## 18.2 版本规则

### MAJOR（主版本）

引入不兼容的语义或结构变更。

### MINOR（次版本）

引入向后兼容的功能和可选字段。

### PATCH（修订版本）

包含非破坏性的修正和说明。

## 18.3 未知字段

在可能的情况下，实现 SHOULD 保留未知字段。

解析器 MUST NOT 假设无法识别某个可选字段就意味着整个对象无效。

## 18.4 前向兼容性

兼容 V0.2 的实现 SHOULD：

- 保留未知扩展数据。
- 保留未知可选字段。
- 避免破坏性规范化。
- 报告不支持的功能。
- 避免执行未知 Action。

## 18.5 兼容性声明

实现 SHOULD 声明：

- 支持的 Core 版本。
- 支持的扩展版本。
- 支持的 Action 类型。
- 支持的导入/导出格式。
- 已知限制。

示例：

```json
{
  "implementation": {
    "name": "Example AMO Application",
    "version": "1.0.0"
  },
  "amo_compatibility": {
    "core": [
      "0.2.0"
    ],
    "extensions": {
      "amo.home": [
        "0.1.0"
      ]
    }
  }
}
```

---

# 19. 一致性要求

## 19.1 一致性级别

AMO V0.2 提出三个实现级别：

|级别|名称|说明|
|---|---|---|
|Level 1|Core Reader（Core 读取器）|读取并验证 Core 对象|
|Level 2|Core Writer（Core 写入器）|创建并更新 Core 对象|
|Level 3|Agent-Ready（面向 Agent）|支持标准化 Action 和授权|

## 19.2 Level 1：Core Reader

Core Reader MUST：

- 解析必需的 Core 字段。
- 识别对象身份。
- 识别对象类型。
- 读取状态和关系。
- 识别能力和策略元数据。
- 在可能的情况下保留未知扩展数据。

## 19.3 Level 2：Core Writer

Core Writer MUST 满足 Level 1 的全部要求，并且还 MUST：

- 创建有效的 AMO 对象。
- 生成稳定的对象标识符。
- 维护对象版本信息。
- 验证必填字段。
- 保留受支持的关系。
- 以适当方式记录更新。

## 19.4 Level 3：Agent-Ready

Agent-Ready 实现 MUST 满足 Level 2 的全部要求，并且还 MUST：

- 解析 Action 请求。
- 检查受支持的能力。
- 在执行前评估授权。
- 验证前置条件。
- 支持结构化执行结果。
- 对状态变更操作支持幂等性。
- 记录相关执行事件。
- 返回结构化错误。

## 19.5 一致性测试类别

AMO 项目 SHOULD 提供自动化测试，覆盖：

1. 对象 Schema 验证。
2. 身份唯一性。
3. 身份稳定性。
4. 关系完整性。
5. Capability 解析。
6. Policy 评估行为。
7. Evidence 来源信息。
8. Event 一致性。
9. Memory 引用。
10. 扩展保留。
11. Action 验证。
12. 授权失败。
13. 版本冲突。
14. 幂等性行为。
15. 未知字段保留。

本公开预览版尚未定义正式的一致性测试套件。

---

# 20. AMO Home Extension 参考映射

## 20.1 目的

Home Extension 用于演示真实应用如何采用 AMO Core，而不必将家庭场景专属字段引入通用 Core 模型。

提议的扩展标识符为：

```text
amo.home
```

首个计划对照适配的应用是家庭储物与 AI 管理应用 **家里有**。它已有家庭业务基础，但尚未通过本基线的 Core 一致性验收，不应据此宣称已符合 V0.2。

## 20.2 对象类型映射

|Home 对象|AMO 类型|
|---|---|
|家庭物品实例|amo.home:ITEM_INSTANCE（本修订最小范围）|
|储物空间|amo.home:SPACE（本修订最小范围）|
|家庭|amo.home:FAMILY（本修订最小范围）|
|家庭成员|保留为应用成员关系，尚未冻结独立对象类型|
|库存记录|库存为物品扩展状态，变更通过 Event 表示|
|提醒|后续扩展，当前不强制独立 Core Object|
|购物记录|后续扩展，当前不强制独立 Core Object|

这些类型属于 Home Extension，并非通用 AMO Core 类型。`amo.home` 本身是扩展命名空间，不是对象类型。

## 20.3 Core 映射

|家庭应用概念|AMO Core 概念|
|---|---|
|物品 ID|Object Identity|
|物品名称和别名|Identity|
|数量和状态|State / Extension|
|存放位置|Relation|
|AI 支持的操作|Capability|
|家庭与个人权限|Policy|
|照片识别结果|Evidence|
|库存变更历史|Event|
|家庭习惯|Memory|
|图像和文本向量|Embedding Reference|
|AI 库存修改|Action|

## 20.4 示例：家庭物品

```json
{
  "amo_version": "0.2.0",
  "object_id": "amo:home:ITEM001",
  "object_type": "amo.home:ITEM_INSTANCE",
  "schema_version": "0.1.0",
  "identity": {
    "name": "Banana",
    "aliases": [
      "Bananas"
    ]
  },
  "state": {
    "status": "ACTIVE",
    "version": 2,
    "values": {
      "condition": "NORMAL"
    }
  },
  "relations": [
    {
      "relation_id": "amo:relation:001",
      "relation_type": "amo.core:LOCATED_IN",
      "source_object_id": "amo:home:ITEM001",
      "target_object_id": "amo:home:FRIDGE001",
      "properties": {}
    },
    {
      "relation_id": "amo:relation:ITEM001-FAMILY",
      "relation_type": "amo.home:BELONGS_TO_FAMILY",
      "source_object_id": "amo:home:ITEM001",
      "target_object_id": "home-family-001",
      "properties": {}
    }
  ],
  "capabilities": [
    {
      "capability_id": "amo.home:ADJUST_INVENTORY"
    },
    {
      "capability_id": "amo.home:MOVE_ITEM"
    }
  ],
  "policy": {
    "visibility": "SHARED",
    "access_rules": []
  },
  "extensions": {
    "amo.home": {
      "extension_version": "0.1.0",
      "inventory": {
        "quantity": 2,
        "unit": "pcs"
      },
      "storage": {
        "space_id": "amo:home:FRIDGE001"
      }
    }
  },
  "created_at": "2026-11-10T00:00:00Z",
  "updated_at": "2026-11-10T00:00:00Z"
}
```

本例的 `SHARED` 加空规则表示没有由该策略授予的执行许可，不得据此允许任意家庭成员或 Agent 修改对象。完整、可验证的关系与权限示例见 `examples/home/`。

## 20.5 示例：库存调整

用户请求：

> 香蕉只剩下一个了。

Agent 应：

1. 解析 Banana 对象。
2. 读取其当前库存状态。
3. 识别 `ADJUST_INVENTORY` 能力。
4. 评估 Actor 的授权。
5. 验证当前对象版本。
6. 准备 Action。
7. 根据策略执行或请求确认。
8. 记录 Event。
9. 返回更新后的状态。

示例 Action：

```json
{
  "action_id": "amo:action:HOME001",
  "action_type": "amo.home:ADJUST_INVENTORY",
  "target": {
    "object_id": "amo:home:ITEM001"
  },
  "actor": {
    "actor_type": "AGENT",
    "actor_id": "home-assistant"
  },
  "input": {
    "quantity": 1,
    "unit": "pcs"
  },
  "preconditions": {
    "expected_version": 2
  },
  "execution": {
    "mode": "EXECUTE",
    "idempotency_key": "inventory-update-001"
  }
}
```

## 20.6 参考演示场景

Home Extension SHOULD 展示以下场景：

### 场景 A：对象识别

AI 系统从照片中识别对象，并创建相应的 AMO Object，同时附带 Evidence。

### 场景 B：语义检索

Agent 回答：

> 我的香蕉放在哪里？

Agent 解析该对象，读取其状态和关系，并返回当前存放位置。

### 场景 C：授权修改

Agent 根据对象的能力和访问策略，修改物品库存或将物品移动到另一个空间。

### 场景 D：数据可移植性

从一个兼容应用导出 AMO Package，再导入另一个兼容应用，同时保留对象身份、关系和受支持的元数据。

---

# 21. 从 AMO V0.1.1 迁移

## 21.1 迁移目标

从 V0.1.1 迁移到 V0.2.0，目标是更一致地区分通用对象语义与领域特定应用数据。

迁移 MUST NOT 假设现有应用数据已经符合 V0.2 模型。

## 21.2 现有模型

现有家庭应用对象可能如下：

```json
{
  "object_id": "amo:home:ITEM001",
  "object_type": "ITEM_INSTANCE",
  "identity": {
    "name": "Milk"
  },
  "location": {
    "space_id": "amo_space_001"
  },
  "inventory": {
    "quantity": 2,
    "unit": "box"
  },
  "access": {
    "visibility": "SHARED"
  }
}
```

这是面向应用的模型。

它并不直接等同于提议中的 V0.2 Core Object 模型。

## 21.3 推荐映射

|现有字段|V0.2 目标|迁移策略|
|---|---|---|
|object_type|object_type|增加命名空间|
|identity|identity|保留并扩展|
|location|relations|转换为 LOCATED_IN|
|inventory|extensions.amo.home|迁移至 Home Extension|
|access|policy|映射可见性和访问规则|
|quantity|extensions.amo.home.inventory|保留数值和单位|
|space_id|relation target|保留被引用的身份|

## 21.4 迁移示例

迁移前：

```json
{
  "object_id": "amo:home:ITEM001",
  "object_type": "ITEM_INSTANCE",
  "identity": {
    "name": "Milk"
  },
  "location": {
    "space_id": "amo_space_001"
  },
  "inventory": {
    "quantity": 2,
    "unit": "box"
  },
  "access": {
    "visibility": "SHARED"
  }
}
```

迁移后：

```json
{
  "amo_version": "0.2.0",
  "object_id": "amo:home:ITEM001",
  "object_type": "amo.home:ITEM_INSTANCE",
  "schema_version": "0.1.0",
  "identity": {
    "name": "Milk"
  },
  "state": {
    "status": "ACTIVE",
    "version": 1,
    "values": {}
  },
  "relations": [
    {
      "relation_id": "amo:relation:001",
      "relation_type": "amo.core:LOCATED_IN",
      "source_object_id": "amo:home:ITEM001",
      "target_object_id": "amo_space_001",
      "properties": {}
    },
    {
      "relation_id": "amo:relation:MIGRATED-ITEM-FAMILY",
      "relation_type": "amo.home:BELONGS_TO_FAMILY",
      "source_object_id": "amo:home:ITEM001",
      "target_object_id": "home-family-001",
      "properties": {}
    }
  ],
  "capabilities": [],
  "policy": {
    "visibility": "SHARED",
    "access_rules": []
  },
  "extensions": {
    "amo.home": {
      "extension_version": "0.1.0",
      "inventory": {
        "quantity": 2,
        "unit": "box"
      }
    }
  },
  "created_at": "2026-11-10T00:00:00Z",
  "updated_at": "2026-11-10T00:00:00Z"
}
```

## 21.5 迁移规则

上述迁移保留了物品和空间的原有 ID；家庭归属须由源应用的可信家庭上下文补入，不能从名称推断。源记录未提供完整时间、生命周期和版本，示例值仅用于演示；实际迁移 MUST 在报告中标注这些补充值及其来源，不得将迁移时间冒充历史创建时间。

实现 SHOULD 遵循以下规则：

1. 尽可能保留现有对象标识符。
2. 不要仅仅因为 Schema 发生变化就为对象生成新身份。
3. 将位置引用转换为显式关系。
4. 将领域特定字段迁移到相关扩展中。
5. 将现有可见性设置映射到 Core Policy。
6. 保留历史记录和来源元数据。
7. 记录迁移信息。
8. 在写入新存储格式之前验证迁移后的对象。

## 21.6 向后兼容

在过渡期间，应用 MAY 同时支持旧应用 Schema 和 AMO V0.2。

SHOULD 使用兼容性适配器执行映射。

Core 规范 MUST NOT 要求应用立即替换其内部数据库 Schema。

推荐迁移架构：

```text
现有应用数据
      |
      v
旧版数据适配器
      |
      v
AMO V0.2 映射层
      |
      v
AMO Core 模型
      |
      v
外部 Agent / 应用
```

## 21.7 Package 兼容性

在 AMO Package Specification 正式定义其确切关系之前，现有 Package 2.0 数据 SHOULD 被视为应用专属的数据包格式。

Core 规范并未声明现有 Package 2.0 归档文件自动兼容 AMO Package。

单独的迁移规范 SHOULD 定义：

- Manifest 映射。
- 身份保留。
- 资源映射。
- 关系恢复。
- Memory 迁移。
- Event 迁移。
- 重复数据处理。
- 导入冲突行为。
- 完整性验证。

---

# 22. 参考实现要求

## 22.1 参考实现

AMO 项目 SHOULD 至少提供一个参考实现，以展示如何在真实应用中采用 Core 规范。

首个计划建设并验收的参考实现候选为：

**家里有 — AI 家庭储物应用**

该应用已有以下业务能力，后续参考实现需将其映射为 Core 契约并逐项验收；本列表不代表当前工程已经合规：

- 对象创建与管理。
- 多模态识别。
- 状态更新。
- 对象与空间之间的关系。
- 家庭级权限。
- Evidence 记录。
- Event 历史。
- 持久化 Memory。
- 基于 Agent 的对象检索。
- 基于 Agent 的对象修改。
- 数据导出与可移植性。

## 22.2 参考 SDK

项目 SHOULD 优先提供：

|SDK|用途|优先级|
|---|---|---|
|Python|后端与 Agent 集成|P0|
|TypeScript|Web 与 Agent 集成|P1|
|Dart|Flutter 应用集成|P1|

## 22.3 Validator（验证器）

AMO Validator SHOULD 提供：

- Core 对象验证。
- 标识符格式验证。
- 对象类型验证。
- 关系验证。
- 扩展验证。
- Action 请求验证。
- 版本兼容性检查。
- 未知字段报告。

## 22.4 Converter（转换器）

AMO Converter SHOULD 支持：

- 旧版应用 Schema 转换为 AMO。
- AMO 转换为应用特定 Schema。
- 感知扩展的转换。
- 迁移报告。
- 尽可能无损的转换。

---

# 23. 建议的 GitHub 仓库结构

推荐仓库名称：

`amo-standard`

建议目录结构：

```text
amo-standard/
│
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── GOVERNANCE.md
├── ROADMAP.md
├── CHANGELOG.md
│
├── specification/
│   ├── AMO-Core.md
│   ├── AMO-Domain-Extension.md
│   ├── AMO-Agent.md
│   ├── AMO-Package.md
│   ├── AMO-Security.md
│   └── AMO-Synchronization.md
│
├── schemas/
│   ├── core/
│   ├── agent/
│   ├── package/
│   └── extensions/
│
├── registries/
│   ├── object-types/
│   ├── relation-types/
│   ├── capabilities/
│   ├── evidence-types/
│   ├── event-types/
│   └── extensions/
│
├── extensions/
│   ├── home/
│   │   ├── extension.json
│   │   ├── schemas/
│   │   ├── examples/
│   │   ├── tests/
│   │   └── README.md
│   │
│   ├── vehicle/
│   ├── industrial/
│   └── enterprise/
│
├── examples/
│   ├── core/
│   ├── home/
│   ├── vehicle/
│   ├── industrial/
│   └── agent/
│
├── sdk/
│   ├── python/
│   ├── typescript/
│   └── dart/
│
├── tools/
│   ├── validator/
│   ├── converter/
│   └── inspector/
│
├── tests/
│   ├── conformance/
│   ├── interoperability/
│   ├── security/
│   └── fixtures/
│
└── proposals/
    ├── RFC-0001-object-identity.md
    ├── RFC-0002-action-contract.md
    ├── RFC-0003-domain-extension.md
    ├── RFC-0004-package-format.md
    ├── RFC-0005-agent-interface.md
    └── RFC-0006-synchronization.md
```

该仓库结构属于提案。首个公开版本可以适当简化。

---

# 24. 治理与演进

## 24.1 治理原则

AMO SHOULD 通过透明的贡献和评审流程，作为开放标准进行维护。

项目 SHOULD 支持：

- 公开提案。
- 开放的问题跟踪。
- 版本化规范。
- 透明的变更日志。
- 扩展注册。
- 一致性测试。
- 社区评审。

## 24.2 维护者

项目 SHOULD 建立 AMO Maintainer（维护者）团队，负责：

- 评审规范变更。
- 管理 Core 发布。
- 维护注册表。
- 评审扩展。
- 发布兼容性指导。
- 解决规范歧义。

## 24.3 RFC 流程

重大变更 SHOULD 通过 RFC 流程提出。

推荐 RFC 阶段：

```text
草案
  |
  v
社区评审
  |
  v
维护者评审
  |
  v
接受 / 拒绝
  |
  v
实施
  |
  v
发布
```

## 24.4 当前 RFC 列表

|RFC|主题|优先级|
|---|---|---|
|RFC-0001|对象身份|P0|
|RFC-0002|Action Contract|P0|
|RFC-0003|领域扩展|P0|
|RFC-0004|Package 格式|P0|
|RFC-0005|Agent 接口|P1|
|RFC-0006|同步机制|P1|
|RFC-0007|安全与信任|P1|
|RFC-0008|Home 0.2.0 可选 Profiles|P0|

## 24.5 当前许可安排

当前仓库采用按组件区分的开放许可，允许多人、团队及企业将 Core 用于商业产品：

|组件|许可协议|
|---|---|
|规范文档|CC BY 4.0|
|JSON Schema|Apache-2.0|
|SDK|Apache-2.0|
|Validator|Apache-2.0|
|示例代码|Apache-2.0|
|领域扩展|由各扩展单独声明|

AMO 名称、Logo 和认证标识适用独立的商标政策，不随上述许可授权。企业工具、技术支持、托管和官方认证属于商业增值服务，不得改变 Core 的开放使用。完整规则见 [`LICENSE`](../LICENSE)、[`TRADEMARK.md`](../TRADEMARK.md)和 [`COMMERCIAL.md`](../COMMERCIAL.md)。

---

# 25. 路线图

## 阶段 1——Core 标准统一

优先级：P0

交付内容：

- AMO Core V0.2 规范。
- 统一的 Core 对象结构。
- Object Identity 规范。
- Domain Extension 规范。
- Core 对象 JSON Schema。
- Home Extension 初始 Schema。
- 基础一致性测试用例。

发布目标：

**AMO Core V0.2 公开预览版**

## 阶段 2——Agent 互操作

优先级：P0 / P1

交付内容：

- Action Contract。
- 授权与审批模型。
- 执行结果 Schema。
- 错误代码注册表。
- 幂等性要求。
- 审计事件要求。
- AMO Agent Specification。

发布目标：

**AMO Agent 互操作预览版**

## 阶段 3——Package 与安全

优先级：P1

交付内容：

- 可移植 `.amo` Package 规范。
- 完整的导入/导出语义。
- 身份与关系保留。
- 完整性验证。
- 签名与加密设计。
- 安全导入要求。

发布目标：

**AMO 可移植数据包预览版**

## 阶段 4——SDK 与 Validator

优先级：P1

交付内容：

- Python SDK。
- TypeScript SDK。
- Dart SDK。
- Core Validator。
- Extension Validator。
- Migration Converter。
- 自动化一致性测试。

发布目标：

**AMO 开发者工具包**

## 阶段 5——生态系统

优先级：P2

交付内容：

- 公开扩展注册表。
- 第三方实现示例。
- 更多行业扩展。
- 跨 Agent 演示。
- 社区治理。

发布目标：

**AMO 开放生态**

---

# 26. 公开预览版发布检查清单

在发布 AMO Core V0.2.0 公开预览版之前，项目 SHOULD 核查以下事项。

## 规范

- 已定义 Core 对象模型。
- 已记录必填字段和可选字段。
- 已记录 Object Identity 规则。
- 已记录 Relation 语义。
- 已区分 Capability 与 Policy。
- 已记录 Evidence 和 Memory 语义。
- 已记录 Event 结构。
- 已记录扩展边界。
- 已记录 Action Contract。
- 已记录版本兼容规则。

## Schema 与示例

- 已提供 Core JSON Schema。
- 对象示例通过验证。
- Action 示例通过验证。
- 已提供无效示例。
- 已提供扩展示例。
- 已提供 Home Extension 映射。

## 互操作性

- 未知扩展能够得到保留。
- 未知字段能够被安全处理。
- 对象标识符在迁移后仍然保留。
- 关系引用能够被解析。
- 已测试 Action 授权失败。
- 已测试版本冲突。

## 文档与治理

- 已提供 README。
- 已声明许可协议。
- 已提供贡献规则。
- 已维护版本历史。
- 已提供公开反馈渠道。
- 已记录已知限制。

**重要说明：** 本清单描述的是建议的发布门槛。仅仅存在本文档，并不意味着所有项目都已经完成实施或通过测试。

---

# 27. V0.2 公开预览版的已知限制

AMO V0.2 是初始公开预览版，仍有若干领域需要进一步规范。

## 27.1 JSON Schema 形式化

本文档描述的是概念模型和结构模型。

本修订已提供 `schemas/` 下的 Core Object、Action Request、Action Result 与 Home Extension 最小 JSON Schema，以及本地校验工具和测试。2026-11-15 另加入 Memory、Evidence、Event、Asset、Region 与 Embedding Reference 的 Draft 配套记录 Schema，见 [AMO-Records.md](AMO-Records.md)；这些 Schema 尚未定稿，当前配套也不是正式认证套件，不能仅凭 Schema 通过宣称完整一致性。

## 27.2 Agent 传输

Action Contract 定义了操作语义，但没有完整定义传输协议。

REST、MCP、本地 Agent 接口和 SDK 集成应在 AMO Agent Specification 中讨论。

AMO 并不寻求替代 MCP。

MCP 可以提供 Agent 到工具的连接能力，而 AMO 提供 Agent 用于理解和管理对象的通用语义模型。

## 27.3 Package 格式

本文尚未完整规定 `.amo` Package 格式。

Manifest 结构、归档布局、校验和、签名、加密、导入事务和恢复行为都需要单独的规范。

## 27.4 同步机制

分布式同步、因果顺序、冲突解决和多设备一致性仍需进一步研究。

AMO Core 不强制使用 CRDT 或任何特定同步算法。

## 27.5 行业合规

面向医疗健康和工业控制等受监管行业的扩展，需要额外的领域特定安全、隐私和合规要求。

AMO Core 本身并不构成监管合规认证。

## 27.6 扩展注册表

命名空间所有权、注册评审、弃用和扩展兼容策略仍需建立正式的注册流程。

---

# 28. 结论

AMO 旨在为下一代 AI 管理型应用和 Agent 系统提供共同基础。

随着 AI 从回答问题逐步走向理解和操作现实世界中的对象，共享的对象模型将变得越来越重要。

AMO Core 定义通用语义层。

领域扩展提供行业特定结构。

Action Contract 为经过授权的操作建立共同基础。

Evidence、Event 和 Memory 为可追溯的 AI 交互提供所需上下文。

计划以 **家里有** 为首个对照适配及验收对象，验证这些原则在真实家庭数据和 AI Agent 工作流中的可行性。当前应用尚未完成本基线改造，不能将计划视为已通过验收。

长期目标是让不同应用和 Agent 能够理解并管理同一批对象，而不依赖某一个供应商、某一个数据库、某一个 AI 模型或某一种应用框架。

**AMO — 面向 AI 系统与 Agent 的通用对象语言。**

---

# 附录 A. Core 字段参考

|字段|类型|必填|说明|
|---|---|---|---|
|amo_version|string|是|Core 规范版本|
|object_id|string|是|稳定的对象标识符|
|object_type|string|是|带命名空间的对象类型|
|schema_version|string|是|对象 Schema 版本|
|identity|object|是|身份元数据|
|state|object|是|当前状态|
|relations|array|是|对象关系|
|capabilities|array|是|支持的操作|
|policy|object|是|访问策略|
|evidence_refs|array|否|证据引用|
|event_refs|array|否|事件引用|
|memory_refs|array|否|记忆引用|
|embedding_refs|array|否|向量引用|
|extensions|object|否|领域特定属性|
|created_at|datetime|是|创建时间|
|updated_at|datetime|是|最后更新时间|

---

# 附录 B. 推荐的 Core 注册表

以下注册表 SHOULD 独立于 Core 文档进行维护。

|注册表|示例|
|---|---|
|对象类型|`amo.core:OBJECT`|
|关系类型|`amo.core:LOCATED_IN`|
|能力|`amo.core:READ`|
|证据类型|`AI_INFERENCE`|
|事件类型|`OBJECT_UPDATED`|
|Actor 类型|`AGENT`|
|Action 类型|`amo.core:UPDATE`|
|可见性类型|`PRIVATE`|
|Action 状态|`SUCCEEDED`|
|错误代码|`VERSION_CONFLICT`|

注册表条目 SHOULD 包含：

- 稳定标识符。
- 人类可读名称。
- 说明。
- 命名空间。
- 版本或生命周期状态。
- 维护者。
- 适用时的弃用信息。

---

# 附录 C. 术语表

|术语|定义|
|---|---|
|AMO|AI Managed Object（AI 管理对象）|
|Core Object|AMO 通用受管理实体|
|Object Identity|对象的稳定身份|
|State|对象当前状态|
|Relation|对象之间的语义连接|
|Capability|对象支持的操作|
|Policy|访问与授权规则|
|Actor|用户、Agent、应用或服务|
|Action|结构化操作请求|
|Evidence|支持某项声明的信息|
|Event|被记录的发生事项|
|Memory|持久化上下文信息|
|Embedding|向量表示|
|Extension|领域特定 Schema 补充|
|Reference Implementation|展示 AMO 采用方式的应用|
|Conformance|符合已定义的 AMO 要求|

---

# 附录 D. 设计决策与待讨论问题

以下决策 SHOULD 在稳定版 V1.0 发布前，通过公开 RFC 流程解决。

|主题|当前提案|待讨论问题|
|---|---|---|
|Object ID|带命名空间的稳定 ID|是否必须建立统一的全局命名空间注册表？|
|State version|整数版本|是否应使用独立的 revision ID 表示修订？|
|Relations|有向源对象—目标对象模型|是否应正式定义关系基数？|
|Capability|对象支持的操作|Capability 是否应支持继承？|
|Policy|访问规则|Core 是否应标准化完整的策略表达式语言？|
|Evidence|独立证据记录|是否所有实现都应支持独立寻址 Evidence？|
|Memory|独立记忆记录|应如何标准化 Memory 的过期和删除？|
|Event|历史发生事项|是否所有状态变更都必须生成不可变事件记录？|
|Action|请求/结果契约|长时间运行的 Action 是否必须提供轮询模型？|
|Idempotency|幂等键|应建议多长的保留期限？|
|Extension|带命名空间的数据|应如何处理扩展所有权和验证？|
|Package|独立规范|是否应要求 `.amo` 默认使用 ZIP 作为归档格式？|
|Sync|独立规范|应标准化哪些冲突解决机制？|

---

# 附录 E. 下一版本建议

本次已交付最小 Core/Home/Action Schema、Python Validator、示例和静态回归测试。它们是预览实施材料，不是完整行为认证套件；后续里程碑应补齐与定稿。

建议实施顺序：

1. 完成 Core JSON Schema 定稿。
2. 定义 Object Type 和 Relation Type 注册表。
3. 定义 Domain Extension Manifest Schema。
4. 扩展并验证 `amo.home` 最小定义在真实应用中的覆盖范围。
5. 定稿 Action Request/Result，并补齐独立记录 Schema。
6. 加固已有 Python Validator 及跨语言 fixtures。
7. 为现有家庭应用构建迁移适配器。
8. 在已有静态测试之上建立真实应用的并发、授权、幂等恢复与迁移保真测试。
9. 发布公开预览版仓库。
10. 在冻结 V1.0 架构之前收集反馈。

**AMO Core 核心规范 V0.2.0——公开预览版结束。**
