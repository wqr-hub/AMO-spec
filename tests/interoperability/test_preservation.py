import copy
import json
import unittest

from tools.validator.validate import (ROOT, read_json, validate_bundle,
                                      validate_memory)


class PreservationTests(unittest.TestCase):
    def test_unknown_memory_fields_roundtrip(self):
        memory = read_json(ROOT / "examples/home/memory-record.json")
        memory["future_root"] = {"position": "root", "value": [1, 2]}
        memory["extensions"]["amo.home"]["future_nested"] = {"keep": True}
        original = copy.deepcopy(memory)
        self.assertEqual([], validate_memory(memory))
        self.assertEqual(original, memory)
        self.assertEqual(original, json.loads(json.dumps(memory, ensure_ascii=False)))

    def test_external_relation_id_is_not_rewritten(self):
        bundle = read_json(ROOT / "examples/home/household.json")
        bundle[-1]["relations"][1]["relation_id"] = "vendor:relation:item-fridge"
        original = copy.deepcopy(bundle)
        self.assertEqual([], validate_bundle(bundle))
        self.assertEqual(original, bundle)
        self.assertEqual(original, json.loads(json.dumps(bundle, ensure_ascii=False)))

    def test_same_name_spaces_keep_distinct_identity(self):
        bundle = read_json(ROOT / "examples/home/same-name-spaces.json")
        self.assertEqual([], validate_bundle(bundle))
        roundtrip = json.loads(json.dumps(bundle, ensure_ascii=False))
        spaces = [item for item in roundtrip if item["object_type"] == "amo.home:SPACE"]
        self.assertEqual(2, len(spaces))
        self.assertEqual({spaces[0]["identity"]["name"], spaces[1]["identity"]["name"]}, {"Storage"})
        self.assertEqual(2, len({space["object_id"] for space in spaces}))


if __name__ == "__main__":
    unittest.main()
