"""Guardrails for the initial constitutional-to-code traceability inventory."""
import json
import unittest
from pathlib import Path


class TraceabilityInventoryTests(unittest.TestCase):
    def test_inventory_is_explicitly_provisional_and_every_entry_has_a_gap(self):
        path = Path("governance/constitutional-code-traceability.json")
        payload = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(payload["schema_version"], "1.0")
        self.assertEqual(payload["status"], "initial_traceability_inventory_not_independent_verification")
        self.assertGreaterEqual(len(payload["entries"]), 5)
        identifiers = set()
        for entry in payload["entries"]:
            self.assertTrue(entry["id"])
            self.assertNotIn(entry["id"], identifiers)
            identifiers.add(entry["id"])
            self.assertTrue(entry["safeguard"])
            self.assertTrue(entry["gap"])
            self.assertIsInstance(entry["implementation"], list)
            self.assertIsInstance(entry["tests"], list)

    def test_unimplemented_controls_are_not_claimed_as_implemented(self):
        payload = json.loads(Path("governance/constitutional-code-traceability.json").read_text(encoding="utf-8"))
        by_id = {entry["id"]: entry for entry in payload["entries"]}
        self.assertEqual(by_id["HUMAN-REVIEW"]["implementation"], [])
        self.assertEqual(by_id["DEPLOYMENT-PARITY"]["implementation"], [])
        self.assertEqual(by_id["DEPLOYMENT-PARITY"]["tests"], [])


if __name__ == "__main__":
    unittest.main()
