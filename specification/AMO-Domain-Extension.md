# AMO Domain Extension Specification

- Status: Draft
- Related Core: §14, §20, §23
- Related RFC: [RFC-0003](../proposals/RFC-0003-domain-extension.md)

## 1. Purpose

Domain extensions carry industry-specific object types, properties, relations, and capabilities while keeping Core general. An extension is not a way around the Core envelope and cannot treat unknown domain data as executable instructions.

## 2. Current Requirements

Every extension MUST:

- Use a globally distinguishable namespace, recommended as `amo.<domain>`.
- Declare maintainer, version, and Core compatibility.
- Declare object types, additional fields, applicable relations, and capabilities.
- Provide schemas, valid examples, and invalid examples.
- Preserve unknown fields while validating known payload semantics.

Compatibility uses inclusive `minimum` and exclusive `maximum_exclusive` version bounds. `tested_core_versions` lists versions actually tested; adjacent versions are not automatically supported.

## 3. Manifest

`extension.json` should contain at least:

```json
{
  "extension_id": "amo.example",
  "name": "Example Extension",
  "description": "A minimal example extension.",
  "version": "0.1.0",
  "status": "DRAFT",
  "amo_core_compatibility": {
    "minimum": "0.2.0",
    "maximum_exclusive": "0.3.0"
  },
  "tested_core_versions": ["0.2.0"],
  "maintainer": "Example maintainers",
  "license": "Declared by the extension",
  "object_types": ["amo.example:THING"],
  "dependencies": []
}
```

A formal Manifest schema still requires RFC-0003. The `amo.home` Manifest is the current preview sample.

## 4. Data Placement

- Domain authoritative data MUST live under `extensions[extension_id]`.
- `state.values` may contain Core state or an explicitly declared read-only projection.
- A projection defines source, key, and atomic consistency rules; two independently writable copies are forbidden.
- Unknown extensions MUST retain their original location during lossless import/export. Interpreters MUST NOT execute unknown payloads.

## 5. Versioning and Registration

- Extension versions are independent from Core and Package versions.
- MAJOR indicates incompatible schema or semantic change.
- Upgrades record migration requirements.
- An identifier in `registries/extensions/registry.json` does not imply security approval.
- Namespace ownership, revocation, deprecation, and transfer remain governance decisions.

## 6. Open Questions

- Is centralized namespace ownership required?
- Must Manifest be machine-validated and signed?
- May extensions define projections of Core fields?
- How is fidelity demonstrated for unknown extensions during partial read, edit, and re-export?

## 7. Reference Extension

[amo.home](../extensions/home/README.md) is the first public preview extension and covers only a minimal family, space, and inventory item model. It is not a complete household application model and does not claim conformance.
