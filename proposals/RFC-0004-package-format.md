# RFC-0004: Package Format

- Status: Draft
- Priority: P0
- Related clauses: Core §17.3, §21, §27.3

## Problem

Portability requires a verifiable archive, Manifest, resource references, integrity protection, and failure recovery, not an undefined JSON array.

## Current Proposal

- A Package contains a Manifest, Core objects, extension payloads, media, and migration reports.
- The Manifest declares Core, schema, extension, Action, and format versions.
- Import limits file count, total size, extracted size, compression ratio, paths, and MIME types.
- Import failure produces zero writes or an explicit compensating result.
- Unknown fields, extensions, stable IDs, relations, and original time semantics are preserved.
- Checksums do not replace publisher signatures.
- A Package can carry independent Memory, Evidence, Event, Asset, Region, and Embedding Reference records and reports object, relation, and record counts separately.
- Asset uses content addressing and explicit resource references. Region must not be disguised as a Relation field intended only for object IDs.
- Missing assets or partial resources produce unresolved-reference and data-loss reports; schema success alone cannot prove portability.
- Import/export reports distinguish missing Assets, deletion tasks, active-reference blocks, and unresolved business references.
- Approved snapshots bind the exact content digest, scope, environment, business date, and approval validity.

## Open Questions

- Default ZIP use and other archive containers.
- Manifest paths, media addressing, deduplication, and Asset/Region coordinate conversion.
- Signatures, encryption, key rotation, and algorithm deprecation.
- Partial import, chunking, resumable import, and repeated import.
- Deletion-task portability and approved-snapshot evidence.

## Acceptance

- Security tests cover path traversal and archive bombs.
- Two implementations round-trip unknown data.
- Migration reports identify unresolved references, conflicts, and data loss.
- Independent records, unknown Profiles, and missing media are included in round-trip testing.
