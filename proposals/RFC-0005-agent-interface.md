# RFC-0005: Agent Interface

- Status: Draft
- Priority: P1
- Related clauses: Core §15, §22, §27.2

## Problem

AMO defines object and Action semantics but not how Agents discover capabilities, negotiate versions, submit requests, or track long-running work. AMO does not seek to replace MCP.

## Current Proposal

- Keep semantic and transport layers separate.
- Agents may exchange AMO structures through REST, MCP, local interfaces, or other transports.
- Capability discovery must distinguish "supported" from "authorized."
- Action status and error structures remain consistent.
- Authentication, delegation, and result replay must use trusted receiver-side controls.
- Query is read-only discovery. Results distinguish current state, confirmed memory, and similarity candidates and declare completeness.
- Unauthorized, unsynchronized, and unknown outcomes must not be represented as entity absence.
- Agent Connection, Grant, and Scope are separate from Capability, Policy, and Approval. Read/write scopes are explicit and minimal.
- Tool Descriptors declare schemas, read/write boundary, risk, confirmation, idempotency, timeout, and result limits.
- Tool Results distinguish success, not found, ambiguous, partial, and error, plus authority, truncation, retryability, and pagination.
- Provider Capability records declare supported execution modes; unsupported or incomplete tasks must not be represented as answered.
- Skill Manifests allow only registered Tool IDs, declare knowledge namespaces and scopes, and cannot execute arbitrary Tools.
- Knowledge and Skill instructions are non-executable data and cannot override authorization.
- Fallback Admission must fail closed for missing authentication, family scope, Provider capability, Agent mode, or non-retryable task state.
- Server time context supplies current date, timezone, and relative-time facts; model-generated time cannot be treated as fact.

## Open Questions

- Minimum discovery document and capability negotiation format.
- Synchronous and asynchronous task lifecycles.
- Cancellation, progress, partial results, and retries.
- Transport security, version negotiation, MCP mapping, and Home Query capability granularity.
- Connection/Grant revocation propagation and provider capability negotiation.
- Standard Tool ID namespacing and Skill output-contract versioning.
- Fallback rollout/entitlement ownership and time-context expiry behavior.

## Acceptance

- At least two transports carry equivalent Action semantics.
- Unknown capabilities, incompatible versions, and transport failures are distinguishable.
- Transport cannot bypass Policy, approval, or idempotency.
- Query invocations do not write, advance versions, or retain execution permission.
- Revoked Connections or Grants cannot execute or replay Tool calls.
- Read-only Skills cannot request write/admin scopes or mutate household state.
- Partial or unsupported Tool/provider results remain explicit.
- Fallback decisions expose reasons and never silently continue after an admission failure.
