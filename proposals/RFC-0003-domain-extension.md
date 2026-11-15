# RFC-0003: Domain Extensions

- Status: Draft
- Priority: P0
- Related clauses: Core §14, §20

## Problem

Industry data cannot keep expanding Core, yet extensions must remain identifiable, versioned, verifiable, and safe for unknown-data handling.

## Current Proposal

- Namespaces use `amo.<domain>` and declare a maintainer.
- The Manifest declares version, Core compatibility, tested versions, object types, relations, and capabilities.
- Domain authoritative data lives under `extensions[extension_id]`.
- Unknown extensions stay in place and are never executed automatically.
- Extension upgrades provide migration rules.
- Optional capabilities use independently discoverable Profiles, and implementations declare subsets.
- Old extension versions retain their fixtures; a version-constant change must not overwrite the previous artifacts.

## Open Questions

- Manifest JSON Schema, signing, and registration review.
- Ownership, revocation, transfer, and deprecation.
- Whether extensions may define projections and how atomic consistency is maintained.
- Dependency and conflict resolution.
- Whether Profile is a first-class Manifest object and how Profile versions/subsets are declared.

## Acceptance

- At least two extensions pass the same Manifest checks.
- Unknown extensions and fields round-trip without loss.
- Invalid payloads, version conflicts, and dependency errors produce structured reports.
- Unsupported Profiles are preserved or reported without rejecting a valid Core object.
