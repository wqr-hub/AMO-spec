"""Offline preview conformance checks, never an authorization or Action executor."""

import argparse
import json
import math
import re
from datetime import datetime
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
HOME_TYPES = {"amo.home:FAMILY", "amo.home:SPACE", "amo.home:ITEM_INSTANCE"}
HOME_ACTIONS = {"amo.home:ADJUST_INVENTORY", "amo.home:MOVE_ITEM"}
FAMILY = "amo.home:BELONGS_TO_FAMILY"
LOCATION = "amo.core:LOCATED_IN"
FORMATS = FormatChecker()


@FORMATS.checks("date-time", raises=(ValueError, OverflowError))
def timestamp(value):
    if not isinstance(value, str):
        return True
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[Zz]|[+-]\d{2}:\d{2})", value):
        return False
    if value[-1].upper() != "Z" and (int(value[-5:-3]) > 23 or int(value[-2:]) > 59):
        return False
    datetime.fromisoformat(value.upper().replace("Z", "+00:00"))
    return True


def reject_constant(value):
    raise ValueError(f"Non-finite JSON number: {value}")


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path):
    with Path(path).open(encoding="utf-8") as stream:
        return json.load(stream, parse_constant=reject_constant, object_pairs_hook=unique_keys)


def finite_errors(value, path="$"):
    errors = []
    if isinstance(value, float) and not math.isfinite(value):
        errors.append(f"{path}: number must be finite")
    elif isinstance(value, dict):
        for key, child in value.items():
            errors.extend(finite_errors(child, f"{path}.{key}"))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            errors.extend(finite_errors(child, f"{path}[{index}]"))
    return errors


def schema_errors(value, name):
    schema = read_json(ROOT / "schemas" / name)
    # All references in this baseline are local JSON pointers; no network resolver.
    validator = Draft202012Validator(schema, format_checker=FORMATS)
    return [f"$.{'.'.join(map(str, error.absolute_path))}: {error.message}"
            for error in validator.iter_errors(value)]


def validate_object(value):
    errors = finite_errors(value) + schema_errors(value, "core/object.schema.json")
    if errors:
        return errors
    errors.extend(schema_errors(value, "extensions/home.schema.json"))
    relations = value["relations"]
    seen = set()
    for relation in relations:
        if relation["source_object_id"] != value["object_id"]:
            errors.append("$.relations: source_object_id must equal containing object_id")
        if relation["relation_id"] in seen:
            errors.append("$.relations: duplicate relation_id")
        seen.add(relation["relation_id"])
    if value["object_type"] in {"amo.home:SPACE", "amo.home:ITEM_INSTANCE"}:
        families = [r for r in relations if r["relation_type"] == FAMILY]
        locations = [r for r in relations if r["relation_type"] == LOCATION]
        if len(families) != 1:
            errors.append("$.relations: Home item/space requires exactly one family")
        if len(locations) > 1:
            errors.append("$.relations: Home item/space permits at most one location")
        payload = value.get("extensions", {}).get("amo.home", {})
        storage = payload.get("storage", {}) if isinstance(payload, dict) else {}
        if isinstance(storage, dict) and "space_id" in storage:
            if len(locations) != 1 or storage["space_id"] != locations[0]["target_object_id"]:
                errors.append("$.extensions.amo.home.storage.space_id: inconsistent location projection")
        if "quantity" in value["state"]["values"]:
            errors.append("$.state.values.quantity: Home quantity authority is extensions.amo.home.inventory")
    return errors


def validate_bundle(values, allow_unresolved=False):
    if not isinstance(values, list):
        return ["$: bundle must be an array of objects"]
    errors = []
    for index, value in enumerate(values):
        errors.extend(f"$[{index}]: {error}" for error in validate_object(value))
    if errors:
        return errors
    objects = {o["object_id"]: o for o in values}
    if len(objects) != len(values):
        errors.append("$: duplicate object_id")
    relation_ids = set()
    parents = {}

    def family_id(obj):
        return next((r["target_object_id"] for r in obj["relations"] if r["relation_type"] == FAMILY), None)

    for obj in values:
        for relation in obj["relations"]:
            rid = relation["relation_id"]
            if rid in relation_ids:
                errors.append(f"$.relations: duplicate relation_id {rid}")
            relation_ids.add(rid)
            target = objects.get(relation["target_object_id"])
            if target is None:
                if not allow_unresolved:
                    errors.append(f"{obj['object_id']}: unresolved target {relation['target_object_id']}")
                continue
            if obj["object_type"] not in HOME_TYPES:
                continue
            if relation["relation_type"] == FAMILY and target["object_type"] != "amo.home:FAMILY":
                errors.append(f"{rid}: family target must be amo.home:FAMILY")
            if relation["relation_type"] == LOCATION:
                if target["object_type"] != "amo.home:SPACE":
                    errors.append(f"{rid}: location target must be amo.home:SPACE")
                if family_id(obj) != family_id(target):
                    errors.append(f"{rid}: cross-family location")
                if obj["object_type"] == "amo.home:SPACE":
                    parents[obj["object_id"]] = target["object_id"]
    for start in parents:
        visited = set()
        current = start
        while current in parents:
            if current in visited:
                errors.append(f"{start}: space cycle")
                break
            visited.add(current)
            current = parents[current]
    return errors


def validate_action(value):
    errors = finite_errors(value) + schema_errors(value, "core/action-request.schema.json")
    if errors or value["action_type"] not in HOME_ACTIONS:
        return errors
    if "expected_version" not in value.get("preconditions", {}):
        errors.append("$.preconditions.expected_version: required for Home writes")
    if value["execution"]["mode"] == "EXECUTE" and not value["execution"].get("idempotency_key"):
        errors.append("$.execution.idempotency_key: required for Home EXECUTE")
    if value["action_type"] == "amo.home:ADJUST_INVENTORY":
        schema = {"type": "object", "required": ["quantity", "unit"], "properties": {"quantity": {"type": "number", "minimum": 0}, "unit": {"type": "string", "minLength": 1, "pattern": r"\S"}}}
    else:
        schema = {"type": "object", "required": ["to_space_id"], "properties": {"to_space_id": {"type": "string", "minLength": 1, "pattern": r"\S"}}}
    errors.extend(f"$.input: {e.message}" for e in Draft202012Validator(schema).iter_errors(value["input"]))
    return errors


def validate_result(value, request=None):
    errors = finite_errors(value) + schema_errors(value, "core/action-result.schema.json")
    if request is not None:
        request_errors = validate_action(request)
        if request_errors:
            return errors + [f"request: {e}" for e in request_errors]
        if isinstance(value, dict) and value.get("action_id") != request["action_id"]:
            errors.append("$.action_id: does not match request")
        if not errors and request["action_type"] in HOME_ACTIONS and request["execution"]["mode"] == "EXECUTE" and value["status"] == "SUCCEEDED":
            if value.get("result", {}).get("new_version") != request["preconditions"]["expected_version"] + 1:
                errors.append("$.result.new_version: must advance expected_version by one")
            for key in ("target", "event", "executed_at"):
                if key not in value:
                    errors.append(f"$.{key}: required for successful Home write")
            if value.get("target") != request["target"]:
                errors.append("$.target: does not match request")
    return errors


def validate_record(value, schema_name):
    return finite_errors(value) + schema_errors(value, schema_name)


def validate_memory(value):
    errors = validate_record(value, "core/memory.schema.json")
    if errors:
        return errors
    home = value.get("extensions", {}).get("amo.home")
    if home is not None:
        errors.extend(schema_errors(value, "extensions/home/memory.schema.json"))
        if errors:
            return errors
        if value["scope"]["scope_type"] == "FAMILY" and value["scope"]["scope_id"] != home["family_object_id"]:
            errors.append("$.extensions.amo.home.family_object_id: must match FAMILY scope_id")
        if "storage" in home:
            errors.append("$.extensions.amo.home.storage: Home object storage projection is not valid in Memory")
    return errors


def validate_event(value):
    errors = validate_record(value, "core/event.schema.json")
    if errors:
        return errors
    occurred = datetime.fromisoformat(value["occurred_at"].upper().replace("Z", "+00:00"))
    recorded = datetime.fromisoformat(value["recorded_at"].upper().replace("Z", "+00:00"))
    if recorded < occurred:
        errors.append("$.recorded_at: must not precede occurred_at")
    before = value.get("object_version_before")
    after = value.get("object_version_after")
    if before is not None and after is not None and after < before:
        errors.append("$.object_version_after: must not be less than object_version_before")
    return errors


def validate_evidence(value):
    return validate_record(value, "core/evidence.schema.json")


def validate_asset(value):
    return validate_record(value, "core/asset.schema.json")


def validate_region(value):
    errors = validate_record(value, "core/region.schema.json")
    if errors:
        return errors
    bbox = value["bbox"]
    if bbox["x_min"] >= bbox["x_max"] or bbox["y_min"] >= bbox["y_max"]:
        errors.append("$.bbox: minimum coordinates must be less than maximum coordinates")
    if value["coordinate_system"]["kind"] == "NORMALIZED":
        if any(bbox[key] > 1 for key in ("x_min", "y_min", "x_max", "y_max")):
            errors.append("$.bbox: normalized coordinates must not exceed 1")
    return errors


def validate_embedding(value):
    return validate_record(value, "core/embedding-reference.schema.json")


def validate_agent_connection(value):
    return validate_record(value, "agent/agent-connection.schema.json")


def validate_agent_grant(value):
    errors = validate_record(value, "agent/agent-grant.schema.json")
    if errors:
        return errors
    issued = _record_time(value["issued_at"], "issued_at")
    expires = _record_time(value.get("expires_at"), "expires_at")
    if issued is not None and expires is not None and expires < issued:
        errors.append("$.expires_at: must not precede issued_at")
    return errors


def validate_tool_descriptor(value):
    return validate_record(value, "agent/tool-descriptor.schema.json")


def validate_tool_result(value):
    return validate_record(value, "agent/tool-result.schema.json")


def validate_provider_capability(value):
    return validate_record(value, "agent/provider-capability.schema.json")


def validate_skill_manifest(value):
    errors = validate_record(value, "agent/skill-manifest.schema.json")
    if errors:
        return errors
    if value["access_mode"] == "READ_ONLY":
        write_scopes = [
            scope for scope in value["permission_scopes"]
            if "write" in scope.lower() or "admin" in scope.lower()
        ]
        if write_scopes:
            errors.append("$.permission_scopes: READ_ONLY skill must not request write or admin scopes")
    return errors


def validate_reminder(value):
    errors = validate_record(value, "extensions/home/reminder.schema.json")
    if errors:
        return errors
    created = _record_time(value["created_at"], "created_at")
    updated = _record_time(value["updated_at"], "updated_at")
    if created is not None and updated is not None and updated < created:
        errors.append("$.updated_at: must not precede created_at")
    return errors


def validate_sync_conflict(value):
    errors = validate_record(value, "core/sync-conflict.schema.json")
    if errors:
        return errors
    source_ids = [candidate["source_id"] for candidate in value["candidates"]]
    if len(source_ids) != len(set(source_ids)):
        errors.append("$.candidates: source_id values must be unique")
    return errors


def _record_time(value, label):
    try:
        return datetime.fromisoformat(str(value).upper().replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def validate_observation(value):
    errors = validate_record(value, "extensions/home/observation.schema.json")
    if errors:
        return errors
    region_ids = [region["region_id"] for region in value.get("regions", [])]
    if len(region_ids) != len(set(region_ids)):
        errors.append("$.regions: duplicate region_id")
    observed = _record_time(value["observed_at"], "observed_at")
    recorded = _record_time(value["recorded_at"], "recorded_at")
    if observed is None:
        errors.append("$.observed_at: must be a valid date-time")
    if recorded is None:
        errors.append("$.recorded_at: must be a valid date-time")
    if observed is not None and recorded is not None and recorded < observed:
        errors.append("$.recorded_at: must not precede observed_at")
    if value["source"] == "RECEIPT" and value.get("observation_type") != "MANUALLY_CONFIRMED":
        errors.append("$.source: RECEIPT requires observation_type MANUALLY_CONFIRMED")
    if value.get("observation_kind") == "VISUAL":
        if not value.get("asset_id") or not value.get("regions") or not value.get("detector"):
            errors.append("$.observation_kind: VISUAL requires asset_id, regions, and detector")
    subject_ids = value.get("subject_object_ids", [])
    if len(subject_ids) != len(set(subject_ids)):
        errors.append("$.subject_object_ids: duplicate object_id")
    return errors


def validate_query_request(value):
    errors = validate_record(value, "extensions/home/query-request.schema.json")
    if errors:
        return errors
    filters = value.get("filters", {})
    quantity_min = filters.get("quantity_min")
    quantity_max = filters.get("quantity_max")
    if (
        quantity_min is not None
        and quantity_max is not None
        and quantity_min > quantity_max
    ):
        errors.append("$.filters.quantity_min: must not exceed quantity_max")
    return errors


def validate_query_result(value):
    errors = validate_record(value, "extensions/home/query-result.schema.json")
    if errors:
        return errors
    coverage = value["coverage"]
    if value["completeness"] == "COMPLETE" and coverage["partial_reasons"]:
        errors.append("$.coverage.partial_reasons: must be empty for COMPLETE results")
    if value["outcome"] == "FOUND" and not value["items"]:
        errors.append("$.items: FOUND requires at least one result")
    if value["outcome"] in {"NOT_FOUND", "NOT_AUTHORIZED", "NOT_SYNCED"} and value["items"]:
        errors.append(f"$.items: {value['outcome']} must not contain results")
    if value["status"] in {"REJECTED", "FAILED"} and value["items"]:
        errors.append(f"$.items: {value['status']} must not contain results")
    for index, item in enumerate(value["items"]):
        expected = {
            "CURRENT_STATE": "EXACT",
            "OBSERVATION": "OBSERVED",
            "CONFIRMED_MEMORY": "MEMORY",
            "SIMILARITY_CANDIDATE": "SIMILAR"
        }[item["source_type"]]
        if item["match_kind"] != expected:
            errors.append(f"$.items[{index}].match_kind: {item['source_type']} requires {expected}")
        if item["source_type"] not in value["result_sources"]:
            errors.append(f"$.items[{index}].source_type: must be declared in result_sources")
    return errors


VALIDATORS = {
    "object": validate_object,
    "action": validate_action,
    "memory": validate_memory,
    "event": validate_event,
    "evidence": validate_evidence,
    "asset": validate_asset,
    "region": validate_region,
    "embedding": validate_embedding,
    "agent-connection": validate_agent_connection,
    "agent-grant": validate_agent_grant,
    "tool-descriptor": validate_tool_descriptor,
    "tool-result": validate_tool_result,
    "provider-capability": validate_provider_capability,
    "skill-manifest": validate_skill_manifest,
    "reminder": validate_reminder,
    "sync-conflict": validate_sync_conflict,
    "observation": validate_observation,
    "query-request": validate_query_request,
    "query-result": validate_query_result,
}
KINDS = [
    "object", "bundle", "action", "result", "memory", "event", "evidence",
    "asset", "region", "embedding", "observation", "query-request", "query-result",
    "agent-connection", "agent-grant", "tool-descriptor", "tool-result",
    "provider-capability", "skill-manifest", "reminder", "sync-conflict",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kind", required=True, choices=KINDS)
    parser.add_argument("--allow-unresolved", action="store_true")
    parser.add_argument("--request", help="Match a result to its Action Request (Home write checks)")
    parser.add_argument("path")
    args = parser.parse_args()
    if args.request and args.kind != "result":
        parser.error("--request is only valid with --kind result")
    if args.allow_unresolved and args.kind != "bundle":
        parser.error("--allow-unresolved is only valid with --kind bundle")
    try:
        value = read_json(args.path)
        if args.kind == "bundle":
            errors = validate_bundle(value, args.allow_unresolved)
        elif args.kind == "result":
            errors = validate_result(value, read_json(args.request) if args.request else None)
        else:
            errors = VALIDATORS[args.kind](value)
    except (ValueError, OSError) as error:
        errors = [str(error)]
    for error in errors:
        print(f"ERROR {error}")
    if args.allow_unresolved:
        print("WARNING: unresolved references permitted; this does not establish graph completeness or write safety.")
    if not errors:
        print("PASS: preview static checks only; authorization, execution and transaction behavior not verified.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
