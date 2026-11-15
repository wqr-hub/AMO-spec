# Governance

AMO is maintained as an open standard. Governance must be public and traceable and must distinguish standards decisions, reference implementations, and certification status.

## Maintainer Responsibilities

AMO Maintainers are responsible for:

- Reviewing Core and topic specification changes.
- Managing versions, release notes, and compatibility declarations.
- Maintaining object, relation, capability, evidence, event, and extension registries.
- Reviewing domain extensions and withdrawal proposals.
- Resolving specification ambiguity with a recorded rationale.
- Maintaining the scope of conformance and interoperability tests.
- Keeping certification criteria, test scope, and commercial-service boundaries public and reviewable.

The current preview is maintained under temporary AMO project responsibility. A formal maintainer roster, terms, and conflict-handling process must be published before the first stable release.

## Decision Principles

- Protect identity stability, data ownership, and forward compatibility.
- Do not make one application, database, model, or transport protocol a Core prerequisite.
- Keep Capability, Policy, and Approval separate.
- Deny by default; do not execute an Action when authorization cannot be established.
- Mark unverified capabilities as experimental.
- Commercial relationships, certification revenue, and customer relationships must not change technical standards conclusions.

## RFC Process

```text
Draft -> Community Review -> Maintainer Review -> Accept / Reject -> Implement -> Release
```

1. Add or update an RFC under `proposals/` with motivation, scope, compatibility, security impact, migration, and open questions.
2. Request public feedback for at least one reviewable period.
3. Maintainers record a decision to accept, accept with changes, defer, or reject, with rationale.
4. After acceptance, update specifications, schemas, registries, examples, and tests together.
5. Change an RFC to `Accepted` or `Implemented` only after the release and compatibility declaration are complete.

Normative `MUST`, `SHOULD`, and `MAY` wording follows [Core §3](specification/AMO-Core.md#3-normative-terminology).

## Versions and Compatibility

- Core uses `MAJOR.MINOR.PATCH`.
- MAJOR indicates incompatible structural or semantic change.
- MINOR indicates backward-compatible additions and optional fields.
- PATCH indicates non-breaking corrections.
- Extensions use independent versions and inclusive lower/exclusive upper compatibility ranges.
- An untested Core version must not be listed in `tested_core_versions` merely because the version numbers are close.

## Extension Registration

Namespaces must declare maintainer, version, compatibility range, object types, relations, and capabilities. Registry entry does not mean security approval. Unknown extensions must be preserved as data and must not be executed by a Core Reader.

## Commercial and Certification Governance

See [COMMERCIAL.md](COMMERCIAL.md) for the commercial model and [TRADEMARK.md](TRADEMARK.md) for brand rules.

- Commercial use of AMO Core remains free. Paid offerings focus on enterprise tools, services, hosting, official review, and brand rights.
- Certification criteria, test scope, version requirements, and known limitations must be public and reproducible by companies.
- Certification fees may cover official review, reproduction, certificates, periodic review, and mark authorization. They must not buy a passing conclusion.
- Standards decisions and certification commercial decisions follow separate records. Participants must disclose and recuse themselves from conflicts.
- Certification must state validity, supported scope, and revocation conditions. Material changes require re-review.
- Certification partners and review bodies must disclose identity, responsibilities, and conflicts of interest.
- A commercial service may end independently, but it cannot withdraw licenses already granted under the open Core, schema, or baseline test licenses.

## Release and Claims

Release notes must record specification versions, schema versions, example revisions, test results, and known limitations. Implementation compatibility declarations must list tested versions, extensions, Actions, and conformance levels. Unverified content must be marked experimental.

## Public Feedback

General standards discussion uses GitHub Issues. Sensitive security reports use the repository Security Advisory process described in [SECURITY.md](SECURITY.md). Maintainers should retain links to material discussions that affect specification interpretation.
