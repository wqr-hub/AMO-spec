---
name: amo-project-maintainer
description: Maintain the public AMO standard repository while keeping local internal planning out of Git. Use when editing AMO specifications, schemas, examples, tests, commercial or licensing documents, repository structure, or validation workflows.
---

# AMO Project Maintainer

AMO is a public standards repository. Every file that enters Git must be suitable for public release, review, and verification.

## Content Boundaries

- `internal/` is the local startup-planning area and is excluded by `.gitignore`. Do not commit internal material, links, paths, or conclusions to public content.
- Before internal material becomes public, it must have an explicit adoption decision and must remove tentative pricing, budgets, customer information, partner information, internal disputes, credentials, and unverifiable market claims.
- When public suitability is unclear, place material in `internal/` first. Do not add it to public documents and clean it later.
- The README repository tree defines the public top-level layout. Before adding an unlisted document or directory, decide whether it belongs in `internal/`; if it must be public, update the README structure in the same change.

Public documents may contain only:

- Adopted principles, rules, and architecture.
- Published schemas, profiles, RFCs, and tests, or items explicitly marked Draft.
- Verifiable licensing, trademark, certification, and compatibility statements.
- Service tiers and commercial principles that do not constitute a quote. Specific prices, discounts, and revenue targets stay in `internal/`.

## Language Policy

- All Git-tracked copy, notes, comments, templates, and documentation must be English.
- Only `README.md` may contain English, Simplified Chinese, and Traditional Chinese versions.
- Do not add localized files such as `*.zh-CN.md` or Chinese-only templates.

## Start-of-Work Checks

1. Run `git status --short --branch`.
2. Confirm that `internal/` appears in `.gitignore`.
3. Decide whether the request modifies the public repository, internal planning, or promotes material from internal to public.
4. Find the single source of truth and inspect related schemas, examples, registries, tests, and version declarations.
5. Do not infer that a feature is released because a directory exists. Keep Draft, Planned, and Public Preview distinct.

## Editing Rules

### Specifications and Versions

- `specification/AMO-Core.md` is the single Core specification source. Topic documents must not silently weaken mandatory clauses.
- Core, `amo.home`, Profiles, schemas, Packages, applications, and implementation versions are separate version axes.
- Do not increase manifests, schemas, or `tested_core_versions` without an explicit release decision.
- When adding capabilities such as Memory, Query, or Observation, first determine whether they belong in Core Records, Home Profiles, Agent, Package, Sync, or Security.

### Public Documents

- Keep one primary index per top-level domain. Do not add README files that contain only Planned content or a second redirect.
- Keep project reports under `internal/migration/home-app/` and historical reports under its internal `analysis/` directory. Do not create a public migration directory.
- Do not retain legacy redirects, historical reviews, candidate lists, or other non-structural documents in the public root.
- Use reviewable English wording. Preserve the normative meaning of `MUST`, `SHOULD`, and `MAY`.
- Links must resolve to actual files. Do not link to `internal/`.
- Public commercial documents may describe free tiers, paid services, and certification principles, but must not disclose tentative prices.
- License by component: documentation uses CC BY 4.0; schemas, code, tests, and examples use Apache-2.0; trademarks are separate.

### Security and Data

- Do not commit real household data, customer data, tokens, keys, private media, or unauthorized identifiers.
- Treat imported objects, extensions, Memory, Evidence, and resources as untrusted data.
- Schema success is not authorization, transaction, idempotency, or security certification.
- Certification cannot purchase a passing result, and commercial relationships cannot change technical requirements.

## Validation

Prefer:

```sh
python tools/validator/validate.py --kind bundle examples/home/household.json
python tools/validator/validate.py --kind memory examples/home/memory-record.json
python tools/validator/validate.py --kind query-result examples/home/query-result.json
python -m unittest discover -s tests -v
```

Before finishing, run:

```sh
python .agents/skills/amo-project-maintainer/scripts/check_public_repo.py
```

The script checks `internal/` ignore status, tracked paths, public Markdown links to `internal/`, local absolute paths, language policy, and obvious tentative-price markers. It supplements, but does not replace, tests and human public-release review.

## Completion Conditions

- Public content contains no internal planning, tentative quotes, credentials, or undisclosed personal information.
- Specifications, schemas, examples, tests, indexes, and CHANGELOG entries are synchronized.
- No empty placeholder directories or meaningless indexes were added.
- Version declarations match actual status.
- Tests and the boundary script pass, or unverified items are explicitly reported.
