# Changelog

## Unreleased / Public participation

- Defined direct fixes, compatible additions, and incompatible changes, with separate RFC, merge, and release decisions.
- Documented public feedback triage and private reporting readiness; added a synthetic interoperability report form.
- Used Homiuno as the public product name for the Home reference implementation candidate.
- Pinned the CI timezone database so time-context validation does not depend on runner image aliases.
- Added GitHub Discussion templates for general questions, Q&A, ideas, and implementation experience.

## 0.2.1 Public Preview / 2026-12-10

This patch release includes the Agent, Observation, Query, Reminder, and Sync Draft revisions previously tracked below as Unreleased.

- Added Embedding Identity as the compatibility boundary for provider, model, modality, dimensions, vector space, preprocessing, and fallback state.
- Added embedding read scopes and strict source/modality/vector-space filtering before ranking.
- Added fail-closed Agent Fallback Admission and trusted server time context contracts.
- Added Home Inventory Read Scope semantics for family, visibility, lifecycle, zero quantity, and authorization separation.
- Added Asset deletion tasks with durable retry, generation, cancellation, and active-reference protection.
- Added exact-input Approval Records for aggregate and snapshot workflows without standardizing product metrics.
- Clarified retention, logical deletion, privacy erasure, and audit-chain separation.
- Raised Core to `0.2.1`; `amo.home` remains `0.1.0` and Profile target versions remain `0.2.0`.
- Added an explicit Core `0.2.0` compatibility fixture and `--core-version` exact-validation path.
- Closed Fallback self-contradictions, strict approval digest/date/expiry binding, Embedding preprocess/index boundaries, timezone validation, and lifecycle timestamp checks.
- Closed approval binding to require payload, trusted environment/scope/business-date context, and explicit scope-type comparison.
- Defined non-empty embedding read scopes and canonical SHA-256 identity hashes for embedding index tasks.

## Unreleased / English-only public content and trilingual README

- Converted all Git-tracked copy, templates, comments, and documentation to English.
- Added a `Homiuno` reference implementation section to `amo.home` with application scenarios, Core mapping, end-to-end flow, and non-certification boundaries.
- Kept English, Simplified Chinese, and Traditional Chinese only in `README.md`.
- Promoted the English Core V0.2.0 text to the canonical `specification/AMO-Core.md`.
- Removed obsolete archive copies; V0.1.1 remains available in Git history.
- Renamed the implementation baseline to `specification/implementation-baseline.md`.
- Added automated checks that reject Chinese text outside the trilingual README.

## Unreleased / Internal planning and repository cleanup

- Added the local `internal/` startup-planning area to `.gitignore`; no internal files are tracked.
- Moved migration, historical review, and reference-implementation acceptance records under `internal/migration/`.
- Added the `amo-project-maintainer` Skill and public/internal boundary checker.
- Removed local absolute paths and usernames from public migration material before moving it to internal.
- Removed placeholder and redirect-only README files and collapsed plans into top-level indexes.
- Deleted the legacy root specification redirect. External links must use `specification/AMO-Core.md`.

## Unreleased / Open-standard commercialization

- Adopted the Open Standard, Open Ecosystem model: Core is free for personal, team, and commercial use; enterprise tools, certification, hosting, and technical services are optional paid offerings.
- Added `COMMERCIAL.md` and `TRADEMARK.md`; certification fees cover review and brand rights, not a passing result.
- Converted component licensing to effective rules and added the full CC BY 4.0 and Apache License 2.0 texts.
- Separated standards decisions from certification commercial decisions in governance and added conflict, re-review, and revocation boundaries.
- Removed tentative pricing from public documents; internal pricing assumptions remain outside Git.

## Unreleased / home-app feedback adoption

- Adopted feedback on household Memory, read-only Query, change Events, image Regions, Embedding compatibility, multi-device withdrawal, and migration fidelity.
- Added `AMO-Records.md` and Draft schemas for Memory, Evidence, Event, Asset, Region, and Embedding Reference.
- Added Draft `amo.home 0.2.0` Memory, Query, and Observation Profiles and RFC-0008 without changing the `0.1.0` Manifest.
- Fixed Home boundaries: memory is not inventory, query is not writing, sharing revocation is not entity deletion, and names are not identities.
- Added positive and negative fixtures for same-name spaces, Memory, Query, Observation, Event, Asset/Region, and Embedding.
- Extended the Validator with time/version ordering, coordinate bounds, completeness, and source checks.
- Allocated cross-domain follow-up to RFC-0001 through RFC-0007.
- Expanded the Draft Observation Profile for visual/manual/device/system sources, match kinds, optional media, device identity boundaries, scoped `NOT_VISIBLE`, and framed 3D coordinates.
- Extended the Draft Query Profile with Observation results, declared/observed location separation, location-status filters, and unobserved partial coverage.
- Added Draft Sync and Records boundaries for observation idempotency, retry recovery, trust separation, and record lifecycle semantics.
- Added Draft Agent Connection, Grant/Scope, Tool Descriptor/Result, Provider Capability, and Skill Manifest contracts.
- Added the Home Reminder Profile and independent reminder schema without changing object state semantics.
- Expanded Embedding Reference sources and required vector-space metadata for text/image separation.
- Added field-level synchronization conflict records and fixtures without standardizing a merge algorithm.

## Unreleased / Repository initialization

- Established the `specification/`, `schemas/`, `registries/`, `extensions/`, `examples/`, `sdk/`, `tools/`, `tests/`, and `proposals/` structure.
- Established `specification/AMO-Core.md` as the canonical Core specification.
- Added component licensing, governance, contribution rules, roadmap, security policy, and code of conduct.
- Added object, relation, capability, evidence, event, and extension preview registries.
- Added Core, Agent, Home, Record, and Profile examples; invalid fixtures; RFC-0001 through RFC-0008; and GitHub templates.
- Moved the Validator and conformance tests into the proposed structure while preserving the legacy command entry point.

## 0.2.0 Public Preview Baseline / 2026-11-11

This is a baseline revision of an unstable draft, not a pure correction. Implementers MUST record the revision date and actual support scope; `amo_version=0.2.0` alone does not distinguish the older draft from this baseline.

- Unified required Core fields and corrected incomplete object examples and Home type mappings.
- Clarified domain authoritative data versus state projections and unified risk enums and extension version ranges.
- Strengthened atomic version checks, trusted Actor, approval binding, idempotency conflicts, and recovery requirements.
- Clarified identity preservation, unknown-data fidelity, migration reporting, and relation recovery acceptance.
- Added the `amo.home 0.1.0` minimal extension, schemas, examples, Validator, and regression tests.
- Added the reference-implementation migration checklist without modifying application code, configuration, or databases.

Before a stable release, assign a distinct release version or immutable release identifier and synchronize schemas, examples, behavior suites, licensing, and governance. A signed release and formal certification process are not yet established.
