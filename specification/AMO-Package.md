# AMO Package Specification

- Status: Not specified
- Related Core: §17.3, §21, §27.3
- Related RFC: [RFC-0004](../proposals/RFC-0004-package-format.md)

## 1. Current Status

AMO Core V0.2.1 does not define a formal `.amo` Package. `examples/home/household.json` is only an object collection fixture, not a Package, transport protocol, or archive.

An application's existing `.amo` 2.0 format is not an AMO Package merely because its version constant changed.

## 2. Required Future Coverage

- Archive layout, Manifest, and media resource addressing.
- Core, object schema, extension, and Action version declarations.
- File count, total size, extracted size, and compression-ratio limits.
- Checksums, integrity verification, publisher identity, and optional signatures.
- Optional encryption, key management, and decryption failure behavior.
- Path normalization, symlinks, executable content, and MIME type handling.
- Import transaction, zero-write or compensating results, retry, and recovery.
- Identity, relation, unknown-field, unknown-extension, and original-time fidelity.
- Migration reports, data-loss disclosure, and privacy filtering.
- Missing Assets, active-reference blocks, deletion tasks, and unresolved references.
- Approval records that identify exact input digests, scope, environment, and validity.

## 3. Import Security Baseline

Implementations must defend against path traversal, malformed JSON, archive bombs, oversized files, hostile extensions, and identifier conflicts. Object data MUST be treated as untrusted and cannot execute automatically.

A checksum detects accidental change but cannot prove publisher identity. Without signature verification, a package cannot be claimed as publisher-authenticated.

Export and import must distinguish a missing Asset, a pending or failed deletion task, and an unresolved business reference. An approved aggregate or snapshot can be packaged only with an approval bound to the same content digest and scope.

## 4. Completion Criteria

Before RFC-0004 is accepted, this repository provides only object collection examples and migration samples. A formal Package specification needs:

1. A machine-validated Manifest schema.
2. Defined success and error semantics for import/export.
3. Security fixtures.
4. Portability evidence from at least two implementations.
5. Fidelity evidence for unknown fields, unknown extensions, and unresolved references.
