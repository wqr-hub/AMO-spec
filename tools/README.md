# Tools

| Tool | Status | Purpose |
|---|---|---|
| [Validator](validator/) | Preview | Validate Core, Home, Action, Result, and Draft Records/Profiles |
| Content boundary checker | Preview | Check public/internal/local-only separation, language policy, structure, and tentative-price markers |
| Converter | Planned | Application/AMO migration, ID mapping, and loss reporting |
| Inspector | Planned | Diagnose objects, relations, extensions, references, and compatibility claims |

Tools do not access the network by default, execute Actions, or replace implementation authorization, transaction, or security testing.

`tools/validate.py` remains a compatibility entry point. New integrations should use `tools/validator/validate.py` or `python -m tools.validator.validate`.

Converter and Inspector do not get empty directories before actual code exists. See [AMO-Records.md](../specification/AMO-Records.md), [AMO-Package.md](../specification/AMO-Package.md), and [RFC-0004](../proposals/RFC-0004-package-format.md).
