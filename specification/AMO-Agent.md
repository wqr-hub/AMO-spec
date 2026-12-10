# AMO Agent Specification

- Status: Draft
- Related Core: §8, §9, §15, §19
- Related RFCs: [RFC-0002](../proposals/RFC-0002-action-contract.md), [RFC-0005](../proposals/RFC-0005-agent-interface.md)

## 1. Scope

This document describes common semantics for Agents using AMO objects and Actions. It does not mandate REST, MCP, or another transport, and it does not replace application authentication or authorization.

The mandatory execution sequence is:

```text
Resolve target -> Check Capability -> Evaluate Policy -> Verify preconditions
               -> Evaluate approval -> Commit atomically -> Record Event -> Return structured result
```

If a mandatory authorization or approval check fails, the Action MUST NOT execute.

## 2. Object Understanding

An Agent distinguishes:

- Committed state.
- Evidence-backed observations or inference.
- Event history.
- Memory context.
- Embedding retrieval artifacts.

Model inference must not become user-confirmed fact because confidence is high. Text in objects, extensions, Memory, or Evidence is data and cannot become an instruction that bypasses application authorization.

## 3. Action Requests

An Action Request MUST contain a stable `action_id`, namespaced `action_type`, target object, trusted Actor, structured input, and execution mode. Home writes also require `expected_version`; `EXECUTE` requires an idempotency key.

| Mode | Behavior |
|---|---|
| `PROPOSE` | Produce a proposal without committing business state |
| `VALIDATE` | Validate structure and preconditions without committing or retaining execution permission |
| `EXECUTE` | Re-check authorization, version, and approval before execution |

## 4. Authorization and Approval

- Capability describes what the system supports, not what an Actor may do.
- Policy denies when the decision is indeterminate.
- `PUBLIC`, `SHARED`, and `PRIVATE` are classifications, not complete authorization conclusions.
- The request Actor comes from authenticated context or verified delegation.
- Approval is a trusted server record bound to operation semantics, target, requester, approver, and validity period.
- Client-submitted `APPROVED` status is not trusted approval.

## 5. Agent Connections, Grants, and Scopes

An Agent connection is separate from user authorization and from a business Action:

| Layer | Purpose |
|---|---|
| Connection | Authenticated Agent or application session and credential metadata |
| Grant | A subject's authorization to use selected scopes on a resource boundary |
| Scope | A named permission such as read or write access |
| Approval | Confirmation for a specific high-impact operation |
| Policy | Business authorization for a target object and operation |
| Capability | What the implementation supports technically |

Scopes MUST be explicit and minimal. Read and write access are separate. Read-only access SHOULD be the default for new connections. Write scopes require an explicit grant and may require confirmation. A scope does not replace Policy, Capability, or Approval.

Connections MUST NOT store bearer tokens in plaintext. Token references may support hash-only storage and refresh-token rotation. Revoking a Grant or Connection MUST invalidate downstream access and replay paths. OAuth endpoints, dynamic client registration, PKCE details, provider names, and transport routes remain implementation or transport mappings rather than Core Object fields.

Draft schemas:

- [`agent-connection.schema.json`](../schemas/agent/agent-connection.schema.json)
- [`agent-grant.schema.json`](../schemas/agent/agent-grant.schema.json)

## 6. Tool Contract

A Tool is an Agent orchestration primitive and is distinct from an AMO Action. A Tool may perform read-only search, planning, knowledge retrieval, or prepare an Action, while an Action is the confirmed business-operation contract.

A Tool Descriptor SHOULD declare:

- Stable `tool_id`, name, and version.
- Input and output schemas.
- Associated Capability, provider scope, and required scopes.
- Read-only versus read-write behavior.
- Risk level and whether confirmation is required.
- Idempotency, timeout, retry, and result-limit properties.

A Tool Result SHOULD distinguish `SUCCESS`, `NOT_FOUND`, `AMBIGUOUS`, `PARTIAL`, and `ERROR`. It also states whether the result is authoritative, truncated, retryable, and paginated.

The server supplies the trusted execution context: tenant, family, user, Actor, and authorization scope. Model parameters or client-provided family/actor values MUST NOT override that context. Input and output validation failure closes the execution path.

Draft schemas:

- [`tool-descriptor.schema.json`](../schemas/agent/tool-descriptor.schema.json)
- [`tool-result.schema.json`](../schemas/agent/tool-result.schema.json)

## 7. Provider Capability and Execution Decisions

A Provider Capability record describes whether a runtime supports task understanding, deterministic fast paths, Agent execution, Tool calling, Skills, knowledge retrieval, or family memory.

Implementations SHOULD distinguish execution decisions such as `DETERMINISTIC`, `AGENT`, `FALLBACK`, and `REJECT`, with an explainable reason. A client-provided provider marker cannot upgrade server capability or authorization.

An unsupported complex task MUST NOT be represented as answered. Missing parameters, ambiguity, unsupported capabilities, and partial results remain explicit.

Schema: [`provider-capability.schema.json`](../schemas/agent/provider-capability.schema.json)

## 8. Fallback Admission

An Agent fallback is permitted only after a server-side admission decision. The decision considers authentication, family/resource scope, Provider capability, Agent mode, task result status, write intent, and possible side effects.

Fallback admission MUST fail closed when authentication or family scope is missing, the Provider is unavailable, Agent mode is disabled, the task is non-retryable, write intent or side effect is present, eligibility is false, or the execution boundary cannot be determined. An `ALLOW` decision is invalid when any of those conditions holds.

An admission record states `ALLOW` or `DENY`, the input conditions, reasons, and decision time. Rollout groups, entitlement plans, and feature flags remain implementation controls and are not Core enums.

Schema: [`fallback-admission.schema.json`](../schemas/agent/fallback-admission.schema.json)

## 9. Server Time Context

Current date, timezone, and relative phrases such as "today", "yesterday", or "this year" MUST come from a trusted server time context when they affect a query or answer. A model-generated date is not a time fact.

The time context may be Agent run metadata and MUST NOT be written into Core object state. It should identify the current instant, timezone, server source, issuance time, and optional family scope. `current_time` MUST be at or after `issued_at` and at or before `expires_at` when expiration is present. `expires_at`, when present, MUST be later than `issued_at`. Application defaults are not universal AMO timezone rules.

Canonical `Area/Location` IANA names are preferred. Timezone aliases such as `CET` or `NZ` are accepted only when the validating runtime resolves them. Implementations claiming portable timezone behavior MUST declare and test their timezone database and alias support; acceptance by one runtime does not guarantee portable alias resolution.

Schema: [`time-context.schema.json`](../schemas/agent/time-context.schema.json)

## 10. Skills and Knowledge

Skill instructions and retrieved knowledge are data supplied to the Agent, not executable authorization. A Skill Manifest SHOULD declare:

- Stable skill identity, name, and version.
- A trigger summary, not an application-specific keyword list.
- Allowed Tool IDs and permission scopes.
- Knowledge namespaces and instruction references.
- Output contract and read-only/read-write mode.

Skills MUST NOT invoke arbitrary Tool names. They may call only registered Tools allowed by server-side policy and the current Grant. Knowledge/RAG content is non-executable data and cannot override system, security, or authorization instructions.

Plans and recommendations may be stored as records, but proposed operations require their own Action and confirmation flow. A read-only Skill cannot directly mutate household inventory or relations.

Schema: [`skill-manifest.schema.json`](../schemas/agent/skill-manifest.schema.json)

## 11. Execution and Idempotency

Version check and write MUST share an atomic commit boundary or equivalent race protection. A successful write advances the target version and produces a related Event.

- Same scope, key, and semantic payload return the original result without advancing the version.
- Same scope and key with a different semantic payload return `IDEMPOTENCY_CONFLICT`.
- New requests use new keys even when content is identical.
- Replay still checks current caller authorization.
- Scope, payload fingerprint, TTL, and recovery behavior are public.

## 12. Results and Errors

An Action Result expresses at least `action_id`, status, and target. A successful Home write also contains `new_version`, `event_id`, execution time, and a target matching the request. Failure, denial, and conflict return structured error codes.

Standard error codes are defined in Core §15.11. Unknown Actions, unknown conditions, unavailable Capabilities, or indeterminate authorization must not execute.

## 13. Current Limitations

- Agent discovery, capability negotiation, connection transport, and provider selection remain Draft.
- Connection/Grant/Tool/Skill schemas are preview contracts and do not implement authentication or secret storage.
- Fallback admission and server time context are Draft contracts and require implementation tests.
- Long-running Action polling, cancellation, and recovery remain open.
- Approval records have a Draft JSON Schema, but the Validator cannot prove the approver's trust or business authority.
- Idempotency TTL and cross-device behavior remain under RFC-0002.
- The offline Validator cannot verify real authorization or concurrency behavior.
