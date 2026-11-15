# Domain Extensions

The current release scope contains only `amo.home 0.1.0` and its Draft Profiles. `amo.vehicle`, `amo.industrial`, and `amo.enterprise` are namespace examples in Core, not published extensions with manifests, schemas, maintainers, or compatibility declarations. No empty placeholder directories are created.

| Extension | Status | Entry |
|---|---|---|
| `amo.home` | Public Preview 0.1.0 | [README](home/README.md), [Manifest](home/extension.json), [Profiles Draft](home/profiles/README.md) |
| `amo.vehicle` | Reserved example only | Not published |
| `amo.industrial` | Reserved example only | Not published |
| `amo.enterprise` | Reserved example only | Not published |

A new extension requires at least a Manifest, maintainer, version and Core compatibility range, object types, relations, capabilities, schemas, valid/invalid fixtures, and migration notes. A directory or draft does not imply registration or security approval.

Formal identifiers are indexed in [registries/extensions](../registries/extensions/registry.json). Rules are in [AMO-Domain-Extension.md](../specification/AMO-Domain-Extension.md).
