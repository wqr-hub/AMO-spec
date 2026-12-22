# Contributing

The AMO specification, schemas, examples, and tests evolve together. Before submitting a change, classify it as an erratum, compatible extension, or breaking change.

## Before You Start

1. Read [AMO Core](specification/AMO-Core.md), the [implementation baseline](specification/implementation-baseline.md), and [governance](GOVERNANCE.md).
2. For an obvious non-normative correction or tooling fix, open a PR directly. Otherwise open an Issue describing the problem, affected versions and clauses, expected behavior, and compatibility impact. Use the interoperability form for a difference between implementations and provide only synthetic data.
3. For new normative behavior or incompatible changes, propose or update an RFC under `proposals/` before implementation. Changes to Core structure, Action semantics, version rules, security boundaries, or extension mechanisms require an RFC. See the [change and review paths](GOVERNANCE.md#versions-and-compatibility).
4. Use Discussions for questions and early ideas when enabled; otherwise use Issues. For potential vulnerabilities or privacy incidents, follow [SECURITY.md](SECURITY.md) and do not open a public thread.

## Change Requirements

- Normative clauses use `MUST`, `SHOULD`, and `MAY` with the meaning defined in Core §3.
- New required fields, changed field meanings, and renamed identifiers are incompatible changes requiring MAJOR-version review.
- Schemas preserve unknown fields by default. Do not add broad prohibitions that break forward compatibility unless the specification explicitly requires them.
- Every new object, Action, or extension example must have a corresponding valid or invalid test.
- Identifiers, types, and capabilities use stable namespaces and update `registries/`.
- Documents, schemas, registries, examples, and tests remain synchronized in one pull request.
- Git-tracked copy, notes, comments, templates, and documentation must be English. Only `README.md` contains the three README language versions.

## Local Checks

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

Run before committing:

```sh
python tools/validator/validate.py --kind bundle examples/home/household.json
python tools/validator/validate.py --kind action examples/home/adjust-inventory.action.json
python -m unittest discover -s tests -v
python tools/check_public_repo.py
```

## Documentation Conventions

- Files use UTF-8 and LF line endings.
- Use concise, verifiable English.
- Use RFC 3339 timestamps with an offset in examples.
- Do not commit real household data, customer data, tokens, private media links, or unauthorized identifiers.
- Use `specification/AMO-Core.md` as the stable Core link.
- Local absolute paths, usernames, tentative prices, and internal customer information must not enter public documents.

## Public and Internal Material

`internal/` is the local startup-planning area and is excluded by `.gitignore`. It does not enter commits or public releases. Tentative prices, revenue assumptions, internal roadmaps, customer research, and unadopted proposals belong there by default.

Before internal material becomes public, obtain an explicit adoption decision and remove non-public pricing, budgets, customer or partner data, credentials, and unverifiable market claims. Public documents must not link to `internal/`.

## RFC Lifecycle

RFCs move through draft, community review, maintainer review, acceptance or rejection, implementation, and release. Link the review Issue and record the decision and rationale in the proposal. Acceptance does not merge implementation work or publish a release. Major disagreements cannot be resolved by a code merge without public discussion.

## License and Provenance

Contributors must have the right to submit their content. Default component licensing is:

- `specification/` and governance documents: CC BY 4.0.
- Schemas, code, tests, and executable examples: Apache License 2.0.
- AMO names, logos, and certification marks: not licensed; see [TRADEMARK.md](TRADEMARK.md).

See [LICENSE](LICENSE) for the full mapping. Until a formal contribution agreement or DCO requirement is published, maintainers must record the licensing assumption in the merge.
