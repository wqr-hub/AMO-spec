## Change Summary

Describe the specification clauses, behavior, or repository structure changed.

Link the Issue or accepted RFC when applicable. Describe the version axis and migration impact, or state that this is a non-normative change. A merge does not publish a release.

## Compatibility

- [ ] No normative change
- [ ] Backward-compatible addition
- [ ] Incompatible change linked to an RFC
- [ ] Schemas, examples, and registries are synchronized

## Validation

```sh
python tools/validator/validate.py --kind bundle examples/home/household.json
python -m unittest discover -s tests -v
python tools/check_public_repo.py
```

Explain any check that was not run.

## Security and Data

- [ ] No real household data, credentials, or unauthorized private links
- [ ] Impact on unknown fields, unknown extensions, and unresolved references is documented
