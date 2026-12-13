"""Package invariants and optional Draft 2020-12 checks. No image verdicts."""
import json
import re
import unittest
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:
    Draft202012Validator = None

ROOT = Path(__file__).resolve().parents[1]
ENTRY = "seasonal-landscape-design"
FOLDER = ROOT / "entries" / ENTRY
CONTRACT = "assets/design-contract.schema.json"
SCHEMA = json.loads((FOLDER / CONTRACT).read_text(encoding="utf-8"))


class LandscapePackage(unittest.TestCase):
    def test_case_inventory_and_progressive_loading(self):
        manifest = json.loads((ROOT / f"exports/entries/{ENTRY}.json").read_text(encoding="utf-8"))
        cases = (FOLDER / "evals/cases.md").read_text(encoding="utf-8")
        self.assertEqual(manifest["cases"], [f"E{i:02}" for i in range(1, 19)])
        self.assertEqual(re.findall(r"^\| (E\d+) ", cases, re.M), manifest["cases"])
        for path in (CONTRACT, "references/goat-year-case.md", "evals/cases.md"):
            self.assertIn(path, manifest["resources"])
            self.assertNotIn(path, manifest["required"])

    def test_axis_is_opt_in(self):
        optional = SCHEMA["properties"]["constraints"]["properties"]["optional"]
        axis = optional["properties"]["central_axis_clear"]
        self.assertEqual(axis["default"], {"enabled": False})
        self.assertNotIn("central_axis_clear", optional.get("required", []))
        switch = SCHEMA["$defs"][axis["$ref"].split("/")[-1]]
        self.assertEqual(set(switch["then"]["required"]), {"source", "evidence", "scope"})


@unittest.skipUnless(Draft202012Validator, "optional development dependency: jsonschema")
class LandscapeSchema(unittest.TestCase):
    def setUp(self):
        Draft202012Validator.check_schema(SCHEMA)
        self.validator = Draft202012Validator(SCHEMA)
        self.data = {
            "scheme_id": "harvest", "revision": 1, "retry_budget": 0,
            "site_baseline": {"id": "plaza", "version": "1", "view": "front", "inferred_regions": []},
            "approved_references": [], "composition": "central planting island",
            "elements": {"P1": {"quantity": 1, "form": "oval", "material": "living foliage",
                                "position": "centre", "role": "focal point"}},
            "planting": {"roles": {"mass": "P1"}, "grouping": "sweep",
                         "palette": "green", "layers": "low rim"},
            "editable_regions": {"Z1": "central paving"},
            "protected_regions": {"Z2": "facade"},
            "constraints": {"hard": [], "soft": [], "optional": {}, "unknown": ["routes"]},
            "negative_constraints": ["no signage"], "assumptions": [],
            "acceptance_criteria": {"C1": {"target": "P1", "method": "count", "expected": "one oval"}}
        }

    def test_axis_requires_evidence_only_when_enabled(self):
        self.validator.validate(self.data)
        switch = self.data["constraints"]["optional"]["central_axis_clear"] = {"enabled": False}
        self.validator.validate(self.data)
        switch.update(enabled=True, source="brief", evidence="section 2", scope="centre")
        # Valid syntax can describe a conflict. Review must still reject the occupied axis.
        self.validator.validate(self.data)
        for key in ("source", "evidence", "scope"):
            value = switch.pop(key)
            self.assertFalse(self.validator.is_valid(self.data), key)
            switch[key] = value

    def test_invalid_locks(self):
        for target, key, value in [
            (self.data, "retry_budget", -1),
            (self.data, "acceptance_criteria", {}),
            (self.data, "protected_regions", {}),
            (self.data["elements"]["P1"], "quantity", 0),
            (self.data["elements"]["P1"], "material", "  "),
        ]:
            with self.subTest(key=key):
                previous = target[key]
                target[key] = value
                self.assertFalse(self.validator.is_valid(self.data))
                target[key] = previous
