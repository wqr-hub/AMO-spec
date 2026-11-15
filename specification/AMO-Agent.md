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

## 5. Execution and Idempotency

Version check and write MUST share an atomic commit boundary or equivalent race protection. A successful write advances the target version and produces a related Event.

- Same scope, key, and semantic payload return the original result without advancing the version.
- Same scope and key with a different semantic payload return `IDEMPOTENCY_CONFLICT`.
- New requests use new keys even when content is identical.
- Replay still checks current caller authorization.
- Scope, payload fingerprint, TTL, and recovery behavior are public.

## 6. Results and Errors

An Action Result expresses at least `action_id`, status, and target. A successful Home write also contains `new_version`, `event_id`, execution time, and a target matching the request. Failure, denial, and conflict return structured error codes.

Standard error codes are defined in Core §15.11. Unknown Actions, unknown conditions, unavailable Capabilities, or indeterminate authorization must not execute.

## 7. Current Limitations

- Agent discovery, capability negotiation, and transport remain Draft.
- Long-running Action polling, cancellation, and recovery remain open.
- Approval records have no independent JSON Schema.
- Idempotency TTL and cross-device behavior remain under RFC-0002.
- The offline Validator cannot verify real authorization or concurrency behavior.
