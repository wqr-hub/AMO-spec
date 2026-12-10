# Specification Index

`AMO-Core.md` is the single maintained Core specification. Topic specifications are at different maturity levels: adopted `MUST`, `SHOULD`, and `MAY` clauses can be implemented, but items marked proposed or unspecified cannot support a complete certification claim.

| Document | Status | Purpose |
|---|---|---|
| [AMO-Core.md](AMO-Core.md) | Public Preview | Core V0.2.1 specification |
| [implementation-baseline.md](implementation-baseline.md) | Preview Baseline | 2026-12-10 behavior supplement |
| [AMO-Domain-Extension.md](AMO-Domain-Extension.md) | Draft | Extension boundaries and Manifest |
| [AMO-Agent.md](AMO-Agent.md) | Draft | Actions, Connections, Grants, Tools, Skills, fallback, server time, authorization, and approval |
| [AMO-Package.md](AMO-Package.md) | Not specified | Open Package requirements |
| [AMO-Security.md](AMO-Security.md) | Draft | Security, privacy, and trust boundaries |
| [AMO-Synchronization.md](AMO-Synchronization.md) | Draft | Conflict records, stable identity, tombstones, recovery, and observation sync |
| [AMO-Records.md](AMO-Records.md) | Draft | Independent Memory, Evidence, Event, Asset, Region, Observation, Reminder, and Embedding records |

## Reading Rules

- If clauses conflict, the newer and more specific rule in `AMO-Core.md` and `implementation-baseline.md` controls.
- Topic documents supplement areas that Core does not fully define and must not silently weaken mandatory Core clauses.
- Historical material is available in Git history rather than duplicated in the working tree.
- Topic documents link relevant RFCs. Draft status does not mean maintainers accepted the proposal.
- `AMO-Records.md` does not raise the Core version and does not require `amo.home 0.1.0` to implement every record type.

## Changing Specifications

Clauses, schemas, examples, and tests change together. Changes to identity, Actions, extensions, Packages, security, or synchronization semantics require the [RFC process](../GOVERNANCE.md#rfc-process).
