# AMO Validator

The preview Validator provides:

- Strict JSON reading with duplicate-key and non-finite-number rejection.
- Core Object, Action Request, Action Result, and Draft record schema validation.
- RFC 3339 timestamp validation with offsets.
- Home family/location cardinality, space cycle, cross-family location, and projection checks.
- Home Action minimum version, idempotency-key, and input checks.
- Request/result target, version-increment, and Event-reference checks.
- Draft checks for Memory, Event, Evidence, Asset, Region, Embedding, Observation, and Query.
- Memory confirmation, Event time/version order, Region bounds, Observation Region identity, and Query completeness semantics.
- Exact Core-version selection, complete approval digest/environment/scope/business-date binding, runtime timezone resolution, and lifecycle timestamp ordering.

## Commands

```sh
python tools/validator/validate.py --kind object examples/core/object.json
python tools/validator/validate.py --kind bundle examples/home/household.json
python tools/validator/validate.py --kind action examples/agent/action-request.json
python tools/validator/validate.py --kind result \
  --request examples/home/adjust-inventory.action.json \
  examples/home/adjust-inventory.result.json
python tools/validator/validate.py --kind memory examples/home/memory-record.json
python tools/validator/validate.py --kind query-result examples/home/query-result.json
python tools/validator/validate.py --kind observation examples/home/observation.json
python tools/validator/validate.py --kind bundle \
  --core-version 0.2.0 examples/home/household-0.2.0.json
python tools/validator/validate.py --kind approval-binding \
  --approval-payload examples/core/approval-payload.json \
  --approval-context examples/core/approval-context.json \
  examples/core/approval-record.json
```

`--allow-unresolved` applies only to bundles and permits external relation targets to be absent. It prints a warning because graph completeness and write safety are not established.

`--kind approval-binding` requires both `--approval-payload` and `--approval-context`. The context MUST contain `environment`, `scope.scope_type`, `scope.scope_id`, and `business_date`, and it must be supplied by the caller's trusted server context. A passing command means only that the digest and those context fields match. It does not establish context provenance, approver authority, current validity, or execution authorization.

## Boundaries

The Validator does not execute Policy conditions, verify approval, persist idempotency, run transactions, test concurrency, or perform migrations. Schema success cannot prove Level 1, 2, or 3 conformance or that an Action, Query, or Observation is authorized.
