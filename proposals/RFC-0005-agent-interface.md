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

## Open Questions

- Minimum discovery document and capability negotiation format.
- Synchronous and asynchronous task lifecycles.
- Cancellation, progress, partial results, and retries.
- Transport security, version negotiation, MCP mapping, and Home Query capability granularity.

## Acceptance

- At least two transports carry equivalent Action semantics.
- Unknown capabilities, incompatible versions, and transport failures are distinguishable.
- Transport cannot bypass Policy, approval, or idempotency.
- Query invocations do not write, advance versions, or retain execution permission.
