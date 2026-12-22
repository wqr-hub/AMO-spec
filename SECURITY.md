# Security Policy

## Reporting Security Issues

Do not disclose exploitable vulnerabilities, private household data, credentials, unresolved import bypasses, or reproducible attack payloads in a public Issue.

Use GitHub's [private vulnerability reporting form](https://github.com/wqr-hub/AMO-spec/security/advisories/new) when it is enabled. If the form is unavailable, contact a maintainer through the verified private channel published for the preview. Do not fall back to a public Issue or Discussion, even to request help with a sensitive report.

Before making the repository public, maintainers must enable and verify that form, publish a verified backup private contact, and document an acknowledgment target they can maintain. An acknowledgment is not a fix deadline. Until these channels are verified, the presence of the form link does not mean private submissions are available.

A report should include affected versions, attack prerequisites, impact, minimal reproduction, and whether it involves data exposure or unauthorized Actions. Remove real personal information and access credentials.

## Security Boundaries

- Imported objects, extensions, Evidence, and Memory are untrusted data.
- Text or metadata in objects must not be interpreted as executable instructions.
- Capability does not grant permission. Deny when authorization cannot be established.
- Client-submitted approval status is not a trusted credential.
- Schema validation does not prove security, authorization, or transaction correctness.
- Package import must limit file count, extracted size, compression ratio, paths, and content types.

## In Scope

- Unauthorized read, modification, export, or replay.
- Actor forgery and cross-tenant or cross-family access.
- Duplicate side effects from version conflicts, idempotency reuse, or partial commit.
- Path traversal, archive bombs, malformed packages, and hostile extensions.
- Data loss, execution, or policy bypass through unknown fields or extensions.
- Signature, checksum, or publisher-identity verification flaws.

## Disclosure and Remediation

Maintainers should confirm impact, prepare a fix and regression tests, and coordinate disclosure. A specification defect may require an erratum, schema update, and reference tests together. An implementation-only patch must still document compatibility impact.
