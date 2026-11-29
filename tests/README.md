# Tests

| Directory | Scope | Status |
|---|---|---|
| [conformance](conformance/) | Schema, structure, Home, Draft Records/Profiles/Agent contracts, and repository consistency | Preview |
| [interoperability](interoperability/) | Unknown fields, third-party relation IDs, and same-name space identity fidelity | Preview |
| Security suite | Authorization, import, approval, isolation, and withdrawal behavior | Planned |

Shared JSON fixtures are under [examples/](../examples/README.md). There is no duplicate `tests/fixtures/` index.

Run current tests:

```sh
python -m unittest discover -s tests -v
```

Tests cover only behavior explicitly asserted in this repository. Real concurrency, database transactions, server authorization, withdrawal propagation, and crash recovery require evidence from the implementation repository. No empty security test directory exists before behavior tests are added.
