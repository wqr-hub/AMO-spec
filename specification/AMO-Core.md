# AMO Core Specification V0.2.0

## Public Preview - Open Standard for AI-Managed Objects

- **Document Status:** Public Preview / Draft
- **Version:** 0.2.0
- **Release Date:** 2026-11-10
- **Project:** AMO - AI Managed Object
- **Specification Type:** Core Data Model Specification
- **License:** Specification documents use CC BY 4.0; schemas, code, tests, and examples use Apache-2.0. See [`LICENSE`](../LICENSE)
- **Repository Name Proposal:** `amo-standard`
- **Baseline Revision:** 2026-11-11. See [`implementation-baseline.md`](implementation-baseline.md)

---

# 1. Introduction

## 1.1 What is AMO?

AMO (AI Managed Object) is an open standard for representing, understanding, managing, and exchanging real-world objects and their associated data in AI applications and Agent systems.

AMO aims to establish a unified object model that allows different applications, AI models, and Agents to understand the same objects without depending on a specific application's internal database structure.

AMO is designed for:

- AI-native applications.

- AI Agents and autonomous workflows.

- Personal and family data management.

- Enterprise information systems.

- Industrial equipment and asset management.

- Vehicle and smart-device management.

- Multimodal object recognition and retrieval.

- Cross-application data exchange.


AMO is not an application framework, database, AI model, or Agent execution platform.

It defines a common semantic foundation for AI-managed data and objects.

## 1.2 Core Vision

**Make real-world objects understandable, manageable, and transferable across AI systems.**

An AMO-compatible system should enable an AI Agent to:

1. Discover available objects and their types.

2. Understand an object's identity and current state.

3. Understand relationships between objects.

4. Determine what operations an object supports.

5. Evaluate whether an operation is authorized.

6. Execute permitted operations through a defined contract.

7. Preserve evidence, events, and memory associated with objects.

8. Exchange object data with other compatible systems.


## 1.3 Design Principles

### Universal Object Model

Different industries should be able to represent their managed entities using a shared Core model.

### Domain Extensibility

Industry-specific information belongs in extensions rather than being embedded in the Core specification.

### AI-Native

The data model should support observations, inferences, evidence, memory, and multimodal references.

### Agent-Ready

Objects should expose standardized capabilities and support structured, authorized operations.

### Interoperability

Different implementations should be able to exchange and interpret AMO objects.

### Data Ownership

Data owners should retain control over access, export, portability, and sharing.

### Implementation Independence

AMO does not prescribe a particular database, programming language, AI model, cloud provider, or Agent framework.

---

# 2. Scope and Architecture

## 2.1 Specification Scope

AMO V0.2 defines the following Core components:

|Component|Responsibility|
|---|---|
|Object|Unified managed entity|
|Identity|Stable object identity|
|State|Current object state|
|Relation|Relationships between objects|
|Capability|Operations an object supports|
|Policy|Access and authorization rules|
|Evidence|Supporting information for claims|
|Event|Historical changes and activities|
|Memory|Persistent contextual information|
|Embedding Reference|Reference to AI vector representations|
|Domain Extension|Industry-specific object definitions|
|Action Contract|Standardized operation request and result|
|Versioning|Schema and object evolution|

## 2.2 Three-Layer Architecture

AMO adopts a three-layer architecture.

```
+------------------------------------------------------+
|                Application Layer                     |
|                                                      |
|  Home Apps | Enterprise | Vehicle | Industrial       |
|  Healthcare | Workflow | Personal AI                 |
+------------------------------------------------------+
                         |
                         v
+------------------------------------------------------+
|              AMO Domain Extensions                   |
|                                                      |
|  amo.home | amo.vehicle | amo.enterprise             |
|  amo.industrial | amo.healthcare | amo.workflow      |
+------------------------------------------------------+
                         |
                         v
+------------------------------------------------------+
|                  AMO Core                            |
|                                                      |
|  Object | Identity | State | Relation                |
|  Capability | Policy | Evidence | Event              |
|  Memory | Embedding Reference | Action               |
+------------------------------------------------------+
```

### AMO Core

Defines common object semantics and interoperability rules.

### Domain Extensions

Define additional object types, properties, relations, and capabilities for specific industries.

### Applications and Reference Implementations

Implement AMO Core and selected extensions in actual products.

## 2.3 Specification Boundaries

AMO Core does not define:

- Database storage engines.

- Authentication provider implementations.

- AI model architecture or training methods.

- Vector database implementation.

- User interface design.

- Agent planning algorithms.

- Payment processing.

- Industry-specific business workflows.

- Network transport requirements.


These may be implemented by applications or complementary specifications.

## 2.4 Related Specifications

The AMO standard is expected to evolve into several independent specifications.

|Specification|Scope|Status|
|---|---|---|
|AMO Core|Universal object model|V0.2 Public Preview|
|AMO Domain Extension|Industry-specific extensions|Proposed|
|AMO Agent|Agent discovery and interaction|Proposed|
|AMO Package|Portable data package|Proposed|
|AMO Security|Security and trust requirements|Proposed|
|AMO Synchronization|Cross-device and cross-system synchronization|Proposed|

This document defines the Core foundation. It introduces the Action Contract as a Core interoperability mechanism but does not attempt to define a complete Agent transport protocol.

---

# 3. Normative Terminology

The following terms are used throughout this specification.

- **MUST**: Mandatory for conformance.

- **MUST NOT**: Prohibited.

- **SHOULD**: Recommended unless a documented reason justifies otherwise.

- **SHOULD NOT**: Not recommended unless a documented reason justifies otherwise.

- **MAY**: Optional.

- **Object**: An entity managed by an AMO-compatible system.

- **Actor**: A user, Agent, application, or service performing an operation.

- **Extension**: A namespace-scoped addition to the Core model.

- **Action**: A structured operation request targeting one or more objects.

- **Evidence**: Information supporting an observation, inference, or state claim.

- **Event**: A recorded occurrence or state-changing activity.

- **Memory**: Persistent contextual information used to understand an object or its environment.


The normative language in this Public Preview is a proposal for implementation and review. It does not indicate that all requirements have been finalized through a formal standards process.

---

# 4. Core Object Model

## 4.1 Object Definition

An AMO Object represents an identifiable entity that an AI system or application can understand or manage.

Examples include:

- A household item.

- A vehicle.

- A machine.

- A business asset.

- A document.

- A person-associated resource.

- A software resource.

- A workflow entity.


Every Core Object MUST contain:

1. `amo_version`

2. `object_type`

3. `identity`

4. `state`

5. `relations`

6. `capabilities`

7. `policy`


Additional fields MAY be supplied by extensions.

## 4.2 Canonical Object Structure

```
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

### Required and Optional Fields

|Field|Required|Description|
|---|---|---|
|amo_version|Yes|AMO Core version|
|object_id|Yes|Stable object identifier|
|object_type|Yes|Canonical object type|
|schema_version|Yes|Schema version used by the object|
|identity|Yes|Identity information|
|state|Yes|Current state|
|relations|Yes|Object relationships|
|capabilities|Yes|Supported operations|
|policy|Yes|Access policy|
|evidence_refs|No|Evidence references|
|event_refs|No|Event references|
|memory_refs|No|Memory references|
|embedding_refs|No|Embedding references|
|extensions|No|Domain-specific data|
|created_at|Yes|Creation timestamp|
|updated_at|Yes|Last update timestamp|

An implementation MAY maintain additional internal metadata, provided it does not change the meaning of standardized fields.

## 4.3 Object Types

AMO Core defines a universal base type:

`amo.core:OBJECT`

More specific object types SHOULD use namespaced identifiers.

Examples:

```
amo.core:OBJECT
amo.home:ITEM_INSTANCE
amo.home:SPACE
amo.vehicle:VEHICLE
amo.vehicle:COMPONENT
amo.industrial:EQUIPMENT
amo.enterprise:ASSET
amo.workflow:TASK
```

An object type MUST be globally unambiguous within its namespace.

Implementations MUST NOT assume that an unknown object type is invalid merely because they do not support its extension.

---

# 5. Object Identity

## 5.1 Identity Requirements

Every AMO Object MUST have a stable, globally distinguishable `object_id`.

The identifier MUST:

- Be unique within the relevant AMO identity space.

- Remain stable across ordinary object updates.

- Not depend on a database row number.

- Not change when an object is moved between spaces or systems.

- Be preserved during compatible export and import operations.

- Support external identifier mapping.


## 5.2 Recommended Identifier Format

A recommended identifier format is:

```
amo:<namespace>:<identifier>
```

Examples:

```
amo:core:01JXYZ123456789
amo:home:01JXYZ987654321
amo:vehicle:01JABC123456789
```

The identifier portion SHOULD use a collision-resistant identifier scheme, such as UUIDv7 or ULID.

The exact identifier-generation algorithm is implementation-defined.

## 5.3 Identity Object

```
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

### Field Definitions

|Field|Description|
|---|---|
|object_id|Stable AMO identifier|
|name|Human-readable name|
|canonical_type|Canonical object type|
|aliases|Alternative names|
|external_ids|Identifiers from external systems|

## 5.4 Identity Resolution

Implementations SHOULD support identity resolution.

Identity resolution determines whether two records represent the same real-world entity.

The system MAY use:

- Exact external ID matching.

- Existing AMO identifier matching.

- Semantic similarity.

- Image similarity.

- Domain-specific matching rules.

- User confirmation.


AI-based similarity MUST NOT automatically override a confirmed identity without an explicit policy permitting that operation.

## 5.5 Identity Merge

When two records are determined to represent the same entity, an implementation MAY perform an identity merge.

A merge SHOULD preserve:

- The surviving object ID.

- Previous identifiers.

- Relevant relations.

- Event history.

- Evidence references.

- Provenance of merged information.


A merge SHOULD create an auditable event.

## 5.6 Tombstone

When an object is deleted, synchronized systems SHOULD preserve a tombstone or equivalent deletion marker.

```
{
  "object_id": "amo:core:01JXYZ123456789",
  "status": "DELETED",
  "deleted_at": "2026-11-10T00:00:00Z",
  "deletion_reason": "USER_REQUEST"
}
```

Tombstones help prevent deleted objects from being unintentionally restored during synchronization.

---

# 6. State Model

## 6.1 State Definition

State describes the current condition of an object.

AMO Core separates:

- Lifecycle status.

- Version information.

- Domain-specific state values.


## 6.2 Standard State Structure

```
{
  "status": "ACTIVE",
  "version": 3,
  "values": {
    "condition": "NORMAL"
  },
  "updated_at": "2026-11-10T00:00:00Z"
}
```

### Standard Lifecycle Status

|Status|Meaning|
|---|---|
|ACTIVE|Object is active|
|INACTIVE|Object is temporarily inactive|
|ARCHIVED|Object is retained but no longer actively managed|
|DELETED|Object has been deleted|
|UNKNOWN|Lifecycle status cannot be determined|

An extension MAY define additional domain-specific status values.

## 6.3 State Values

The `values` field contains structured object-specific state.

AMO Core does not prescribe a universal set of business properties.

For example:

```
{
  "state": {
    "status": "ACTIVE",
    "version": 3,
    "values": {
      "temperature": 24.5,
      "operating_status": "RUNNING",
      "quantity": 10
    }
  }
}
```

Industry-specific semantics MUST be defined in the relevant extension.

## 6.4 State Version

Every committed state change SHOULD increment the state version.

The version MUST be used to support optimistic concurrency checks where an implementation supports version-aware operations.

An implementation MUST NOT treat a stale expected version as equivalent to the current version without an explicit conflict-resolution policy.

---

# 7. Relations

## 7.1 Relation Definition

A Relation describes a semantic connection between two or more objects.

Relations allow Agents to understand object context and structure.

Examples:

- An item belongs to a storage space.

- A vehicle contains a component.

- A machine is installed in a facility.

- A document belongs to a project.

- A task depends on another task.


## 7.2 Relation Structure

```
{
  "relation_id": "amo:relation:01JREL001",
  "relation_type": "amo.core:RELATED_TO",
  "source_object_id": "amo:core:OBJECT001",
  "target_object_id": "amo:core:OBJECT002",
  "properties": {},
  "created_at": "2026-11-10T00:00:00Z"
}
```

## 7.3 Standard Relation Types

AMO Core defines the following initial relation types:

|Relation Type|Description|
|---|---|
|RELATED_TO|General relationship|
|CONTAINS|Source contains target|
|PART_OF|Source is part of target|
|LOCATED_IN|Source is located in target|
|OWNED_BY|Source is owned by target|
|ASSOCIATED_WITH|General association|
|DEPENDS_ON|Source depends on target|
|REFERENCES|Source references target|

Extensions MAY define more specific relation types.

## 7.4 Relation Rules

Relations MUST reference valid object identifiers.

Implementations SHOULD validate whether both source and target objects exist.

An implementation MAY preserve unresolved references during import when the referenced objects are not included in the current package.

Relation direction MUST be clearly defined.

For example:

```
Item --LOCATED_IN--> Refrigerator
```

means that the item is located in the refrigerator.

---

# 8. Capability Model

## 8.1 Capability Definition

Capability describes an operation that an object or system supports.

Capabilities answer:

**What can be done with this object?**

Capability does not itself grant permission to execute the operation.

Authorization is governed separately by Policy.

## 8.2 Capability Structure

```
{
  "capability_id": "amo.core:READ",
  "description": "Read object information",
  "input_schema": {},
  "output_schema": {},
  "risk_level": "LOW"
}
```

## 8.3 Initial Core Capabilities

|Capability|Description|
|---|---|
|READ|Read object information|
|UPDATE|Update object state|
|DELETE|Delete object|
|RELATE|Create or remove relations|
|OBSERVE|Record observations|
|EXPORT|Export object data|
|ARCHIVE|Archive an object|

Extensions MAY define additional capabilities.

Examples:

```
amo.home:ADJUST_INVENTORY
amo.home:MOVE_ITEM
amo.vehicle:START_ENGINE
amo.industrial:CONTROL_EQUIPMENT
amo.workflow:APPROVE_TASK
```

## 8.4 Capability and Authorization Separation

Three concepts MUST remain distinct:

|Concept|Question|
|---|---|
|Capability|Can this object or service perform the operation?|
|Policy|Is this actor permitted to perform it?|
|Approval|Is additional human or organizational confirmation required?|

A capability MUST NOT be interpreted as an authorization grant.

---

# 9. Policy and Authorization

## 9.1 Policy Definition

Policy describes access and operation restrictions associated with an object.

Policy determines whether an Actor may access or modify an object under specified conditions.

AMO defines the policy data model, but does not prescribe a specific authorization engine.

## 9.2 Visibility

The initial Core visibility values are:

|Visibility|Description|
|---|---|
|PUBLIC|Available to any permitted external reader|
|SHARED|Shared with an explicitly defined group or audience|
|PRIVATE|Restricted to the owner or authorized principals|

Visibility is a data classification attribute, not a complete access-control decision.

A `SHARED` object MUST NOT automatically be assumed to be readable by every user.

## 9.3 Policy Structure

```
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

## 9.4 Actor Types

Initial actor types:

- USER

- AGENT

- APPLICATION

- SERVICE

- ORGANIZATION

- SYSTEM


An extension MAY define additional actor types.

## 9.5 Policy Rule

A policy rule SHOULD contain:

- Rule identifier.

- Effect.

- Subject.

- Actions.

- Resource scope.

- Conditions.

- Optional expiration.


Example:

```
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
      "field": "inventory.quantity",
      "operator": "GREATER_THAN_OR_EQUAL",
      "value": 0
    }
  ]
}
```

## 9.6 Approval Requirements

High-risk operations SHOULD support additional approval.

Recommended risk levels:

|Level|Description|Example|
|---|---|---|
|L0|Read-only|Query object|
|L1|Low-risk modification|Adjust a small inventory quantity|
|L2|Important modification|Delete an important record|
|L3|High-impact operation|Financial transfer or industrial control|

Risk levels are descriptive classifications. They do not replace an application's security policy or industry compliance requirements.

## 9.7 Authorization Requirements

An AMO-compatible implementation that executes an Action MUST evaluate the relevant authorization policy.

If authorization cannot be established, the operation MUST NOT be executed.

Policy evaluation SHOULD consider:

- Actor identity.

- Target object.

- Requested action.

- Resource scope.

- Conditions.

- Risk level.

- Approval requirements.

- Policy expiration.


AMO does not replace authentication infrastructure. Implementations remain responsible for establishing the authenticity of Actors.

---

# 10. Evidence Model

## 10.1 Evidence Definition

Evidence is information that supports an observation, inference, or state claim.

AI systems frequently derive information from images, text, audio, sensor data, and user instructions.

These derived results should not be treated as equivalent to verified facts.

AMO introduces Evidence to preserve the origin and reliability context of information.

## 10.2 Evidence Types

Initial evidence categories:

|Type|Description|
|---|---|
|OBSERVATION|Directly observed information|
|USER_CONFIRMATION|Information explicitly confirmed by a user|
|AI_INFERENCE|AI-generated interpretation|
|SENSOR_DATA|Information from a sensor|
|EXTERNAL_SOURCE|Information from an external system|
|SYSTEM_RECORD|Information generated by the application|

## 10.3 Evidence Structure

```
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

## 10.4 Evidence Requirements

Evidence SHOULD record:

- Evidence identifier.

- Evidence type.

- Source information.

- Claim or observation.

- Timestamp.

- Optional confidence.

- Optional model and processing information.

- Optional asset reference.


Confidence MUST NOT be interpreted as a universal probability unless the generating implementation defines its calibration.

## 10.5 Evidence and State

An implementation SHOULD distinguish:

1. Observed information.

2. AI-inferred information.

3. User-confirmed information.

4. Committed object state.


An AI inference MUST NOT silently become a user-confirmed fact.

The transition from inference to committed state MUST follow application policy.

---

# 11. Event Model

## 11.1 Event Definition

An Event records an occurrence related to an object.

Events provide a historical record of changes and activities.

Examples:

- Object created.

- Object moved.

- Quantity changed.

- Object updated.

- Permission changed.

- Object deleted.

- AI observation recorded.


## 11.2 Event Structure

```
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

## 11.3 Initial Core Event Types

|Event Type|Description|
|---|---|
|OBJECT_CREATED|Object created|
|OBJECT_UPDATED|Object updated|
|OBJECT_DELETED|Object deleted|
|OBJECT_ARCHIVED|Object archived|
|RELATION_CREATED|Relation created|
|RELATION_REMOVED|Relation removed|
|POLICY_UPDATED|Policy updated|
|OBSERVATION_RECORDED|Observation recorded|
|ACTION_EXECUTED|Action executed|

Extensions MAY define domain-specific event types.

## 11.4 Event Requirements

Events SHOULD be immutable after creation.

Corrections SHOULD be represented by additional events rather than silently rewriting historical records.

Events SHOULD preserve:

- Event identity.

- Target object.

- Actor.

- Timestamp.

- Change information.

- Correlation identifier where applicable.


Event ordering across distributed systems may require additional synchronization metadata, which is addressed by the proposed AMO Synchronization Specification.

---

# 12. Memory Model

## 12.1 Memory Definition

Memory represents persistent contextual information that helps an AI system understand objects and their environment.

Memory differs from State and Event:

|Component|Purpose|
|---|---|
|State|What is true or currently recorded|
|Event|What happened|
|Evidence|Why a claim is supported|
|Memory|What context should be retained for future reasoning|

## 12.2 Memory Structure

```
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

## 12.3 Memory Types

Initial suggested types:

- FACT

- PREFERENCE

- HABIT

- CONTEXT

- SUMMARY

- INSTRUCTION


Extensions MAY define additional memory types.

## 12.4 Memory Requirements

Memory SHOULD have a stable identifier.

Memory SHOULD identify its source where possible.

Memory SHOULD support expiration or validity metadata when applicable.

Memory MUST NOT automatically override a newer confirmed object state.

Memory MAY be derived from multiple Events and Evidence records.

---

# 13. Embedding Reference

## 13.1 Purpose

Embedding Reference allows AMO-compatible systems to associate objects with vector representations used for semantic retrieval, image similarity, and multimodal search.

AMO Core defines the reference structure, not the embedding algorithm.

## 13.2 Structure

```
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

## 13.3 Supported Modalities

Initial modalities:

- TEXT

- IMAGE

- AUDIO

- VIDEO

- MULTIMODAL

- SENSOR


## 13.4 Compatibility Requirements

Embedding compatibility MUST NOT be inferred solely from matching vector dimensions.

Implementations SHOULD preserve:

- Model identifier.

- Model version.

- Modality.

- Vector dimensions.

- Distance metric where known.

- Preprocessing information where relevant.

- Storage reference.


Embedding data is an AI retrieval artifact and MUST NOT be treated as the authoritative object state.

---

# 14. Domain Extension Specification

## 14.1 Extension Principles

AMO Core is intended to remain stable and broadly applicable.

Industry-specific fields SHOULD be defined through Domain Extensions.

An Extension MUST:

- Have a globally distinguishable namespace.

- Declare its version.

- Declare its Core compatibility.

- Define its object types.

- Define its additional properties.

- Define its relations and capabilities where applicable.

- Provide schemas and examples.


## 14.2 Namespace Convention

Recommended format:

```
amo.<domain>
```

Examples:

```
amo.home
amo.vehicle
amo.industrial
amo.enterprise
amo.healthcare
amo.workflow
amo.iot
amo.education
```

The namespace MUST have an identifiable maintainer or responsible organization.

## 14.3 Extension Manifest

Recommended `extension.json`:

```
{
  "extension_id": "amo.home",
  "name": "AMO Home Extension",
  "version": "0.1.0",
  "description": "Domain extension for household and family objects.",
  "amo_core_compatibility": {
    "minimum": "0.2.0",
    "maximum": "0.x"
  },
  "maintainer": "AMO Community",
  "object_types": [
    "amo.home:ITEM_INSTANCE",
    "amo.home:SPACE"
  ],
  "dependencies": []
}
```

The compatibility range above is illustrative and MUST be replaced by a formally defined version-range policy before release.

## 14.4 Extension Data Placement

Domain-specific information MUST be placed under the `extensions` field.

Example:

```
{
  "amo_version": "0.2.0",
  "object_id": "amo:core:01JXYZ123456789",
  "object_type": "amo.home:ITEM_INSTANCE",

  "identity": {
    "name": "Milk"
  },

  "state": {
    "status": "ACTIVE",
    "version": 1,
    "values": {}
  },

  "relations": [],
  "capabilities": [],
  "policy": {
    "visibility": "SHARED",
    "access_rules": []
  },

  "extensions": {
    "amo.home": {
      "inventory": {
        "quantity": 2,
        "unit": "box"
      },
      "storage": {
        "space_id": "amo:home:SPACE001"
      }
    }
  }
}
```

The example demonstrates the extension boundary. The exact Home Extension schema is defined separately.

## 14.5 Unknown Extensions

An implementation that does not recognize an extension:

- MUST preserve its raw data when performing lossless import/export.

- SHOULD expose that the extension is unsupported.

- MUST NOT silently discard unknown extension fields.

- MUST NOT assume that unknown extension data is safe to execute.

- MAY ignore unsupported fields when displaying or querying Core-level information.


## 14.6 Extension Versioning

Each extension MUST maintain its own version.

Extension versions SHOULD follow semantic versioning:

```
MAJOR.MINOR.PATCH
```

- MAJOR: Breaking schema or semantic changes.

- MINOR: Backward-compatible additions.

- PATCH: Documentation or non-breaking corrections.


An extension upgrade MUST document migration requirements.

---

# 15. Action Contract

## 15.1 Purpose

AMO Actions provide a structured mechanism for requesting operations on objects.

The Action Contract enables different Agents and applications to communicate with AMO-compatible systems without relying on application-specific command formats.

AMO Core defines the Action data structure and basic execution semantics.

A complete Agent discovery and transport interface is reserved for the proposed AMO Agent Specification.

## 15.2 Action Lifecycle

A conforming execution workflow SHOULD follow this sequence:

```
Resolve Target Object
        |
        v
Check Capability
        |
        v
Evaluate Authorization Policy
        |
        v
Validate Preconditions
        |
        v
Evaluate Approval Requirement
        |
        v
Execute Action
        |
        v
Record Event
        |
        v
Return Execution Result
```

An implementation MUST NOT execute an Action if a mandatory authorization or approval check fails.

## 15.3 Action Request

```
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

## 15.4 Action Types

Initial Core actions:

|Action|Description|
|---|---|
|CREATE|Create an object|
|READ|Read an object|
|UPDATE|Update an object|
|DELETE|Delete an object|
|ARCHIVE|Archive an object|
|RELATE|Create or update a relation|
|UNRELATE|Remove a relation|
|OBSERVE|Record an observation|
|EXPORT|Export object information|

Extensions MAY introduce domain-specific actions.

## 15.5 Execution Modes

Initial execution modes:

|Mode|Description|
|---|---|
|PROPOSE|Generate an operation proposal without execution|
|VALIDATE|Validate an operation without committing changes|
|EXECUTE|Execute the requested operation|

An implementation MAY introduce additional modes through an extension.

## 15.6 Preconditions

Preconditions describe conditions that must hold before execution.

Example:

```
{
  "preconditions": {
    "expected_version": 3,
    "expected_status": "ACTIVE"
  }
}
```

If a required precondition fails, the operation MUST NOT be silently applied.

The implementation SHOULD return a structured conflict result.

## 15.7 Idempotency

An Action SHOULD include an idempotency key.

The implementation SHOULD ensure that repeated submissions with the same key do not unintentionally perform the same state-changing operation multiple times.

Idempotency scope and retention duration MUST be documented by the implementation.

## 15.8 Approval

Example:

```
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

Initial approval states:

- NOT_REQUIRED

- PENDING

- APPROVED

- REJECTED

- EXPIRED

- CANCELLED


An implementation MUST verify approval before executing an operation that requires approval.

## 15.9 Action Result

```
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

## 15.10 Action Status

|Status|Description|
|---|---|
|ACCEPTED|Request accepted|
|PENDING_APPROVAL|Waiting for approval|
|RUNNING|Execution in progress|
|SUCCEEDED|Execution completed successfully|
|FAILED|Execution failed|
|REJECTED|Request rejected|
|CONFLICT|Preconditions or version conflict|
|CANCELLED|Request cancelled|

## 15.11 Error Structure

```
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

Initial standard error codes:

|Code|Description|
|---|---|
|OBJECT_NOT_FOUND|Target object does not exist|
|INVALID_OBJECT|Object structure is invalid|
|UNKNOWN_ACTION|Action is not supported|
|CAPABILITY_UNAVAILABLE|Capability is unavailable|
|AUTHENTICATION_REQUIRED|Actor authentication is required|
|AUTHORIZATION_DENIED|Actor is not authorized|
|APPROVAL_REQUIRED|Approval is required|
|APPROVAL_REJECTED|Approval was rejected|
|PRECONDITION_FAILED|Preconditions were not satisfied|
|VERSION_CONFLICT|Object version conflict|
|IDEMPOTENCY_CONFLICT|Idempotency key reused inconsistently|
|VALIDATION_ERROR|Input validation failed|
|EXECUTION_FAILED|Operation failed|
|UNSUPPORTED_EXTENSION|Required extension is unsupported|

Implementations MAY provide additional error codes.

## 15.12 Transaction and Compensation

AMO Core does not require a universal distributed transaction protocol.

An implementation SHOULD document whether its Actions are atomic.

For multi-step operations, the implementation MAY use compensation or rollback strategies.

A failed operation MUST NOT be reported as successful merely because some intermediate steps completed.

---

# 16. Data Quality and Temporal Semantics

## 16.1 Data Provenance

Implementations SHOULD preserve the source of important data.

Possible sources include:

- User input.

- AI inference.

- External API.

- Sensor observation.

- Imported data.

- System-generated data.


## 16.2 Temporal Information

AMO distinguishes the time information was valid from the time it was recorded.

Recommended fields:

|Field|Meaning|
|---|---|
|valid_time|When the information applies in the real world|
|recorded_at|When the system recorded it|
|updated_at|When the record was last updated|

Example:

```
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

This model supports historical reconstruction and delayed data ingestion.

## 16.3 Conflicting Information

When multiple sources provide conflicting values, implementations SHOULD preserve the relevant provenance and timestamps.

The system SHOULD NOT silently discard a user-confirmed value merely because an AI model later produces a different inference.

Conflict-resolution rules may be defined by the domain extension or application policy.

---

# 17. Security and Privacy Principles

## 17.1 General Requirements

AMO implementations SHOULD follow these principles:

- Least privilege.

- Explicit authorization.

- Data minimization.

- User-controlled export.

- Safe handling of unknown extensions.

- Auditable state-changing operations.

- Separation of data access from execution permissions.


## 17.2 Sensitive Data

Extensions MAY classify data according to their own sensitivity requirements.

Implementations SHOULD support field-level restrictions where necessary.

An object marked `PRIVATE` SHOULD NOT be exposed through unrestricted search, export, or Agent interfaces.

## 17.3 Import Safety

Applications implementing AMO Package or import functionality SHOULD protect against:

- Path traversal.

- Malformed JSON.

- Oversized archives.

- Decompression bombs.

- Unexpected executable content.

- Malicious extension payloads.

- Unauthorized asset access.

- Identifier collisions.


## 17.4 Digital Signatures and Encryption

AMO Core does not mandate a specific cryptographic algorithm.

The proposed AMO Security Specification SHOULD define:

- Package signatures.

- Integrity verification.

- Optional encryption.

- Key management considerations.

- Trusted publisher metadata.

- Signature verification behavior.


A checksum verifies integrity against accidental changes but does not independently establish publisher authenticity.

## 17.5 Trust Boundaries

Imported object data MUST be treated as data, not executable instructions.

An Agent MUST NOT execute arbitrary content found in an imported object, extension, memory, or evidence record without passing the application's own validation and authorization controls.

---

# 18. Versioning and Compatibility

## 18.1 Version Format

AMO Core uses:

```
MAJOR.MINOR.PATCH
```

Examples:

- `0.2.0`

- `0.2.1`

- `0.3.0`

- `1.0.0`


## 18.2 Versioning Rules

### MAJOR

Introduces incompatible semantic or structural changes.

### MINOR

Introduces backward-compatible features and optional fields.

### PATCH

Includes non-breaking corrections and clarifications.

## 18.3 Unknown Fields

Implementations SHOULD preserve unknown fields when possible.

A parser MUST NOT assume that an unrecognized optional field makes the entire object invalid.

## 18.4 Forward Compatibility

A V0.2-compatible implementation SHOULD:

- Preserve unknown extension data.

- Preserve unknown optional fields.

- Avoid destructive normalization.

- Report unsupported features.

- Avoid executing unknown Actions.


## 18.5 Compatibility Declaration

Implementations SHOULD declare:

- Supported Core versions.

- Supported extension versions.

- Supported Action types.

- Supported import/export formats.

- Known limitations.


Example:

```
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

# 19. Conformance Requirements

## 19.1 Conformance Levels

AMO V0.2 proposes three implementation levels.

|Level|Name|Description|
|---|---|---|
|Level 1|Core Reader|Reads and validates Core objects|
|Level 2|Core Writer|Creates and updates Core objects|
|Level 3|Agent-Ready|Supports standardized Actions and authorization|

## 19.2 Level 1: Core Reader

A Core Reader MUST:

- Parse the required Core fields.

- Recognize object identity.

- Recognize object type.

- Read state and relations.

- Recognize capabilities and policy metadata.

- Preserve unknown extension data where possible.


## 19.3 Level 2: Core Writer

A Core Writer MUST satisfy Level 1 and additionally:

- Create valid AMO objects.

- Generate stable object identifiers.

- Maintain object version information.

- Validate required fields.

- Preserve supported relationships.

- Record updates appropriately.


## 19.4 Level 3: Agent-Ready

An Agent-Ready implementation MUST satisfy Level 2 and additionally:

- Parse Action requests.

- Check supported capabilities.

- Evaluate authorization before execution.

- Validate preconditions.

- Support structured execution results.

- Support idempotency for state-changing operations.

- Record relevant execution events.

- Return structured errors.


## 19.5 Conformance Test Categories

The AMO project SHOULD provide automated tests covering:

1. Object schema validation.

2. Identity uniqueness.

3. Identity stability.

4. Relation integrity.

5. Capability parsing.

6. Policy evaluation behavior.

7. Evidence provenance.

8. Event consistency.

9. Memory references.

10. Extension preservation.

11. Action validation.

12. Authorization failures.

13. Version conflicts.

14. Idempotency behavior.

15. Unknown-field preservation.


A formal conformance suite is not yet defined by this Public Preview.

---

# 20. AMO Home Extension Reference Mapping

## 20.1 Purpose

The Home Extension demonstrates how a real application can adopt AMO Core without introducing household-specific fields into the universal Core model.

The proposed extension identifier is:

```
amo.home
```

The first reference implementation is the household storage and AI management application **Home Inventory**.

## 20.2 Object Type Mapping

|Home Object|AMO Type|
|---|---|
|Household item|amo.home|
|Storage space|amo.home|
|Household member|amo.home|
|Inventory record|amo.home|
|Reminder|amo.home|
|Shopping record|amo.home|

These types are proposed for the Home Extension and are not universal AMO Core types.

## 20.3 Core Mapping

|Home Application Concept|AMO Core Concept|
|---|---|
|Item ID|Object Identity|
|Item name and aliases|Identity|
|Quantity and condition|State / Extension|
|Storage location|Relation|
|AI-supported operations|Capability|
|Family and personal permissions|Policy|
|Photo recognition result|Evidence|
|Inventory change history|Event|
|Household habits|Memory|
|Image and text vectors|Embedding Reference|
|AI inventory modification|Action|

## 20.4 Example: Household Item

```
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
      "relation_id": "amo:relation:ITEM001-FAMILY",
      "relation_type": "amo.home:BELONGS_TO_FAMILY",
      "source_object_id": "amo:home:ITEM001",
      "target_object_id": "home-family-001",
      "properties": {}
    },
    {
      "relation_id": "amo:relation:001",
      "relation_type": "amo.core:LOCATED_IN",
      "source_object_id": "amo:home:ITEM001",
      "target_object_id": "amo:home:FRIDGE001",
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

## 20.5 Example: Inventory Adjustment

User request:

> There is only one banana left.

The Agent should:

1. Resolve the Banana object.

2. Read its current inventory state.

3. Identify the `ADJUST_INVENTORY` capability.

4. Evaluate the Actor's authorization.

5. Validate the current object version.

6. Prepare the Action.

7. Execute or request confirmation according to policy.

8. Record an Event.

9. Return the updated state.


Example Action:

```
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

## 20.6 Reference Demonstration Scenarios

The Home Extension SHOULD demonstrate:

### Scenario A: Object Recognition

An AI system recognizes an object from a photo and creates a corresponding AMO Object with Evidence.

### Scenario B: Semantic Retrieval

An Agent answers:

> Where is my banana?

The Agent resolves the object, reads its state and relations, and returns its current storage location.

### Scenario C: Authorized Modification

An Agent changes an item's inventory or moves it to another space, following the object's capabilities and access policy.

### Scenario D: Data Portability

An AMO Package is exported from one compatible application and imported into another while preserving object identity, relations, and supported metadata.

---

# 21. Migration from AMO V0.1.1

## 21.1 Migration Objective

The migration from V0.1.1 to V0.2.0 aims to establish a more consistent separation between universal object semantics and domain-specific application data.

The migration MUST NOT assume that existing application data already follows the V0.2 model.

## 21.2 Existing Model

An existing household application object may look like:

```
{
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

This is an application-oriented model.

It is not directly equivalent to the proposed V0.2 Core Object model.

## 21.3 Recommended Mapping

|Existing Field|V0.2 Target|Migration Strategy|
|---|---|---|
|object_type|object_type|Add namespace|
|identity|identity|Retain and extend|
|location|relations|Convert to LOCATED_IN|
|inventory|extensions.amo.home|Move to Home Extension|
|access|policy|Map visibility and access rules|
|quantity|extensions.amo.home.inventory|Preserve value and unit|
|space_id|relation target|Preserve referenced identity|

## 21.4 Migration Example

Before:

```
{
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

After:

```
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
      "relation_id": "amo:relation:ITEM001-FAMILY",
      "relation_type": "amo.home:BELONGS_TO_FAMILY",
      "source_object_id": "amo:home:ITEM001",
      "target_object_id": "home-family-001",
      "properties": {}
    },
    {
      "relation_id": "amo:relation:001",
      "relation_type": "amo.core:LOCATED_IN",
      "source_object_id": "amo:home:ITEM001",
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
      }
    }
  },
  "created_at": "2026-11-10T00:00:00Z",
  "updated_at": "2026-11-10T00:00:00Z"
}
```

## 21.5 Migration Rules

Implementations SHOULD follow these rules:

1. Preserve existing object identifiers where possible.

2. Avoid generating a new identity for an object merely because its schema changes.

3. Convert location references into explicit relations.

4. Move domain-specific fields into the relevant extension.

5. Map existing visibility settings into Core Policy.

6. Preserve historical records and source metadata.

7. Record migration information.

8. Validate migrated objects before writing them to the new storage format.


## 21.6 Backward Compatibility

During the transition period, applications MAY support both the old application schema and AMO V0.2.

A compatibility adapter SHOULD perform the mapping.

The Core specification MUST NOT require applications to immediately replace their internal database schema.

Recommended migration architecture:

```
Existing Application Data
          |
          v
   Legacy Data Adapter
          |
          v
   AMO V0.2 Mapping Layer
          |
          v
      AMO Core Model
          |
          v
  External Agents / Applications
```

## 21.7 Package Compatibility

Existing Package 2.0 data SHOULD be treated as an application-specific package format until its exact relationship with the proposed AMO Package Specification is formally defined.

The Core specification does not declare existing Package 2.0 archives automatically compatible with AMO Package.

A separate migration specification SHOULD define:

- Manifest mapping.

- Identity preservation.

- Asset mapping.

- Relation restoration.

- Memory migration.

- Event migration.

- Duplicate handling.

- Import conflict behavior.

- Integrity verification.


---

# 22. Reference Implementation Requirements

## 22.1 Reference Implementation

The AMO project SHOULD provide at least one implementation demonstrating the Core specification in a real application.

The first reference implementation is:

**Home Inventory - AI Household Storage Application**

It demonstrates:

- Object creation and management.

- Multimodal recognition.

- State updates.

- Relations between objects and spaces.

- Family-level permissions.

- Evidence recording.

- Event history.

- Persistent memory.

- Agent-based object retrieval.

- Agent-based object modification.

- Data export and portability.


## 22.2 Reference SDKs

The project SHOULD prioritize:

|SDK|Purpose|Priority|
|---|---|---|
|Python|Backend and Agent integration|P0|
|TypeScript|Web and Agent integration|P1|
|Dart|Flutter application integration|P1|

## 22.3 Validator

An AMO Validator SHOULD provide:

- Core object validation.

- Identifier format validation.

- Object type validation.

- Relation validation.

- Extension validation.

- Action request validation.

- Version compatibility checks.

- Unknown field reporting.


## 22.4 Converter

An AMO Converter SHOULD support:

- Legacy application schema to AMO.

- AMO to application-specific schema.

- Extension-aware conversion.

- Migration reports.

- Lossless conversion where possible.


---

# 23. Proposed GitHub Repository Structure

The recommended repository name is:

`amo-standard`

Recommended directory structure:

```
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

The repository structure is a proposal. It may be simplified for the first public release.

---

# 24. Governance and Evolution

## 24.1 Governance Principles

AMO SHOULD be maintained as an open standard through a transparent contribution and review process.

The project SHOULD support:

- Public proposals.

- Open issue tracking.

- Versioned specifications.

- Transparent change logs.

- Extension registration.

- Conformance testing.

- Community review.


## 24.2 Maintainers

The project SHOULD establish an AMO Maintainer group responsible for:

- Reviewing specification changes.

- Managing Core releases.

- Maintaining registries.

- Reviewing extensions.

- Publishing compatibility guidance.

- Resolving specification ambiguities.


## 24.3 RFC Process

Significant changes SHOULD be proposed through an RFC process.

Recommended RFC stages:

```
Draft
  |
  v
Community Review
  |
  v
Maintainer Review
  |
  v
Accepted / Rejected
  |
  v
Implementation
  |
  v
Release
```

## 24.4 Current RFC List

|RFC|Topic|Priority|
|---|---|---|
|RFC-0001|Object Identity|P0|
|RFC-0002|Action Contract|P0|
|RFC-0003|Domain Extension|P0|
|RFC-0004|Package Format|P0|
|RFC-0005|Agent Interface|P1|
|RFC-0006|Synchronization|P1|
|RFC-0007|Security and Trust|P1|
|RFC-0008|Optional Profiles for `amo.home 0.2.0`|P0|

## 24.5 Current Licensing

The repository uses component-specific open licensing:

|Component|License|
|---|---|
|Specification documents|CC BY 4.0|
|JSON Schemas|Apache-2.0|
|SDKs|Apache-2.0|
|Validator|Apache-2.0|
|Example code|Apache-2.0|
|Domain extensions|Independently declared by each extension|

AMO names, logos, and certification marks are governed separately by [`TRADEMARK.md`](../TRADEMARK.md). Commercial tools, support, hosting, and official certification are optional services and do not restrict commercial use of the open Core.

---

# 25. Roadmap

## Phase 1 - Core Standard Unification

Priority: P0

Deliverables:

- AMO Core V0.2 specification.

- Unified Core object structure.

- Object Identity specification.

- Domain Extension specification.

- Core object JSON Schemas.

- Home Extension initial schema.

- Basic conformance test cases.


Release goal:

**AMO Core V0.2 Public Preview**

## Phase 2 - Agent Interoperability

Priority: P0 / P1

Deliverables:

- Action Contract.

- Authorization and Approval model.

- Execution result schema.

- Error code registry.

- Idempotency requirements.

- Audit event requirements.

- AMO Agent Specification.


Release goal:

**AMO Agent Interoperability Preview**

## Phase 3 - Package and Security

Priority: P1

Deliverables:

- Portable `.amo` Package specification.

- Complete import/export semantics.

- Identity and relation preservation.

- Integrity verification.

- Signature and encryption design.

- Safe import requirements.


Release goal:

**AMO Portable Data Package Preview**

## Phase 4 - SDK and Validator

Priority: P1

Deliverables:

- Python SDK.

- TypeScript SDK.

- Dart SDK.

- Core Validator.

- Extension Validator.

- Migration Converter.

- Automated conformance tests.


Release goal:

**AMO Developer Toolkit**

## Phase 5 - Ecosystem

Priority: P2

Deliverables:

- Public extension registry.

- Third-party implementation examples.

- Additional industry extensions.

- Cross-Agent demonstrations.

- Community governance.


Release goal:

**AMO Open Ecosystem**

---

# 26. Public Preview Release Checklist

Before publishing AMO Core V0.2.0 Public Preview, the project SHOULD verify the following.

## Specification

- Core object model is defined.

- Required and optional fields are documented.

- Object Identity rules are documented.

- Relation semantics are documented.

- Capability and Policy are separated.

- Evidence and Memory semantics are documented.

- Event structure is documented.

- Extension boundaries are documented.

- Action Contract is documented.

- Version compatibility rules are documented.


## Schema and Examples

- Core JSON Schema is available.

- Object examples pass validation.

- Action examples pass validation.

- Invalid examples are available.

- Extension examples are available.

- Home Extension mapping is available.


## Interoperability

- Unknown extensions are preserved.

- Unknown fields are handled safely.

- Object identifiers survive migration.

- Relation references can be resolved.

- Action authorization failures are tested.

- Version conflicts are tested.


## Documentation and Governance

- README is available.

- License is declared.

- Contribution rules are available.

- Version history is maintained.

- Public feedback channel is available.

- Known limitations are documented.


**Important:** This checklist describes the recommended release gate. The existence of this document alone does not mean all items have already been implemented or passed.

---

# 27. Known Limitations of V0.2 Public Preview

AMO V0.2 is an initial public preview and has several areas requiring further specification.

## 27.1 JSON Schema Formalization

This document describes the conceptual and structural model.

The repository now includes Core Object, Action, Home Extension, and Draft companion record schemas. These schemas are preview materials, not a formal certification suite; additional contract, behavior, security, and transaction tests remain necessary.

## 27.2 Agent Transport

The Action Contract defines operation semantics but does not fully define transport protocols.

REST, MCP, local Agent interfaces, and SDK integration should be addressed in AMO Agent Specification.

AMO does not seek to replace MCP.

MCP can provide Agent-to-tool connectivity, while AMO provides a common semantic model for the objects that Agents understand and manage.

## 27.3 Package Format

The `.amo` package format is not fully specified here.

Manifest structure, archive layout, checksums, signatures, encryption, import transactions, and recovery behavior require a separate specification.

## 27.4 Synchronization

Distributed synchronization, causal ordering, conflict resolution, and multi-device consistency require further work.

AMO Core does not mandate CRDT or any particular synchronization algorithm.

## 27.5 Industry Compliance

Extensions targeting regulated industries, including healthcare and industrial control, require additional domain-specific security, privacy, and compliance requirements.

AMO Core does not itself establish regulatory compliance.

## 27.6 Extension Registry

Namespace ownership, registration review, deprecation, and extension compatibility policies require a formal registry process.

---

# 28. Conclusion

AMO aims to provide a common foundation for the next generation of AI-managed applications and Agent systems.

As AI moves from answering questions toward understanding and operating on real-world objects, a shared object model becomes increasingly important.

AMO Core defines the universal semantic layer.

Domain Extensions provide industry-specific structures.

The Action Contract establishes a common foundation for authorized operations.

Evidence, Events, and Memory provide the context needed for traceable AI interaction.

The first reference implementation, **Home Inventory**, demonstrates how these principles can be applied to real household data and AI Agent workflows.

The long-term goal is to allow different applications and Agents to understand and manage the same objects without depending on one vendor, one database, one AI model, or one application framework.

**AMO - A Common Object Language for AI Systems and Agents.**

---

# Appendix A. Core Field Reference

|Field|Type|Required|Description|
|---|---|---|---|
|amo_version|string|Yes|Core specification version|
|object_id|string|Yes|Stable object identifier|
|object_type|string|Yes|Namespaced object type|
|schema_version|string|Yes|Object schema version|
|identity|object|Yes|Identity metadata|
|state|object|Yes|Current state|
|relations|array|Yes|Object relations|
|capabilities|array|Yes|Supported operations|
|policy|object|Yes|Access policy|
|evidence_refs|array|No|Evidence references|
|event_refs|array|No|Event references|
|memory_refs|array|No|Memory references|
|embedding_refs|array|No|Embedding references|
|extensions|object|No|Domain-specific properties|
|created_at|datetime|Yes|Creation time|
|updated_at|datetime|Yes|Last update time|

---

# Appendix B. Recommended Core Registries

The following registries SHOULD be maintained independently of the Core document.

|Registry|Example|
|---|---|
|Object Types|`amo.core:OBJECT`|
|Relation Types|`amo.core:LOCATED_IN`|
|Capabilities|`amo.core:READ`|
|Evidence Types|`AI_INFERENCE`|
|Event Types|`OBJECT_UPDATED`|
|Actor Types|`AGENT`|
|Action Types|`amo.core:UPDATE`|
|Visibility Types|`PRIVATE`|
|Action Status|`SUCCEEDED`|
|Error Codes|`VERSION_CONFLICT`|

Registry entries SHOULD include:

- Stable identifier.

- Human-readable name.

- Description.

- Namespace.

- Version or lifecycle status.

- Maintainer.

- Deprecation information where applicable.


---

# Appendix C. Terminology

|Term|Definition|
|---|---|
|AMO|AI Managed Object|
|Core Object|Universal AMO managed entity|
|Object Identity|Stable identity of an object|
|State|Current object condition|
|Relation|Semantic connection between objects|
|Capability|Operation supported by an object|
|Policy|Access and authorization rules|
|Actor|User, Agent, application, or service|
|Action|Structured operation request|
|Evidence|Information supporting a claim|
|Event|Recorded occurrence|
|Memory|Persistent contextual information|
|Embedding|Vector representation|
|Extension|Domain-specific schema addition|
|Reference Implementation|Application demonstrating AMO adoption|
|Conformance|Compliance with defined AMO requirements|

---

# Appendix D. Design Decisions and Open Questions

The following decisions SHOULD be resolved through public RFCs before a stable V1.0 release.

|Topic|Current Proposal|Open Question|
|---|---|---|
|Object ID|Namespaced stable ID|Should a single global namespace registry be mandatory?|
|State version|Integer version|Should revisions use a separate revision ID?|
|Relations|Directed source-target model|Should relation cardinality be formally defined?|
|Capability|Object-supported operation|Should capabilities support inheritance?|
|Policy|Access rules|Should Core standardize a complete policy expression language?|
|Evidence|Separate evidence records|Should Evidence be independently addressable in all implementations?|
|Memory|Separate memory records|How should memory expiration and deletion be standardized?|
|Event|Historical occurrence|Should all state changes require immutable event records?|
|Action|Request/result contract|Should long-running Actions have a mandatory polling model?|
|Idempotency|Idempotency key|What retention period should be recommended?|
|Extension|Namespaced data|How should extension ownership and verification work?|
|Package|Separate specification|Should `.amo` require ZIP as the default archive format?|
|Sync|Separate specification|Which conflict-resolution mechanisms should be standardized?|

---

# Appendix E. Recommended Next Release

The next development milestone should focus on converting the conceptual specification into machine-verifiable artifacts.

Recommended implementation order:

1. Finalize the Core JSON Schema.

2. Define the Object Type and Relation Type registries.

3. Define the Domain Extension manifest schema.

4. Implement the `amo.home` extension.

5. Define the Action Request and Action Result schemas.

6. Build the Python Validator.

7. Build migration adapters for the existing household application.

8. Establish automated conformance tests.

9. Publish the Public Preview repository.

10. Collect feedback before freezing the V1.0 architecture.


**End of AMO Core Specification V0.2.0 - Public Preview.**
