# SDKs

| SDK | Priority | Status | Planned Scope |
|---|---|---|---|
| Python | P0 | Planned | Objects, records, Actions, fidelity JSON, Validator/Converter interfaces |
| TypeScript | P1 | Planned | Web/Agent Core types, schema validation, Action and Query interfaces |
| Dart | P1 | Planned | Flutter object models, relation graphs, Actions, extensions, migration adaptation |

SDKs reuse repository schemas and fixtures instead of maintaining incompatible models. No package is currently published, and no empty language directory contains only planned documentation.

Common requirements:

- Preserve unknown fields, unknown extensions, and unresolved references.
- Do not treat Capability, schema success, or SDK type success as authorization.
- Do not hard-code REST, MCP, a database, or vector storage.
- Version declarations distinguish Core, extension Profiles, Packages, and SDK versions.
