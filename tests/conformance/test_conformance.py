import copy
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from tools.validator.validate import (ROOT, canonical_sha256, read_json,
                                      validate_action,
                                      validate_agent_connection, validate_agent_grant,
                                      validate_approval_binding, validate_approval_record,
                                      validate_asset, validate_asset_deletion_task,
                                      validate_embedding, validate_embedding_index_task,
                                      validate_embedding_read_scope,
                                      validate_event, validate_evidence, validate_memory,
                                      validate_observation, validate_query_request,
                                      validate_query_result, validate_region,
                                      validate_fallback_admission,
                                      validate_inventory_read_scope,
                                      validate_provider_capability, validate_reminder,
                                      validate_skill_manifest, validate_sync_conflict,
                                      validate_tool_descriptor, validate_tool_result,
                                      validate_time_context,
                                      validate_bundle, validate_object,
                                      validate_result)


class ConformanceTests(unittest.TestCase):
    def setUp(self):
        self.bundle = read_json(ROOT / "examples/home/household.json")
        self.item = self.bundle[-1]
        self.action = read_json(ROOT / "examples/home/adjust-inventory.action.json")
        self.result = read_json(ROOT / "examples/home/adjust-inventory.result.json")
        self.memory = read_json(ROOT / "examples/home/memory-record.json")
        self.event = read_json(ROOT / "examples/home/event-audit.json")
        self.evidence = read_json(ROOT / "examples/core/evidence-record.json")
        self.asset = read_json(ROOT / "examples/core/asset.json")
        self.region = read_json(ROOT / "examples/core/region.json")
        self.embedding = read_json(ROOT / "examples/core/embedding-reference.json")
        self.observation = read_json(ROOT / "examples/home/observation.json")
        self.observation_manual = read_json(ROOT / "examples/home/observation-manual.json")
        self.query_request = read_json(ROOT / "examples/home/query-request.json")
        self.query_result = read_json(ROOT / "examples/home/query-result.json")
        self.connection = read_json(ROOT / "examples/agent/connection.json")
        self.grant = read_json(ROOT / "examples/agent/grant.json")
        self.tool_descriptor = read_json(ROOT / "examples/agent/tool-descriptor.json")
        self.tool_result = read_json(ROOT / "examples/agent/tool-result.json")
        self.provider_capability = read_json(ROOT / "examples/agent/provider-capability.json")
        self.skill_manifest = read_json(ROOT / "examples/agent/skill-manifest.json")
        self.reminder = read_json(ROOT / "examples/home/reminder.json")
        self.sync_conflict = read_json(ROOT / "examples/core/sync-conflict.json")
        self.embedding_read_scope = read_json(ROOT / "examples/core/embedding-read-scope.json")
        self.fallback_admission = read_json(ROOT / "examples/agent/fallback-admission.json")
        self.time_context = read_json(ROOT / "examples/agent/time-context.json")
        self.asset_deletion_task = read_json(ROOT / "examples/core/asset-deletion-task.json")
        self.inventory_read_scope = read_json(ROOT / "examples/home/inventory-read-scope.json")
        self.approval_record = read_json(ROOT / "examples/core/approval-record.json")
        self.approval_payload = read_json(ROOT / "examples/core/approval-payload.json")
        self.approval_context = read_json(ROOT / "examples/core/approval-context.json")
        self.embedding_index_task = read_json(ROOT / "examples/core/embedding-index-task.json")

    def test_schema_definitions(self):
        for path in (ROOT / "schemas").rglob("*.json"):
            with self.subTest(path=path):
                Draft202012Validator.check_schema(read_json(path))

    def test_schema_refs_are_offline(self):
        def walk(value):
            if isinstance(value, dict):
                if "$ref" in value:
                    self.assertTrue(value["$ref"].startswith("#/"))
                for child in value.values():
                    walk(child)
            elif isinstance(value, list):
                for child in value:
                    walk(child)
        for path in (ROOT / "schemas").rglob("*.json"):
            walk(read_json(path))

    def test_cli_rejects_invalid_json_and_returns_nonzero(self):
        for source in ('{"x": 1, "x": 2}', '{"x": NaN}', '{"x": Infinity}', '{', '{}'):
            with self.subTest(source=source), tempfile.TemporaryDirectory(prefix="amo-validation-") as folder:
                path = Path(folder) / "invalid.json"
                path.write_text(source, encoding="utf-8")
                result = subprocess.run([sys.executable, str(ROOT / "tools/validate.py"), "--kind", "object", str(path)], capture_output=True, text=True)
                self.assertEqual(1, result.returncode, result.stderr)
                self.assertIn("ERROR", result.stdout)

    def test_valid_fixtures(self):
        self.assertEqual([], validate_bundle(self.bundle))
        legacy = read_json(ROOT / "examples/home/household-0.2.0.json")
        self.assertEqual([], validate_bundle(legacy, core_version="0.2.0"))
        self.assertTrue(validate_bundle(self.bundle, core_version="0.2.0"))
        self.assertEqual([], validate_action(self.action))
        self.assertEqual([], validate_result(self.result, self.action))

    def test_mandatory_envelope(self):
        fields = read_json(ROOT / "schemas/core/object.schema.json")["required"]
        for field in fields:
            with self.subTest(field=field):
                item = copy.deepcopy(self.item)
                del item[field]
                self.assertTrue(validate_object(item))

    def test_unknown_data_and_historical_identity(self):
        item = self.item
        item["object_type"] = "future.example:THING"
        item["object_id"] = "550e8400-e29b-41d4-a716-446655440000"
        item["relations"] = []
        item["identity"]["future"] = {"nested": [1, {"value": True}]}
        item["future_root"] = ["keep", {"position": "root"}]
        item["extensions"] = {"future.example": {"x": [1, 2]}}
        original = copy.deepcopy(item)
        self.assertEqual([], validate_object(item))
        self.assertEqual(original, item)
        self.assertEqual(original, json.loads(json.dumps(item)))

    def test_invalid_scalar_values(self):
        for path, bad in [
            (("amo_version",), "0.3.0"), (("schema_version",), "01.0.0"),
            (("created_at",), "2026-02-30T00:00:00Z"),
            (("updated_at",), "2026-11-11T00:00:00"),
            (("updated_at",), "2026-11-11T00:00:00+00:60"),
            (("state", "status"), "NORMAL"), (("state", "version"), -1),
            (("extensions", "amo.home", "inventory", "quantity"), -1),
            (("extensions", "amo.home", "inventory", "quantity"), float("inf")),
            (("extensions", "amo.home", "inventory", "unit"), " "),
        ]:
            with self.subTest(path=path, value=bad):
                item = copy.deepcopy(self.item)
                target = item
                for key in path[:-1]:
                    target = target[key]
                target[path[-1]] = bad
                self.assertTrue(validate_object(item))

    def test_home_payload_and_family_required(self):
        del self.item["extensions"]["amo.home"]["extension_version"]
        self.assertTrue(validate_object(self.item))
        self.setUp()
        self.item["relations"] = self.item["relations"][1:]
        self.assertTrue(validate_object(self.item))

    def test_duplicate_identity(self):
        self.bundle.append(copy.deepcopy(self.item))
        self.assertTrue(validate_bundle(self.bundle))

    def test_duplicate_relation_identity(self):
        self.item["relations"][0]["relation_id"] = self.bundle[1]["relations"][0]["relation_id"]
        self.assertTrue(validate_bundle(self.bundle))

    def test_relation_source(self):
        self.item["relations"][0]["source_object_id"] = "wrong"
        self.assertTrue(validate_object(self.item))

    def test_unresolved_target(self):
        partial = [self.item]
        self.assertTrue(validate_bundle(partial))
        self.assertEqual([], validate_bundle(partial, allow_unresolved=True))

    def test_location_projection(self):
        self.item["extensions"]["amo.home"]["storage"]["space_id"] = "wrong"
        self.assertTrue(validate_object(self.item))

    def test_location_target_type(self):
        self.item["relations"][1]["target_object_id"] = self.bundle[0]["object_id"]
        self.item["extensions"]["amo.home"]["storage"]["space_id"] = self.bundle[0]["object_id"]
        self.assertTrue(validate_bundle(self.bundle))

    def test_cross_family_location(self):
        family = copy.deepcopy(self.bundle[0])
        family["object_id"] = "second-family"
        self.bundle.append(family)
        self.item["relations"][0]["target_object_id"] = "second-family"
        self.assertTrue(validate_bundle(self.bundle))

    def test_space_cycle(self):
        space = self.bundle[1]
        space["relations"].append({"relation_id": "self-loop", "relation_type": "amo.core:LOCATED_IN", "source_object_id": space["object_id"], "target_object_id": space["object_id"], "properties": {}})
        self.assertTrue(validate_bundle(self.bundle))

    def test_second_location_and_quantity_authority(self):
        self.item["relations"].append(copy.deepcopy(self.item["relations"][1]))
        self.item["relations"][-1]["relation_id"] = "second-location"
        self.assertTrue(validate_object(self.item))
        self.setUp()
        self.item["state"]["values"]["quantity"] = 2
        self.assertTrue(validate_object(self.item))

    def test_home_action_requirements(self):
        for field in ("preconditions", "input", "actor"):
            with self.subTest(field=field):
                action = copy.deepcopy(self.action)
                del action[field]
                self.assertTrue(validate_action(action))
        del self.action["execution"]["idempotency_key"]
        self.assertTrue(validate_action(self.action))
        for mode in ("VALIDATE", "PROPOSE"):
            self.action["execution"]["mode"] = mode
            self.assertEqual([], validate_action(self.action))

    def test_home_action_inputs(self):
        for quantity in (-1, "1", float("nan"), True, False):
            self.action["input"]["quantity"] = quantity
            self.assertTrue(validate_action(self.action))
        self.setUp()
        self.action["action_type"] = "amo.home:MOVE_ITEM"
        self.assertTrue(validate_action(self.action))
        self.action["input"] = {"to_space_id": "amo:home:FRIDGE001"}
        self.assertEqual([], validate_action(self.action))
        self.action["preconditions"]["expected_version"] = -1
        self.assertTrue(validate_action(self.action))

    def test_unknown_action_is_data_not_execution(self):
        self.action["action_type"] = "future.example:RUN"
        self.action.pop("preconditions")
        self.assertEqual([], validate_action(self.action))

    def test_result_contract(self):
        self.result["result"]["new_version"] = 2
        self.assertTrue(validate_result(self.result, self.action))
        self.setUp()
        del self.result["event"]
        self.assertTrue(validate_result(self.result, self.action))
        self.assertTrue(validate_result({"action_id": "x", "status": "CONFLICT"}))
        self.assertEqual([], validate_result({"action_id": "x", "status": "CONFLICT", "error": {"code": "VERSION_CONFLICT", "message": "stale"}}))

    def test_non_object_inputs_do_not_crash(self):
        for value in (None, [], 1, "wrong"):
            self.assertTrue(validate_object(value))
            self.assertTrue(validate_action(value))
            self.assertTrue(validate_result(value))
            self.assertTrue(validate_memory(value))
            self.assertTrue(validate_event(value))
            self.assertTrue(validate_evidence(value))
            self.assertTrue(validate_asset(value))
            self.assertTrue(validate_region(value))
            self.assertTrue(validate_embedding(value))
            self.assertTrue(validate_observation(value))
            self.assertTrue(validate_query_request(value))
            self.assertTrue(validate_query_result(value))
            self.assertTrue(validate_agent_connection(value))
            self.assertTrue(validate_agent_grant(value))
            self.assertTrue(validate_tool_descriptor(value))
            self.assertTrue(validate_tool_result(value))
            self.assertTrue(validate_provider_capability(value))
            self.assertTrue(validate_skill_manifest(value))
            self.assertTrue(validate_reminder(value))
            self.assertTrue(validate_sync_conflict(value))
            self.assertTrue(validate_embedding_read_scope(value))
            self.assertTrue(validate_fallback_admission(value))
            self.assertTrue(validate_time_context(value))
            self.assertTrue(validate_asset_deletion_task(value))
            self.assertTrue(validate_inventory_read_scope(value))
            self.assertTrue(validate_approval_record(value))
            self.assertTrue(validate_embedding_index_task(value))

    def test_english_spec_complete_examples(self):
        text = (ROOT / "specification/AMO-Core.md").read_text(encoding="utf-8")
        required = read_json(ROOT / "schemas/core/object.schema.json")["required"]
        count = 0
        for block in re.findall(r"```(?:json)?\s*\n(.*?)\n```", text, re.S):
            try:
                value = json.loads(block)
            except json.JSONDecodeError:
                continue
            if isinstance(value, dict) and all(field in value for field in required):
                count += 1
                with self.subTest(object_id=value["object_id"]):
                    self.assertEqual([], validate_object(value))
            if isinstance(value, dict) and "action_type" in value and "execution" in value:
                self.assertEqual([], validate_action(value))
        self.assertGreaterEqual(count, 3)

    def test_manifest_versions(self):
        manifest = read_json(ROOT / "extensions/home/extension.json")
        parse = lambda value: tuple(map(int, value.split(".")))
        compatibility = manifest["amo_core_compatibility"]
        for version in manifest["tested_core_versions"]:
            self.assertLessEqual(parse(compatibility["minimum"]), parse(version))
            self.assertLess(parse(version), parse(compatibility["maximum_exclusive"]))

    def test_document_links(self):
        paths = [ROOT / "README.md", ROOT / "specification/AMO-Core.md",
                 ROOT / "specification/implementation-baseline.md",
                 ROOT / "extensions/home/README.md"]
        for path in paths:
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" in target or target.startswith(("#", "/")):
                    continue
                with self.subTest(document=path.name, target=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())

    def test_companion_record_fixtures(self):
        self.assertEqual([], validate_memory(self.memory))
        self.assertEqual([], validate_memory(read_json(ROOT / "examples/core/memory-record.json")))
        self.assertEqual([], validate_event(self.event))
        self.assertEqual([], validate_event(read_json(ROOT / "examples/core/event-record.json")))
        self.assertEqual([], validate_event(read_json(ROOT / "examples/home/event-relation.json")))
        self.assertEqual([], validate_evidence(self.evidence))
        self.assertEqual([], validate_asset(self.asset))
        self.assertEqual([], validate_region(self.region))
        self.assertEqual([], validate_embedding(self.embedding))
        self.assertEqual([], validate_observation(self.observation))
        self.assertEqual([], validate_observation(self.observation_manual))
        self.assertEqual([], validate_query_request(self.query_request))
        self.assertEqual([], validate_query_result(self.query_result))
        self.assertEqual([], validate_embedding(read_json(ROOT / "examples/core/embedding-text.json")))
        self.assertEqual([], validate_agent_connection(self.connection))
        self.assertEqual([], validate_agent_grant(self.grant))
        self.assertEqual([], validate_tool_descriptor(self.tool_descriptor))
        self.assertEqual([], validate_tool_result(self.tool_result))
        self.assertEqual([], validate_provider_capability(self.provider_capability))
        self.assertEqual([], validate_skill_manifest(self.skill_manifest))
        self.assertEqual([], validate_reminder(self.reminder))
        self.assertEqual([], validate_sync_conflict(self.sync_conflict))
        self.assertEqual([], validate_embedding_read_scope(self.embedding_read_scope))
        self.assertEqual([], validate_fallback_admission(self.fallback_admission))
        self.assertEqual([], validate_time_context(self.time_context))
        self.assertEqual([], validate_asset_deletion_task(self.asset_deletion_task))
        self.assertEqual([], validate_inventory_read_scope(self.inventory_read_scope))
        self.assertEqual([], validate_approval_record(self.approval_record))
        self.assertEqual([], validate_approval_binding(
            self.approval_record, self.approval_payload, self.approval_context
        ))
        self.assertEqual([], validate_embedding_index_task(self.embedding_index_task))

    def test_agent_and_reminder_boundaries(self):
        self.grant["expires_at"] = "2026-11-23T08:00:00Z"
        self.assertTrue(validate_agent_grant(self.grant))
        self.setUp()
        self.skill_manifest["permission_scopes"].append("amo.home:write")
        self.assertTrue(validate_skill_manifest(self.skill_manifest))
        self.setUp()
        self.fallback_admission["write_intent"] = True
        self.assertTrue(validate_fallback_admission(self.fallback_admission))
        self.setUp()
        self.fallback_admission["side_effect"] = True
        self.assertTrue(validate_fallback_admission(self.fallback_admission))
        self.setUp()
        self.fallback_admission["eligible"] = False
        self.assertTrue(validate_fallback_admission(self.fallback_admission))
        self.setUp()
        self.reminder["updated_at"] = "2026-11-29T08:00:00Z"
        self.assertTrue(validate_reminder(self.reminder))
        self.setUp()
        self.sync_conflict["candidates"][1]["source_id"] = self.sync_conflict["candidates"][0]["source_id"]
        self.assertTrue(validate_sync_conflict(self.sync_conflict))
        self.setUp()
        self.embedding["embedding_identity"]["vector_space"] = "different-space"
        self.assertTrue(validate_embedding(self.embedding))
        self.setUp()
        self.time_context["expires_at"] = "2026-12-09T23:59:59Z"
        self.assertTrue(validate_time_context(self.time_context))
        self.setUp()
        self.asset_deletion_task["active_reference_count"] = 0
        self.asset_deletion_task["status"] = "COMPLETED"
        self.assertTrue(validate_asset_deletion_task(self.asset_deletion_task))
        self.setUp()
        self.asset_deletion_task["active_reference_count"] = 0
        self.asset_deletion_task["status"] = "COMPLETED"
        self.asset_deletion_task["completed_at"] = "2026-12-10T07:59:59Z"
        self.assertTrue(validate_asset_deletion_task(self.asset_deletion_task))
        self.setUp()
        self.embedding["preprocess_version"] = "2.0"
        self.assertTrue(validate_embedding(self.embedding))
        self.setUp()
        self.embedding_index_task["completed_at"] = "2026-12-10T07:59:59Z"
        self.assertTrue(validate_embedding_index_task(self.embedding_index_task))
        self.setUp()
        self.embedding_index_task["identity_hash"] = "0" * 64
        self.assertTrue(validate_embedding_index_task(self.embedding_index_task))
        self.setUp()
        self.embedding_read_scope["modalities"] = []
        self.assertTrue(validate_embedding_read_scope(self.embedding_read_scope))
        self.setUp()
        self.embedding_read_scope["vector_spaces"] = []
        self.assertTrue(validate_embedding_read_scope(self.embedding_read_scope))
        self.setUp()
        self.time_context["timezone"] = "America/Argentina/Buenos_Aires"
        self.assertEqual([], validate_time_context(self.time_context))
        self.time_context["timezone"] = "CET"
        self.assertEqual([], validate_time_context(self.time_context))
        self.time_context["timezone"] = "NZ"
        self.assertEqual([], validate_time_context(self.time_context))
        self.time_context["timezone"] = "Mars/Olympus_Mons"
        self.assertTrue(validate_time_context(self.time_context))
        self.setUp()
        self.time_context["current_time"] = "2026-12-10T00:06:00Z"
        self.assertTrue(validate_time_context(self.time_context))
        self.setUp()
        self.inventory_read_scope["expires_at"] = "2026-12-10T07:59:59Z"
        self.assertTrue(validate_inventory_read_scope(self.inventory_read_scope))
        self.setUp()
        self.approval_record["expires_at"] = self.approval_record["approved_at"]
        self.assertTrue(validate_approval_record(self.approval_record))
        self.setUp()
        self.approval_record["content_hash"]["value"] = "not-a-sha256"
        self.assertTrue(validate_approval_record(self.approval_record))
        self.setUp()
        self.approval_record["business_date"] = "2026-12-99"
        self.assertTrue(validate_approval_record(self.approval_record))
        self.setUp()
        del self.approval_record["expires_at"]
        self.assertTrue(validate_approval_record(self.approval_record))
        self.setUp()
        changed_payload = copy.deepcopy(self.approval_payload)
        changed_payload["aggregate_digest"] = "changed"
        self.assertTrue(validate_approval_binding(
            self.approval_record, changed_payload, self.approval_context
        ))
        self.assertTrue(
            validate_approval_binding(
                self.approval_record,
                self.approval_payload,
                {**self.approval_context, "environment": "production"},
            )
        )
        self.assertTrue(
            validate_approval_binding(
                self.approval_record,
                self.approval_payload,
                {
                    **self.approval_context,
                    "scope": {
                        **self.approval_context["scope"],
                        "scope_id": "another-family",
                    },
                },
            )
        )
        self.assertTrue(
            validate_approval_binding(
                self.approval_record,
                self.approval_payload,
                {
                    **self.approval_context,
                    "scope": {
                        **self.approval_context["scope"],
                        "scope_type": "TENANT",
                    },
                },
            )
        )
        self.assertTrue(
            validate_approval_binding(
                self.approval_record,
                self.approval_payload,
                {**self.approval_context, "business_date": "2026-12-11"},
            )
        )
        self.setUp()
        del self.approval_record["business_date"]
        self.assertEqual([], validate_approval_record(self.approval_record))
        self.assertTrue(validate_approval_binding(
            self.approval_record, self.approval_payload, self.approval_context
        ))

    def test_approval_binding_cli_requires_full_context(self):
        command = [
            sys.executable,
            str(ROOT / "tools/validator/validate.py"),
            "--kind",
            "approval-binding",
            "--approval-payload",
            str(ROOT / "examples/core/approval-payload.json"),
            str(ROOT / "examples/core/approval-record.json"),
        ]
        missing_context = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(2, missing_context.returncode)
        self.assertIn("--approval-context", missing_context.stderr)

        cases = [
            (
                "environment",
                {**self.approval_context, "environment": "production"},
                "$.environment",
            ),
            (
                "scope id",
                {
                    **self.approval_context,
                    "scope": {
                        **self.approval_context["scope"],
                        "scope_id": "another-family",
                    },
                },
                "$.scope.scope_id",
            ),
            (
                "scope type",
                {
                    **self.approval_context,
                    "scope": {
                        **self.approval_context["scope"],
                        "scope_type": "TENANT",
                    },
                },
                "$.scope.scope_type",
            ),
            (
                "business date",
                {**self.approval_context, "business_date": "2026-12-11"},
                "$.business_date",
            ),
        ]
        with tempfile.TemporaryDirectory(prefix="amo-approval-binding-") as folder:
            for name, context, expected_error in cases:
                with self.subTest(field=name):
                    context_path = Path(folder) / f"{name.replace(' ', '-')}.json"
                    context_path.write_text(json.dumps(context), encoding="utf-8")
                    result = subprocess.run(
                        [
                            *command[:-1],
                            "--approval-context",
                            str(context_path),
                            command[-1],
                        ],
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(1, result.returncode, result.stdout + result.stderr)
                    self.assertIn(expected_error, result.stdout)

        result = subprocess.run(
            [
                *command[:-1],
                "--approval-context",
                str(ROOT / "examples/core/approval-context.json"),
                command[-1],
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("environment, scope, and business date match", result.stdout)
        self.assertIn("approver authority", result.stdout)

    def test_time_context_temporal_consistency(self):
        self.time_context.update({
            "issued_at": "2026-12-09T23:00:00Z",
            "expires_at": "2026-12-09T23:30:00Z",
            "current_time": "2026-12-10T00:00:00Z",
        })
        errors = validate_time_context(self.time_context)
        self.assertTrue(any("current_time" in error and "expires_at" in error for error in errors))

        self.setUp()
        self.time_context["current_time"] = self.time_context["expires_at"]
        self.assertEqual([], validate_time_context(self.time_context))

        self.setUp()
        self.time_context["current_time"] = "2026-12-09T23:59:59Z"
        errors = validate_time_context(self.time_context)
        self.assertTrue(any("current_time" in error and "issued_at" in error for error in errors))

        self.setUp()
        self.time_context["expires_at"] = self.time_context["issued_at"]
        errors = validate_time_context(self.time_context)
        self.assertTrue(any("expires_at" in error and "issued_at" in error for error in errors))

    def test_embedding_identity_hash_is_canonical_and_lowercase(self):
        identity = self.embedding_index_task["embedding_identity"]
        self.assertEqual(canonical_sha256(identity), self.embedding_index_task["identity_hash"])
        self.assertRegex(self.embedding_index_task["identity_hash"], r"^[0-9a-f]{64}$")

        reordered = {key: identity[key] for key in reversed(list(identity))}
        self.embedding_index_task["embedding_identity"] = reordered
        self.assertEqual([], validate_embedding_index_task(self.embedding_index_task))

        self.setUp()
        self.embedding_index_task["embedding_identity"]["unhashed_extension"] = "not allowed"
        self.assertTrue(validate_embedding_index_task(self.embedding_index_task))

        self.setUp()
        self.embedding_index_task["identity_hash"] = self.embedding_index_task["identity_hash"].upper()
        self.assertTrue(validate_embedding_index_task(self.embedding_index_task))

    def test_memory_is_not_inventory_or_storage(self):
        self.assertEqual([], validate_memory(self.memory))
        invalid = read_json(ROOT / "examples/home/invalid/memory-using-storage.json")
        self.assertTrue(validate_memory(invalid))
        home = self.memory["extensions"]["amo.home"]
        home["family_object_id"] = "another-family"
        self.assertTrue(validate_memory(self.memory))

    def test_same_name_spaces_remain_distinct(self):
        spaces = read_json(ROOT / "examples/home/same-name-spaces.json")
        self.assertEqual([], validate_bundle(spaces))
        north, south = spaces[1], spaces[2]
        self.assertEqual(north["identity"]["name"], south["identity"]["name"])
        self.assertNotEqual(north["object_id"], south["object_id"])

    def test_optional_storage_and_external_relation_id_preserved(self):
        item = copy.deepcopy(self.item)
        del item["extensions"]["amo.home"]["storage"]
        item["relations"][1]["relation_id"] = "third-party:relation:42"
        original = copy.deepcopy(item)
        self.assertEqual([], validate_object(item))
        self.assertEqual(original, item)

    def test_query_does_not_claim_unknown_existence(self):
        self.assertEqual([], validate_query_result(self.query_result))
        invalid = read_json(ROOT / "examples/home/invalid/partial-not-found.json")
        self.assertTrue(validate_query_result(invalid))
        self.query_result["items"][1]["match_kind"] = "EXACT"
        self.assertTrue(validate_query_result(self.query_result))
        self.setUp()
        self.query_result["items"][0]["match_kind"] = "SIMILAR"
        self.assertTrue(validate_query_result(self.query_result))
        self.setUp()
        self.query_request["filters"]["quantity_min"] = 2
        self.query_request["filters"]["quantity_max"] = 1
        self.assertTrue(validate_query_request(self.query_request))

    def test_event_time_and_version_order(self):
        self.assertEqual([], validate_event(self.event))
        self.event["recorded_at"] = "2026-11-09T23:59:59Z"
        self.assertTrue(validate_event(self.event))
        self.setUp()
        self.event["object_version_after"] = 1
        self.assertTrue(validate_event(self.event))

    def test_region_coordinate_bounds(self):
        self.assertEqual([], validate_region(self.region))
        self.region["bbox"]["x_max"] = 1.2
        self.assertTrue(validate_region(self.region))
        self.setUp()
        self.region["bbox"]["x_min"] = 0.5
        self.region["bbox"]["x_max"] = 0.4
        self.assertTrue(validate_region(self.region))

    def test_observation_region_identity(self):
        self.assertEqual([], validate_observation(self.observation))
        self.observation["regions"].append(copy.deepcopy(self.observation["regions"][0]))
        self.assertTrue(validate_observation(self.observation))

    def test_observation_source_and_time_rules(self):
        self.assertEqual([], validate_observation(self.observation_manual))
        invalid = read_json(
            ROOT / "examples/home/invalid/observation-visual-without-asset.json"
        )
        self.assertTrue(validate_observation(invalid))
        self.observation["recorded_at"] = "2026-11-12T07:59:59Z"
        self.assertTrue(validate_observation(self.observation))
        self.setUp()
        self.observation["position_3d"] = {"x": 1.2, "y": 0.8, "z": 0.6}
        self.assertTrue(validate_observation(self.observation))
        self.setUp()
        self.observation["source"] = "RECEIPT"
        self.observation["observation_kind"] = "MANUAL"
        self.observation["observation_type"] = "MANUALLY_CONFIRMED"
        self.observation.pop("asset_id")
        self.observation.pop("regions")
        self.observation.pop("detector")
        self.assertEqual([], validate_observation(self.observation))
        self.setUp()
        self.observation["source"] = "ROBOT_CAMERA"
        self.observation["observation_kind"] = "VISUAL"
        self.observation["device"] = {"device_id": "robot-001"}
        self.assertEqual([], validate_observation(self.observation))
        self.observation.pop("device")
        self.assertTrue(validate_observation(self.observation))

    def test_new_validator_cli_kinds(self):
        for kind, path in [
            ("memory", "examples/home/memory-record.json"),
            ("event", "examples/home/event-audit.json"),
            ("evidence", "examples/core/evidence-record.json"),
            ("asset", "examples/core/asset.json"),
            ("region", "examples/core/region.json"),
            ("embedding", "examples/core/embedding-reference.json"),
            ("observation", "examples/home/observation.json"),
            ("observation", "examples/home/observation-manual.json"),
            ("query-request", "examples/home/query-request.json"),
            ("query-result", "examples/home/query-result.json"),
            ("agent-connection", "examples/agent/connection.json"),
            ("agent-grant", "examples/agent/grant.json"),
            ("tool-descriptor", "examples/agent/tool-descriptor.json"),
            ("tool-result", "examples/agent/tool-result.json"),
            ("provider-capability", "examples/agent/provider-capability.json"),
            ("skill-manifest", "examples/agent/skill-manifest.json"),
            ("reminder", "examples/home/reminder.json"),
            ("sync-conflict", "examples/core/sync-conflict.json"),
            ("embedding", "examples/core/embedding-text.json"),
            ("embedding-read-scope", "examples/core/embedding-read-scope.json"),
            ("fallback-admission", "examples/agent/fallback-admission.json"),
            ("time-context", "examples/agent/time-context.json"),
            ("asset-deletion-task", "examples/core/asset-deletion-task.json"),
            ("inventory-read-scope", "examples/home/inventory-read-scope.json"),
            ("approval-record", "examples/core/approval-record.json"),
            ("embedding-index-task", "examples/core/embedding-index-task.json"),
        ]:
            with self.subTest(kind=kind):
                result = subprocess.run(
                    [sys.executable, str(ROOT / "tools/validator/validate.py"), "--kind", kind, str(ROOT / path)],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(0, result.returncode, result.stdout + result.stderr)
                self.assertIn("PASS", result.stdout)

        approval_binding = subprocess.run(
            [
                sys.executable,
                str(ROOT / "tools/validator/validate.py"),
                "--kind",
                "approval-binding",
                "--approval-payload",
                str(ROOT / "examples/core/approval-payload.json"),
                "--approval-context",
                str(ROOT / "examples/core/approval-context.json"),
                str(ROOT / "examples/core/approval-record.json"),
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, approval_binding.returncode, approval_binding.stdout + approval_binding.stderr)

        legacy = subprocess.run(
            [
                sys.executable,
                str(ROOT / "tools/validator/validate.py"),
                "--kind",
                "bundle",
                "--core-version",
                "0.2.0",
                str(ROOT / "examples/home/household-0.2.0.json"),
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, legacy.returncode, legacy.stdout + legacy.stderr)


if __name__ == "__main__":
    unittest.main()
