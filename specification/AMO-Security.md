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

## 4. Approval and Idempotency

Approval records bind operation content, subject, target, approver, and validity. Changed content or expired approval requires new approval.

Idempotency scope binds to a tenant or equivalent security boundary. Replay checks current permissions. Expired retries are not automatically safe replays.

## 5. Import and Privacy

Imports limit path, file count, size, compression ratio, and content type and provide zero-write or compensating failure behavior. Exports and migration reports exclude unauthorized private content, tokens, real media links, and complete household data.

## 6. Cryptography

Core does not mandate a signature or encryption algorithm. A formal Security Specification must define:

- Package signatures and integrity verification.
- Trusted publisher metadata and key rotation.
- Optional encryption and key management.
- Verification failure, algorithm deprecation, and downgrade behavior.
- The distinction between checksums and publisher authentication.

Existing examples cannot claim a secure package format before algorithms and key management are specified.
