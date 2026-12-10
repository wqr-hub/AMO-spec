# RFC-0007: Security and Trust

- Status: Draft
- Priority: P1
- Related clauses: Core §9, §15, §17, §21

## Problem

AMO objects flow through AI, Agents, import/export, and multi-application environments. Trusted identity, authorization, approval, import safety, and publisher verification need explicit boundaries.

## Current Proposal

- Deny by default. Do not execute when authorization cannot be determined.
- Actor identity comes from authentication or verified delegation.
- Capability, Policy, and Approval remain separate.
- Imported objects and extensions are untrusted data.
- Export and migration reports apply privacy filtering.
- Checksum, signature, encryption, and publisher identity are separate.
- Sharing revocation propagates to search indexes, attachment access, and timeline projections.
- PRIVATE does not mean single-device-only; authorized synchronization or encrypted backup preserves tenant isolation and withdrawal propagation.
- Connection, Grant, Scope, Token metadata, Approval, Policy, and Capability are distinct controls.
- Tokens are stored as hashes/references, refresh rotation is explicit, and revoking a Grant or Connection invalidates execution and replay paths.
- Read/write scopes are separate, minimal, and explicit. Default access should be read-only unless a write Grant is selected.
- Tool/Skill execution context is server-resolved; client or model values cannot override family, Actor, provider, or scope.
- Knowledge and Skill instructions are untrusted data and cannot authorize Tools or bypass confirmation.
- Asset logical deletion and physical cleanup are separate; deletion tasks are durable, retryable, cancellable, and blocked by active references.
- Approval binds exact input digests; approved aggregate snapshots cannot omit partial-data status.
- Retention, logical deletion, privacy erasure, and audit-chain preservation remain separately reportable.

## Open Questions

- Independent approval records and trust roots.
- Signed packages, key rotation, publisher revocation, and algorithm deprecation.
- Field-level sensitive data, privacy erasure, and audit retention.
- Cross-tenant, cross-family delegation and Home sharing sensitivity.
- OAuth/MCP token lifecycle, revocation propagation, and approval-reference trust roots.
- Retention-policy ownership and deletion-task audit requirements.

## Acceptance

- Forged Actors, expired approval, unknown conditions, and cross-boundary access are rejected.
- Malicious Packages are limited or rejected before writes.
- Security claims identify tested scope and do not use schema success as certification.
- Private changes stay out of shared timelines, and withdrawal does not expose old names, images, or memory text.
- Revoked Grants/Connections cannot execute or replay Actions or Tool calls.
- Read-only Skills cannot obtain write/admin scopes.
