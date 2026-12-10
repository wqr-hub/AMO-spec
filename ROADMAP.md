# Roadmap

This roadmap follows Core §25 and records current repository status. Dates and release labels are not commitments until maintainers approve them.

| Phase | Goal | Current State | Main Gap |
|---|---|---|---|
| 1 | Unify the Core standard | Public preview | Formal schema review and extension registration |
| 2 | Agent interoperability | Partial draft | Agent transport, approval records, error registry, behavior tests |
| 3 | Package and security | Boundaries only | `.amo` Package, signatures, encryption, import transactions |
| 4 | SDK and Validator | Preview tools | Python, TypeScript, and Dart SDKs; Converter; cross-language fixtures |
| 5 | Ecosystem | Planned | Public registry, more domain extensions, cross-Agent demonstrations |

## Phase 1: Unify the Core Standard

- Maintain `AMO Core V0.2.1` and the implementation baseline.
- Review Core, Action Request/Result, and Home Extension schemas publicly.
- Review the Draft companion schemas for Memory, Evidence, Event, Asset, Region, and Embedding Reference.
- Review `amo.home 0.2.0` Memory, Query, Observation, and Reminder Profiles while preserving `0.1.0` fixtures.
- Review the Home Reminder Profile for user attention, deduplication, and lifecycle boundaries.
- Maintain object, relation, capability, evidence, event, and extension registries.
- Enforce invalid examples, document-link checks, and repository-structure checks.

## Phase 2: Agent Interoperability

- Finalize the Action Contract, authorization, and approval model.
- Define idempotency scope, payload fingerprints, retention, and recovery semantics.
- Define `AMO-Agent.md` and Agent transport boundaries.
- Define discovery, read-only invocation, source distinction, and completeness for Home Query.
- Define Agent Connection, Grant/Scope, Tool, Provider Capability, and Skill contracts.
- Add fail-closed fallback admission and trusted server time context.
- Add authorization-denial, version-conflict, replay, and concurrency tests.

## Phase 3: Package and Security

- Define `.amo` archive layout, Manifest, checksums, and import transactions.
- Define signatures, publisher identity, optional encryption, and Asset/Region resource integrity.
- Add tests for path traversal, archive bombs, oversized payloads, and hostile extensions.

## Phase 4: Developer Tools

- Publish the Python SDK for objects, records, Actions, and fidelity-preserving export.
- Add TypeScript and Dart SDKs.
- Build Extension Validator, Migration Converter, and Inspector.
- Publish conformance fixtures reusable across implementations.

## Phase 5: Open Ecosystem

- Establish public extension registration and withdrawal.
- Validate Home, Vehicle, Industrial, Enterprise, and other extensions.
- Publish cross-Agent and cross-application demonstrations for object understanding and authorized operations.
- Establish a reproducible AMO Compatible / Certified review and re-review process.
- Publish the official ecosystem catalog, certification partners, and revocation mechanism.

## Commercial Track

The commercial model uses open standards plus value-added services. See [COMMERCIAL.md](COMMERCIAL.md).

| Track | Not Charged | Charged |
|---|---|---|
| Open Core | Core, schemas, baseline Validator, baseline tests | None |
| Professional | Documentation and community support | Enterprise tools, migration, private deployment, consulting, SLAs |
| Certified | Public tests and self-declarations | Official review, certificates, re-review, brand rights |

Sequence:

1. Keep Core licensing and baseline tools openly available.
2. Put certification criteria, test scope, and revocation under public governance.
3. Build enterprise Validator/TCK and migration tools.
4. Open hosting, private deployment, and certification only after real demand and security prerequisites are met.

## Immediate Priorities

1. Clarify Core identity, Actions, and extension boundaries through RFC-0001 to RFC-0003 and review RFC-0008 Home Profiles.
2. Extend preview tests to reference-implementation transaction, authorization, and migration behavior.
3. Complete the minimum implementation-ready Package, Agent, and Security specifications.
4. Before opening certification, confirm trademark registration, maintainer disclosure, certification criteria, and re-review rules.
