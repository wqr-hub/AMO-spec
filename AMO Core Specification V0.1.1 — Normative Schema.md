# AMO Core Specification V0.1.1 — Normative Schema

> **AMO — AI Managed Object**  
> **Version:** 0.1.1  
> **Status:** Draft / Normative  
> **Schema Draft:** `https://amo.ai/schema/0.1.1/amo.schema.json`
> 
> 本版本开始从“概念规范”进入**可开发、可验证、可实现**的 Normative Schema 阶段。
> 
> 以下定义优先基于现有「家里有」数据模型中的 `Family / HomeSpace / Item / ItemInstance / Inventory / FamilyMemory / Event / Embedding` 等概念，再进行跨行业抽象。现有需求文档已经明确将家庭空间、物品、行为和 AI 记忆作为长期数据资产，并采用关系数据 + 向量检索支撑 AI 查询和推理。

---

# 0. Normative Language

本规范使用以下术语：

|术语|含义|
|---|---|
|**MUST**|必须|
|**MUST NOT**|禁止|
|**REQUIRED**|必需|
|**SHOULD**|建议|
|**SHOULD NOT**|不建议|
|**MAY**|可选|
|**OPTIONAL**|可选|

V0.1.1 的目标不是规定数据库实现，而是规定：

> **一个合法 AMO 在语义和 JSON 层面必须长什么样。**

---

# 1. AMO Object JSON Schema

## 1.1 根对象

AMO Object 的最小结构：

```
{
  "$schema": "https://amo.ai/schema/0.1.1/amo.schema.json",

  "object_id": "amo_01J...",
  "object_type": "ITEM_INSTANCE",
  "schema_version": "0.1.1",

  "identity": {},
  "state": {},
  "relations": [],
  "capabilities": [],
  "policy": {},
  "evidence": [],
  "memory_refs": [],
  "embedding_refs": [],

  "metadata": {}
}
```

### REQUIRED

```
object_id
object_type
schema_version
identity
state
```

### OPTIONAL

```
relations
capabilities
policy
evidence
memory_refs
embedding_refs
metadata
```

---

## 1.2 JSON Schema

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://amo.ai/schema/0.1.1/amo.schema.json",

  "title": "AI Managed Object",
  "description": "Core normative schema for an AI Managed Object.",

  "type": "object",

  "required": [
    "object_id",
    "object_type",
    "schema_version",
    "identity",
    "state"
  ],

  "properties": {
    "$schema": {
      "type": "string"
    },

    "object_id": {
      "$ref": "#/$defs/ObjectId"
    },

    "object_type": {
      "$ref": "#/$defs/ObjectType"
    },

    "schema_version": {
      "type": "string",
      "pattern": "^0\\.1\\.1$"
    },

    "identity": {
      "$ref": "#/$defs/Identity"
    },

    "state": {
      "$ref": "#/$defs/State"
    },

    "relations": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/Relation"
      }
    },

    "capabilities": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/Capability"
      },
      "uniqueItems": true
    },

    "policy": {
      "$ref": "#/$defs/Policy"
    },

    "evidence": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/Evidence"
      }
    },

    "memory_refs": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/MemoryReference"
      }
    },

    "embedding_refs": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/EmbeddingReference"
      }
    },

    "metadata": {
      "type": "object",
      "additionalProperties": true
    }
  },

  "additionalProperties": false,

  "$defs": {}
}
```

这里的 `$defs` 将由后面的 9 个规范共同组成。

---

# 2. Object Type Registry

Object Type Registry 负责回答：

> **“这个 AMO 到底是什么类型的对象？”**

## 2.1 Core Object Types

V0.1.1 定义以下 Core Types：

```
FAMILY
SPACE
ITEM
ITEM_INSTANCE
MEMORY
REMINDER
```

### 2.1.1 FAMILY

表示：

> 一个具有共同数据边界、成员关系或管理范围的组织单元。

例如：

```
Taylor家庭
办公室A
某企业
```

---

### 2.1.2 SPACE

表示：

> 可以承载、包含或定位其他对象的空间实体。

例如：

```
家
厨房
冰箱
冰箱冷藏室
第二层
车库
办公室
仓库
```

当前「家里有」已经采用 `HomeSpace` 树结构表示：

```
家
└── 厨房
    └── 冰箱
        └── 冷藏
            └── 第二层
```

这正是 AMO `SPACE` 的第一个 Reference Implementation。

---

### 2.1.3 ITEM

表示：

> 对某类实体的抽象描述，而不是一个具体实例。

例如：

```
香蕉
牛奶
iPhone
洗衣机
```

对应现有系统中的 `Item`。

---

### 2.1.4 ITEM_INSTANCE

表示：

> 一个具体存在、可以被 AI 独立管理的实体实例。

例如：

```
我家现在的香蕉
我的 iPhone 16 Pro
办公室 301 的打印机
```

这是 AMO V0.1.1 最重要的 Object Type。

---

### 2.1.5 MEMORY

表示：

> AI 对对象、家庭、环境或行为形成的长期记忆。

例如：

```
牛奶通常放在冰箱门
水果通常放第二层
用户喜欢周日采购
```

现有系统已有 `family_memory`，其包含 `memory_type / content / source / confidence / status` 等字段，可以作为这一 Core Type 的参考实现。

---

### 2.1.6 REMINDER

表示：

> 针对对象或状态变化产生的持续关注事项。

例如：

```
香蕉可能快吃完
牛奶即将过期
滤芯需要更换
设备需要维护
```

---

# 2.2 Object Type Registry Schema

未来允许扩展：

```
{
  "object_type": "ITEM_INSTANCE",
  "namespace": "amo.core",
  "version": "0.1.1"
}
```

Domain Extension：

```
{
  "object_type": "VEHICLE",
  "namespace": "amo.vehicle",
  "version": "0.1.0"
}
```

工业：

```
{
  "object_type": "EQUIPMENT",
  "namespace": "amo.industrial",
  "version": "0.1.0"
}
```

因此：

> Core Registry 不应该试图穷举现实世界所有实体。

---

# 3. State Schema

State 描述：

> **对象当前已知状态。**

这是 AMO 的核心 Truth Layer。

---

## 3.1 State 基础结构

```
{
  "state": {
    "status": "ACTIVE",
    "observed_at": "2026-10-08T10:00:00Z",
    "updated_at": "2026-10-08T10:05:00Z",

    "values": {
      "quantity": 2,
      "unit": "piece"
    }
  }
}
```

---

## 3.2 State Schema

```
{
  "$defs": {
    "State": {
      "type": "object",

      "required": [
        "status"
      ],

      "properties": {
        "status": {
          "type": "string",
          "minLength": 1
        },

        "observed_at": {
          "type": "string",
          "format": "date-time"
        },

        "updated_at": {
          "type": "string",
          "format": "date-time"
        },

        "values": {
          "type": "object",
          "additionalProperties": true
        }
      },

      "additionalProperties": false
    }
  }
}
```

### 为什么使用 `values`

而不是：

```
{
  "quantity": 2,
  "temperature": 5,
  "battery": 82
}
```

全部写入 Core？

因为不同领域 State 完全不同。

所以：

```
AMO Core
    ↓
State
    ↓
Domain State Extension
```

例如 Home：

```
{
  "values": {
    "quantity": 2,
    "unit": "piece",
    "location_id": "space_002"
  }
}
```

Vehicle：

```
{
  "values": {
    "battery_level": 82,
    "odometer": 32500
  }
}
```

Industrial：

```
{
  "values": {
    "temperature": 72.4,
    "pressure": 1.2
  }
}
```

---

# 4. Relation Schema

Relation 描述：

> **对象与对象之间的语义关系。**

---

## 4.1 Schema

```
{
  "$defs": {
    "Relation": {
      "type": "object",

      "required": [
        "type",
        "target_id"
      ],

      "properties": {
        "relation_id": {
          "$ref": "#/$defs/ObjectId"
        },

        "type": {
          "type": "string",
          "pattern": "^[A-Z][A-Z0-9_]*$"
        },

        "target_id": {
          "$ref": "#/$defs/ObjectId"
        },

        "attributes": {
          "type": "object",
          "additionalProperties": true
        },

        "valid_from": {
          "type": "string",
          "format": "date-time"
        },

        "valid_to": {
          "type": "string",
          "format": "date-time"
        },

        "confidence": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        }
      },

      "additionalProperties": false
    }
  }
}
```

---

## 4.2 Core Relations

V0.1.1 定义：

```
CONTAINS
CONTAINED_BY

LOCATED_IN
HAS_LOCATION

PART_OF
HAS_PART

RELATED_TO

OWNED_BY
USED_BY

DEPENDS_ON

DERIVED_FROM
```

其中部分关系天然成对：

```
CONTAINS
↔ CONTAINED_BY

LOCATED_IN
↔ HAS_LOCATION

PART_OF
↔ HAS_PART
```

---

## 4.3 关系不是图数据库

AMO 不要求：

```
Neo4j
```

也不要求：

```
Graph DB
```

Relation 可以直接存：

```
PostgreSQL
SQLite
Document DB
Graph DB
```

AMO 规定的是：

> **关系语义，而不是关系存储技术。**

---

# 5. Capability Schema

Capability 是 AMO 最重要的 AI-native 特征之一。

它描述：

> **AI 或其他 Actor 可以对该对象执行什么类型的操作。**

---

## 5.1 简单形式

```
{
  "capabilities": [
    "QUERY",
    "UPDATE_STATE",
    "MOVE"
  ]
}
```

---

## 5.2 V0.1.1 Schema

```
{
  "$defs": {
    "Capability": {
      "type": "string",
      "pattern": "^[A-Z][A-Z0-9_]*$",
      "minLength": 1
    }
  }
}
```

V0.1.1 先保持简单。

---

## 5.3 Core Capabilities

建议定义：

```
QUERY
READ_STATE
UPDATE_STATE

CREATE
UPDATE
ARCHIVE

MOVE
ADD_RELATION
REMOVE_RELATION

SET_REMINDER
```

但需要强调：

> Capability 不代表当前 Actor 一定拥有执行权限。

例如：

```
Object:
capability = MOVE
```

还必须经过：

```
Policy
+
Actor Authorization
```

---

# 6. Policy Schema

Policy 解决：

> **谁可以访问 AMO，以及可以做什么。**

---

## 6.1 Schema

```
{
  "$defs": {
    "Policy": {
      "type": "object",

      "properties": {
        "visibility": {
          "type": "string",
          "enum": [
            "PUBLIC",
            "SHARED",
            "PRIVATE",
            "RESTRICTED"
          ]
        },

        "owner_id": {
          "type": [
            "string",
            "null"
          ]
        },

        "allowed_actor_ids": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/ObjectId"
          },
          "uniqueItems": true
        },

        "read": {
          "type": "boolean",
          "default": true
        },

        "update": {
          "type": "boolean",
          "default": false
        },

        "delete": {
          "type": "boolean",
          "default": false
        },

        "metadata": {
          "type": "object",
          "additionalProperties": true
        }
      },

      "required": [
        "visibility"
      ],

      "additionalProperties": false
    }
  }
}
```

---

## 6.2 Policy 原则

特别重要：

```
Capability ≠ Permission
```

例如：

```
Capability:
MOVE

Policy:
update = false
```

最终：

```
AI 可以理解“它能被移动”
但不能移动它。
```

这为未来家庭、企业、工业权限系统留下空间。

---

# 7. Evidence Schema

Evidence 用于记录：

> **这个事实/状态/记忆为什么存在？**

---

## 7.1 Schema

```
{
  "$defs": {
    "Evidence": {
      "type": "object",

      "required": [
        "type"
      ],

      "properties": {
        "evidence_id": {
          "$ref": "#/$defs/ObjectId"
        },

        "type": {
          "type": "string",
          "pattern": "^[A-Z][A-Z0-9_]*$"
        },

        "source_id": {
          "type": [
            "string",
            "null"
          ]
        },

        "source_type": {
          "type": [
            "string",
            "null"
          ]
        },

        "confidence": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        },

        "observed_at": {
          "type": "string",
          "format": "date-time"
        },

        "created_at": {
          "type": "string",
          "format": "date-time"
        },

        "metadata": {
          "type": "object",
          "additionalProperties": true
        }
      },

      "additionalProperties": false
    }
  }
}
```

---

## 7.2 Core Evidence Types

```
USER_INPUT
USER_CONFIRMATION

PHOTO_RECOGNITION
VIDEO_RECOGNITION
OCR
VOICE

SENSOR
DEVICE

AI_INFERENCE
IMPORT
SYSTEM
```

---

## 7.3 Evidence 的关键原则

AI 识别：

```
香蕉
confidence = 0.94
```

不应该与：

```
用户确认：
“是香蕉”
```

具有完全相同的语义权重。

因此 Evidence 必须保留：

```
source
type
confidence
timestamp
```

这使 AMO 天然支持：

```
Observation
↓
Inference
↓
Confirmation
↓
Fact
```

---

# 8. Memory Schema

Memory 与 State 严格区分。

---

## 8.1 Schema

```
{
  "$defs": {
    "MemoryReference": {
      "type": "object",

      "required": [
        "memory_id"
      ],

      "properties": {
        "memory_id": {
          "$ref": "#/$defs/ObjectId"
        },

        "type": {
          "type": "string",
          "pattern": "^[A-Z][A-Z0-9_]*$"
        },

        "confidence": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        }
      },

      "additionalProperties": false
    }
  }
}
```

这里 Object 只保存：

```
memory_refs
```

而不是把完整 Memory 内容嵌入 Object。

---

# 9. Event Schema

Event 是 AMO 的历史层。

---

## 9.1 Schema

```
{
  "$defs": {
    "Event": {
      "type": "object",

      "required": [
        "event_id",
        "event_type",
        "object_id",
        "timestamp"
      ],

      "properties": {
        "event_id": {
          "$ref": "#/$defs/ObjectId"
        },

        "event_type": {
          "type": "string",
          "pattern": "^[A-Z][A-Z0-9_]*$"
        },

        "object_id": {
          "$ref": "#/$defs/ObjectId"
        },

        "actor_id": {
          "type": [
            "string",
            "null"
          ]
        },

        "timestamp": {
          "type": "string",
          "format": "date-time"
        },

        "before": {
          "type": [
            "object",
            "null"
          ],
          "additionalProperties": true
        },

        "after": {
          "type": [
            "object",
            "null"
          ],
          "additionalProperties": true
        },

        "source": {
          "type": [
            "string",
            "null"
          ]
        },

        "metadata": {
          "type": "object",
          "additionalProperties": true
        }
      },

      "additionalProperties": false
    }
  }
}
```

---

## 9.2 Core Event Types

```
CREATED
UPDATED
ARCHIVED
DELETED

OBSERVED

STATE_CHANGED

RELATION_ADDED
RELATION_REMOVED

CAPABILITY_CHANGED

POLICY_CHANGED
```

---

# 10. Embedding Reference Schema

Embedding 是：

> **AI Index，而不是 Object Truth。**

---

## 10.1 Schema

```
{
  "$defs": {
    "EmbeddingReference": {
      "type": "object",

      "required": [
        "type",
        "model",
        "dimension"
      ],

      "properties": {
        "embedding_id": {
          "$ref": "#/$defs/ObjectId"
        },

        "type": {
          "type": "string",
          "enum": [
            "SEMANTIC",
            "VISUAL",
            "MULTIMODAL",
            "AUDIO"
          ]
        },

        "model": {
          "type": "string",
          "minLength": 1
        },

        "model_version": {
          "type": [
            "string",
            "null"
          ]
        },

        "dimension": {
          "type": "integer",
          "minimum": 1
        },

        "storage_ref": {
          "type": [
            "string",
            "null"
          ]
        },

        "created_at": {
          "type": "string",
          "format": "date-time"
        }
      },

      "additionalProperties": false
    }
  }
}
```

---

# 11. ObjectId Schema

所有 AMO 对象、关系、事件、记忆等统一：

```
{
  "$defs": {
    "ObjectId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 128,
      "pattern": "^[A-Za-z0-9._:-]+$"
    }
  }
}
```

V0.1.1 **不强制 UUID/ULID**。

原因是：

```
AMO Standard
```

应该定义：

> 唯一性

而不是：

> 某一种 ID 算法。

---

# 12. Identity Schema

前面的 Object Schema 还缺一个正式定义，因此 V0.1.1 一并补齐：

```
{
  "$defs": {
    "Identity": {
      "type": "object",

      "required": [
        "name"
      ],

      "properties": {
        "name": {
          "type": "string",
          "minLength": 1,
          "maxLength": 512
        },

        "canonical_type": {
          "type": [
            "string",
            "null"
          ]
        },

        "category": {
          "type": [
            "string",
            "null"
          ]
        },

        "external_ids": {
          "type": "array",

          "items": {
            "type": "object",

            "required": [
              "namespace",
              "id"
            ],

            "properties": {
              "namespace": {
                "type": "string"
              },

              "id": {
                "type": "string"
              }
            },

            "additionalProperties": false
          }
        }
      },

      "additionalProperties": false
    }
  }
}
```

---

# 13. 完整 AMO V0.1.1 Object

现在可以组合成正式的最小 AMO：

```
{
  "$schema": "https://amo.ai/schema/0.1.1/amo.schema.json",

  "object_id": "amo_banana_001",
  "object_type": "ITEM_INSTANCE",
  "schema_version": "0.1.1",

  "identity": {
    "name": "香蕉",
    "canonical_type": "FOOD",
    "category": "FRUIT"
  },

  "state": {
    "status": "ACTIVE",

    "observed_at": "2026-10-08T10:00:00Z",

    "values": {
      "quantity": 2,
      "unit": "piece",
      "location_id": "amo_space_fridge_02"
    }
  },

  "relations": [
    {
      "type": "LOCATED_IN",
      "target_id": "amo_space_fridge_02"
    }
  ],

  "capabilities": [
    "QUERY",
    "READ_STATE",
    "UPDATE_STATE",
    "MOVE",
    "SET_REMINDER"
  ],

  "policy": {
    "visibility": "SHARED",
    "read": true,
    "update": true,
    "delete": false
  },

  "evidence": [
    {
      "evidence_id": "evidence_001",
      "type": "PHOTO_RECOGNITION",
      "source_id": "scan_001",
      "source_type": "SCAN",
      "confidence": 0.94,
      "observed_at": "2026-10-08T10:00:00Z"
    }
  ],

  "memory_refs": [
    {
      "memory_id": "memory_001",
      "type": "HOUSEHOLD_HABIT",
      "confidence": 0.88
    }
  ],

  "embedding_refs": [
    {
      "embedding_id": "embedding_001",
      "type": "MULTIMODAL",
      "model": "example-embedding-model",
      "model_version": "1",
      "dimension": 1024,
      "storage_ref": "vector://embedding_001"
    }
  ],

  "metadata": {
    "created_at": "2026-10-08T10:00:00Z"
  }
}
```

---

# 14. V0.1.1 Core Object 关系

现在整个 Core 可以正式画成：

```
                       ┌─────────────┐
                       │ AMO Object  │
                       └──────┬──────┘
                              │
       ┌──────────────┬───────┼────────┬──────────────┐
       ↓              ↓       ↓        ↓              ↓
   Identity         State  Relation Capability      Policy
       │              │       │        │              │
       │              │       │        │              │
       └──────────────┴───────┼────────┴──────────────┘
                              │
                     ┌────────┴────────┐
                     ↓                 ↓
                  Evidence           Memory
                     │                 │
                     └────────┬────────┘
                              ↓
                           Event
                              │
                              ↓
                         Embedding
```

其中最重要的层级关系是：

```
                    AMO
                     │
           ┌─────────┴─────────┐
           │                   │
        Truth Layer         AI Layer
           │                   │
      Identity/State      Memory/Evidence
      Relation/Policy     Embedding
      Capability          Inference
           │                   │
           └─────────┬─────────┘
                     ↓
                   Event
```

---

# 15. V0.1.1 的规范边界

这一版正式确定：

|模块|Core|说明|
|---|---|---|
|Object|✅|核心|
|Identity|✅|核心|
|State|✅|核心 Truth|
|Relation|✅|核心|
|Capability|✅|AI 操作能力|
|Policy|✅|权限/治理|
|Evidence|✅|来源/可信度|
|Memory|✅|AI 长期记忆|
|Event|✅|历史变化|
|Embedding Reference|✅|AI 索引引用|
|Vector 本体|❌|不属于 Core|
|LLM|❌|Implementation|
|Prompt|❌|AI Capability Layer|
|MCP|❌|Protocol|
|REST|❌|Transport|
|PostgreSQL|❌|Storage|
|Graph DB|❌|Storage|
|Home Inventory|❌|Domain Extension|
|Vehicle|❌|Domain Extension|
|Industrial|❌|Domain Extension|

---

# 16. 最关键的三个设计决定

我建议把下面三个决定直接写进 **AMO V0.1.1 Normative Principles**。

### ① State 是事实层

```
State
=
当前已知事实
```

而：

```
Embedding
Memory
AI Inference
```

不能反过来成为事实的唯一来源。

---

### ② Evidence 是 AI 可解释性的基础

```
Fact
 ↓
Evidence
 ↓
Confidence
 ↓
AI Reasoning
```

这样 AMO 天生适合 Agent，而不仅仅是数据交换。

---

### ③ Capability + Policy 才构成 Agent Action Boundary

```
Object
  │
  ├── Capability
  │       ↓
  │    “能做什么”
  │
  └── Policy
          ↓
       “谁能做”
```

最终：

```
Agent
 ↓
Resolve Object
 ↓
Check Capability
 ↓
Check Policy
 ↓
Action
 ↓
Event
 ↓
State
```

这将成为 AMO 区别于普通 Entity Schema / JSON Schema / Digital Twin 数据格式的核心之一。

---

# 17. 建议的 V0.1.1 仓库产物

这一阶段不要只保留文档，应该同时产出：

```
amo-spec/
│
├── specification/
│   └── AMO-Core-0.1.1.md
│
├── schema/
│   ├── amo.schema.json
│   ├── object-type.schema.json
│   ├── state.schema.json
│   ├── relation.schema.json
│   ├── capability.schema.json
│   ├── policy.schema.json
│   ├── evidence.schema.json
│   ├── memory.schema.json
│   ├── event.schema.json
│   └── embedding-reference.schema.json
│
├── registry/
│   ├── object-types.json
│   ├── relations.json
│   ├── capabilities.json
│   └── evidence-types.json
│
├── examples/
│   ├── home/
│   │   ├── banana.json
│   │   └── refrigerator.json
│   ├── vehicle/
│   │   └── vehicle.json
│   └── industrial/
│       └── equipment.json
│
└── tests/
    ├── valid/
    └── invalid/
```