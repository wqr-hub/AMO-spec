import re
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from tools.validator.validate import (ROOT, read_json, validate_action,
                                      validate_bundle, validate_event,
                                      validate_memory, validate_object,
                                      validate_observation, validate_query_result,
                                      validate_result)


class RepositoryStructureTests(unittest.TestCase):
    def test_recommended_structure_exists(self):
        expected = [
            "README.md",
            "LICENSE",
            "COMMERCIAL.md",
            "TRADEMARK.md",
            "LICENSES/Apache-2.0.txt",
            "LICENSES/CC-BY-4.0.txt",
            "CONTRIBUTING.md",
            "GOVERNANCE.md",
            "ROADMAP.md",
            "CHANGELOG.md",
            "SECURITY.md",
            "CODE_OF_CONDUCT.md",
            "specification/AMO-Core.md",
            "specification/implementation-baseline.md",
            "specification/AMO-Domain-Extension.md",
            "specification/AMO-Agent.md",
            "specification/AMO-Package.md",
            "specification/AMO-Security.md",
            "specification/AMO-Synchronization.md",
            "specification/AMO-Records.md",
            "schemas/core",
            "schemas/agent",
            "schemas/core/sync-conflict.schema.json",
            "schemas/core/embedding-read-scope.schema.json",
            "schemas/core/embedding-index-task.schema.json",
            "schemas/core/asset-deletion-task.schema.json",
            "schemas/core/approval-record.schema.json",
            "schemas/core/approval-context.schema.json",
            "schemas/agent/fallback-admission.schema.json",
            "schemas/agent/time-context.schema.json",
            "schemas/README.md",
            "registries/object-types",
            "registries/relation-types",
            "registries/capabilities",
            "registries/evidence-types",
            "registries/event-types",
            "registries/extensions",
            "extensions/home/extension.json",
            "extensions/home/profiles/README.md",
            "extensions/home/profiles/memory-profile.md",
            "extensions/home/profiles/query-profile.md",
            "extensions/home/profiles/observation-profile.md",
            "extensions/home/profiles/reminder-profile.md",
            "schemas/extensions/home/reminder.schema.json",
            "schemas/extensions/home/inventory-read-scope.schema.json",
            "extensions/README.md",
            "examples/core",
            "examples/home",
            "examples/agent",
            "sdk/README.md",
            "tools/validator",
            "tests/conformance",
            "tests/interoperability",
            "proposals/RFC-0001-object-identity.md",
            "proposals/RFC-0007-security-trust.md",
            "proposals/RFC-0008-home-0.2-profiles.md",
            ".github/workflows/validate.yml",
            ".github/ISSUE_TEMPLATE/interoperability.yml",
            ".github/DISCUSSION_TEMPLATE/general.yml",
            ".github/DISCUSSION_TEMPLATE/q-a.yml",
            ".github/DISCUSSION_TEMPLATE/ideas.yml",
            ".github/DISCUSSION_TEMPLATE/show-and-tell.yml",
            "tools/check_public_repo.py",
        ]
        for relative in expected:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).exists(), relative)

    def test_canonical_spec_only(self):
        canonical = (ROOT / "specification/AMO-Core.md").read_text(encoding="utf-8")
        self.assertIn("# AMO Core Specification V0.2.1", canonical)
        self.assertGreater(len(canonical), 35_000)
        self.assertIn("# 23. Proposed GitHub Repository Structure", canonical)
        self.assertIn("# 28. Conclusion", canonical)
        self.assertFalse((ROOT / "AMO-Core-Specification-V0.2.0.zh-CN.md").exists())

    def test_core_021_version_alignment(self):
        object_schema = read_json(ROOT / "schemas/core/object.schema.json")
        self.assertEqual(["0.2.0", "0.2.1"], object_schema["properties"]["amo_version"]["enum"])
        example_versions = set()
        for path in (
            ROOT / "examples/core/object.json",
            ROOT / "examples/home/household.json",
            ROOT / "examples/home/same-name-spaces.json",
        ):
            value = read_json(path)
            objects = value if isinstance(value, list) else [value]
            example_versions.update(item["amo_version"] for item in objects)
        self.assertEqual({"0.2.1"}, example_versions)
        manifest = read_json(ROOT / "extensions/home/extension.json")
        self.assertIn("0.2.1", manifest["tested_core_versions"])
        for path in (ROOT / "registries").glob("*/registry.json"):
            self.assertEqual("0.2.1", read_json(path)["version"])
        records = (ROOT / "specification/AMO-Records.md").read_text(encoding="utf-8")
        self.assertIn("- Applicable Core: 0.2.1", records)
        baseline = (ROOT / "specification/implementation-baseline.md").read_text(encoding="utf-8")
        self.assertIn("current release baseline is Core `0.2.1`", baseline)
        self.assertIn("read compatibility", baseline)
        rfc = (ROOT / "proposals/RFC-0008-home-0.2-profiles.md").read_text(encoding="utf-8")
        self.assertIn("Core interoperability baseline is `0.2.1`", rfc)
        self.assertIn("Profile target version is `amo.home 0.2.0`", rfc)

    def test_all_json_files_are_strict_json(self):
        for path in ROOT.rglob("*.json"):
            if any(part in {".git", ".obsidian", ".venv", "internal", ".agents"} for part in path.parts):
                continue
            with self.subTest(path=path.relative_to(ROOT)):
                read_json(path)

    def test_registry_schema_and_entries(self):
        schema = read_json(ROOT / "registries/registry.schema.json")
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema)
        registry_paths = list((ROOT / "registries").glob("*/registry.json"))
        self.assertEqual(6, len(registry_paths))
        for path in registry_paths:
            with self.subTest(registry=path.parent.name):
                document = read_json(path)
                self.assertEqual([], [error.message for error in validator.iter_errors(document)])
                self.assertEqual(path.parent.name, document["registry"])
                ids = [entry["id"] for entry in document["entries"]]
                self.assertEqual(len(ids), len(set(ids)))
                for entry in document["entries"]:
                    target = ROOT / entry["spec"].split("#", 1)[0]
                    self.assertTrue(target.exists(), entry["spec"])
                    if "manifest" in entry:
                        self.assertTrue((ROOT / entry["manifest"]).exists(), entry["manifest"])

    def test_home_manifest_is_registered(self):
        manifest = read_json(ROOT / "extensions/home/extension.json")
        registry = read_json(ROOT / "registries/extensions/registry.json")
        entries = {entry["id"]: entry for entry in registry["entries"]}
        entry = entries[manifest["extension_id"]]
        self.assertEqual(manifest["version"], entry["version"])
        self.assertEqual("extensions/home/README.md", entry["spec"])
        self.assertEqual("extensions/home/extension.json", entry["manifest"])
        for object_type in manifest["object_types"]:
            with self.subTest(object_type=object_type):
                object_registry = read_json(ROOT / "registries/object-types/registry.json")
                self.assertIn(object_type, {item["id"] for item in object_registry["entries"]})

    def test_home_profiles_do_not_change_published_version(self):
        manifest = read_json(ROOT / "extensions/home/extension.json")
        self.assertEqual("0.1.0", manifest["version"])
        profiles = (ROOT / "extensions/home/profiles/README.md").read_text(encoding="utf-8")
        rfc = (ROOT / "proposals/RFC-0008-home-0.2-profiles.md").read_text(encoding="utf-8")
        self.assertIn("- Status: Draft", profiles)
        self.assertIn("- Status: Draft", rfc)
        self.assertIn("0.2.0", profiles)

    def test_home_reference_implementation_is_documented(self):
        home = (ROOT / "extensions/home/README.md").read_text(encoding="utf-8")
        self.assertIn("Reference Implementation Example: Homiuno", home)
        self.assertIn("**Homiuno** is a production-oriented reference implementation candidate", home)
        self.assertNotIn("`home-ai`", home)
        self.assertIn("not a certified implementation", home)
        self.assertIn("amo.home:ADJUST_INVENTORY", home)

    def test_public_feedback_templates_and_links(self):
        for name in ("general.yml", "q-a.yml", "ideas.yml", "show-and-tell.yml"):
            template = (ROOT / ".github/DISCUSSION_TEMPLATE" / name).read_text(
                encoding="utf-8"
            )
            self.assertIn("body:", template)
            self.assertIn("type: textarea", template)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("github.com/wqr-hub/AMO-spec/discussions", readme)
        self.assertIn("github.com/wqr-hub/AMO-spec/issues/new/choose", readme)
        security = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
        self.assertIn("private vulnerability reporting", security.lower())

    def test_placeholder_directories_removed(self):
        removed = [
            "schemas/package",
            "sdk/python",
            "sdk/typescript",
            "sdk/dart",
            "tools/converter",
            "tools/inspector",
            "tests/fixtures",
            "tests/security",
            "extensions/vehicle",
            "extensions/industrial",
            "extensions/enterprise",
            "migration",
        ]
        for relative in removed:
            with self.subTest(path=relative):
                self.assertFalse((ROOT / relative).exists(), relative)

    def test_commercial_model_preserves_open_core(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        commercial = (ROOT / "COMMERCIAL.md").read_text(encoding="utf-8")
        trademark = (ROOT / "TRADEMARK.md").read_text(encoding="utf-8")
        self.assertIn("does not restrict", license_text)
        self.assertIn("commercial products", license_text)
        self.assertIn("Certification is not equivalent to purchase", commercial)
        self.assertIn("Payment cannot buy a passing result", commercial)
        self.assertIn("do not grant rights to use the AMO name", trademark)

    def test_valid_and_invalid_examples(self):
        self.assertEqual([], validate_object(read_json(ROOT / "examples/core/object.json")))
        self.assertEqual([], validate_action(read_json(ROOT / "examples/agent/action-request.json")))
        self.assertEqual([], validate_bundle(read_json(ROOT / "examples/home/household.json")))
        self.assertTrue(validate_object(read_json(ROOT / "examples/core/invalid/missing-policy.json")))
        self.assertTrue(validate_bundle(read_json(ROOT / "examples/home/invalid/missing-family.json")))
        self.assertEqual([], validate_memory(read_json(ROOT / "examples/home/memory-record.json")))
        self.assertEqual([], validate_event(read_json(ROOT / "examples/home/event-audit.json")))
        self.assertEqual([], validate_observation(read_json(ROOT / "examples/home/observation.json")))
        self.assertEqual([], validate_query_result(read_json(ROOT / "examples/home/query-result.json")))
        self.assertTrue(validate_memory(read_json(ROOT / "examples/home/invalid/memory-using-storage.json")))
        self.assertTrue(validate_query_result(read_json(ROOT / "examples/home/invalid/partial-not-found.json")))

    def test_current_markdown_links_resolve(self):
        link_pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
        for path in ROOT.rglob("*.md"):
            if path.name.startswith("._") or any(part in {".git", ".obsidian", ".venv", "internal", ".agents"} for part in path.parts):
                continue
            for target in link_pattern.findall(path.read_text(encoding="utf-8")):
                if "://" in target or target.startswith(("#", "/")):
                    continue
                destination = (path.parent / target.split("#", 1)[0]).resolve()
                with self.subTest(document=path.relative_to(ROOT), target=target):
                    self.assertTrue(destination.exists(), destination)

    def test_old_validator_entry_point_still_imports(self):
        import tools.validate

        self.assertTrue(callable(tools.validate.main))

    def test_internal_planning_is_gitignored(self):
        ignored = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        self.assertIn("/internal/", ignored)
        self.assertIn("/.agents/", ignored)

    def test_readme_links_stay_in_public_structure(self):
        allowed_top_level = {
            ".agents", ".github", "LICENSES", "examples", "extensions",
            "proposals", "registries", "schemas", "sdk", "specification",
            "tests", "tools",
        }
        allowed_root_files = {
            "README.md", "LICENSE", "TRADEMARK.md", "COMMERCIAL.md",
            "CONTRIBUTING.md", "GOVERNANCE.md", "ROADMAP.md", "CHANGELOG.md",
            "SECURITY.md", "CODE_OF_CONDUCT.md", "requirements-dev.txt",
        }
        targets = re.findall(r"\[[^\]]*\]\(([^)#]+)", (ROOT / "README.md").read_text(encoding="utf-8"))
        for target in targets:
            if "://" in target:
                continue
            top_level = Path(target).parts[0]
            with self.subTest(target=target):
                self.assertIn(top_level, allowed_top_level | allowed_root_files)

    def test_public_markdown_has_no_local_absolute_paths(self):
        for path in ROOT.rglob("*.md"):
            if path.name.startswith("._") or any(part in {".git", ".obsidian", ".venv", "internal", ".agents"} for part in path.parts):
                continue
            text = path.read_text(encoding="utf-8")
            with self.subTest(document=path.relative_to(ROOT)):
                self.assertNotIn("/Users/", text)
                self.assertNotIn("/Volumes/", text)

    def test_only_readme_contains_chinese(self):
        chinese = re.compile(r"[\u3400-\u9fff]")
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.name.startswith("._"):
                continue
            if any(part in {".git", ".obsidian", ".venv", "internal", ".agents"} for part in path.parts):
                continue
            if path == ROOT / "README.md":
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            with self.subTest(document=path.relative_to(ROOT)):
                self.assertIsNone(chinese.search(text))

    def test_readme_has_three_language_versions(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("## English", readme)
        self.assertIn("## \u7b80\u4f53\u4e2d\u6587", readme)
        self.assertIn("## \u7e41\u9ad4\u4e2d\u6587", readme)


if __name__ == "__main__":
    unittest.main()
