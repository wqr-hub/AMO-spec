# RFC-0002: Action Contract

- Status: Draft
- Priority: P0
- Related clauses: Core §8, §9, §15, §19

## Problem

Agents and applications need an auditable, authorized, retryable operation contract instead of application-specific commands or client-asserted approval.

## Current Proposal

- A request contains a stable Action ID, namespaced type, target, trusted Actor, input, preconditions, and execution mode.
- `PROPOSE` and `VALIDATE` do not commit business state. `EXECUTE` checks authorization, version, and approval again.
- Writes use `expected_version`; check and write share an atomic boundary.
- A successful write increments the version once and returns the new version and Event ID.
- Idempotency keys bind to scope and a canonical payload fingerprint. A different payload under the same key returns `IDEMPOTENCY_CONFLICT`.
- Client `APPROVED` status is not trusted approval.
- Read-only queries, Memory retrieval, and Observation reads are not write Actions. They do not retain execution permission or advance versions.

## Open Questions

- Recommended TTL, cross-device scope, and expired-retry behavior for idempotency keys.
- Polling, cancellation, and recovery for long-running Actions.
- Batch Actions, multi-object transactions, and compensation.
- Whether Action discovery and transport belong in Core or a separate Agent specification.

## Acceptance

- Authorization denial, version conflict, idempotency conflict, and duplicate side effects have behavior tests.
- Recovery works after a failure between business commit and result recording.
- Approval or payload changes prevent reuse of old approval.
- A failed query or read cannot be recorded as a successful write or entity deletion.
