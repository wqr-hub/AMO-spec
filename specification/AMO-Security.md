# AMO Security Specification

- Status: Draft
- Related Core: §9, §15, §17, §21
- Related RFC: [RFC-0007](../proposals/RFC-0007-security-trust.md)

## 1. Security Principles

- Least privilege and deny by default.
- Separate data access from execution permission.
- Data minimization and user-controlled export.
- Safe handling of unknown extensions.
- Audit records for state changes.
- Actor, approval, and delegation derive from trusted context.

## 2. Threat Boundaries

Treat the following as untrusted:

- Core objects and unknown fields.
- Domain extensions.
- Evidence, Event, Memory, and Embedding records.
- Agent-generated Actions.
- Imported Packages, media, and external identifiers.

Instructions, tool suggestions, or prompts inside object data are not execution commands. Agents cannot bypass application authorization because a stored value contains instructions.

## 3. Authorization

Policy must be evaluated by a deterministic policy engine. Reject when:

- Actor authentication is absent or invalid.
- Actor and trusted delegation differ.
- Scope crosses tenant, family, or resource limits.
- A condition or operator is unknown.
- An explicit rule says `DENY`.
- Authorization cannot be determined.

Visibility classification is not complete authorization. `SHARED` does not automatically permit every user to read or write.

## 4. Agent Authorization Boundaries

Connection, Grant, Scope, Token metadata, Approval, Policy, and Capability are separate controls:

- A Connection authenticates an Agent or application session.
- A Grant binds a subject to selected scopes and a resource boundary.
- A Scope names permitted access and must be minimal. Read and write access are separate.
- Token storage should preserve hashes or references, not plaintext bearer values.
- Rotation and revocation invalidate active authorization and replay paths.
- Approval confirms a specific operation; it is not a reusable Scope.
- Policy remains the business authorization decision.

A read scope does not imply write access. A Capability does not imply a Scope. A Tool permission does not bypass Policy or Approval. Client-provided provider, family, Actor, or scope markers cannot elevate the trusted execution context.

## 5. Approval and Idempotency

Approval records bind operation content, subject, target, approver, and validity. `APPROVED` records require a valid SHA-256 content digest, a valid `business_date` when present, and a future expiration. The structural Approval Record permits `business_date` to be absent because it can also represent non-date-bound lifecycle states. Changed content, environment, scope, or expired approval requires new approval.

Idempotency scope binds to a tenant or equivalent security boundary. Replay checks current permissions. Expired retries are not automatically safe replays.

An approval reference must bind to current operation semantics and remain resolvable by a trusted service. If the target, payload, Actor, scope, or approval time changes, a new approval is required. Replaying an approved Action after Grant or Connection revocation MUST fail.

For aggregate or snapshot-based workflows, approval should bind a cryptographic digest of the exact input, the resource scope, environment, business date, approver, approval time, and validity. A complete binding decision MUST evaluate all of the following supplied by a trusted server context: canonical payload digest, `environment`, `scope.scope_type`, `scope.scope_id`, and `business_date`. If those inputs are unavailable, a digest-only result MUST be reported only as a digest match and MUST NOT claim that the approval is fully bound. The CLI requires `--approval-payload` and `--approval-context` together and does not provide a digest-only success path.

Missing, partial, or small-sample data must not be represented as zero or normal without an explicit data-quality status. The Validator checks structural binding consistency only; trusted approver authority, context provenance, current validity, and server-record provenance remain implementation concerns.

Schema: [`approval-record.schema.json`](../schemas/core/approval-record.schema.json)

Binding context schema: [`approval-context.schema.json`](../schemas/core/approval-context.schema.json)

## 6. Tools, Skills, and Knowledge

Tool execution uses server-resolved Actor, tenant, family, and scope context. Tool inputs and outputs are schema-validated. Read-only Tools and Skills must not receive write scopes.

Skill instructions and retrieved knowledge are untrusted content. They cannot authorize a Tool, override Policy, or bypass confirmation. A Skill can invoke only registered Tools explicitly allowed by both the Skill Manifest and server-side authorization.

Plan or recommendation records may be stored, but their proposed changes require separate confirmed Actions.

## 7. Asset Lifecycle and Retention

Asset logical status is separate from physical deletion. Physical cleanup should use a durable deletion task that is retryable, cancellable, generation-aware, and blocked while active business references remain.

Schema: [`asset-deletion-task.schema.json`](../schemas/core/asset-deletion-task.schema.json)

Deleting an Asset intent does not automatically delete Core objects, Evidence, Events, or Memory. Privacy withdrawal, sharing withdrawal, logical deletion, and physical erasure remain separate decisions.

Retention policy may archive high-growth audit records before deletion, but retention periods, archive tables, and archive payload formats remain application choices. AMO requires that retention, logical deletion, privacy erasure, audit-chain needs, and export reporting remain explicit and reconcilable.

## 8. Import and Privacy

Imports limit path, file count, size, compression ratio, and content type and provide zero-write or compensating failure behavior. Exports and migration reports exclude unauthorized private content, tokens, real media links, and complete household data.

## 9. Cryptography

Core does not mandate a signature or encryption algorithm. A formal Security Specification must define:

- Package signatures and integrity verification.
- Trusted publisher metadata and key rotation.
- Optional encryption and key management.
- Verification failure, algorithm deprecation, and downgrade behavior.
- The distinction between checksums and publisher authentication.

Existing examples cannot claim a secure package format before algorithms and key management are specified.
