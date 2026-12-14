import json
import tempfile
import unittest
from pathlib import Path

from core.audit import append_audit, verify_audit
from core.engine import review
from core.models import Proposal


class HashChainedAuditTests(unittest.TestCase):
    def make_result(self):
        return review(Proposal(title="Publish aggregate statistics", description="A limited research proposal.", affected_groups=["citizens"], rights_impact="Privacy and equality risks assessed.", evidence=["Public dataset documentation."]))

    def test_two_entries_form_a_valid_chain(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.jsonl"
            append_audit(self.make_result(), str(path))
            append_audit(self.make_result(), str(path))
            result = verify_audit(str(path))
            self.assertTrue(result["valid"])
            self.assertEqual(result["entries"], 2)

    def test_modified_record_is_detected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.jsonl"
            append_audit(self.make_result(), str(path))
            record = json.loads(path.read_text(encoding="utf-8"))
            record["status"] = "ALTERED"
            path.write_text(json.dumps(record) + "\\n", encoding="utf-8")
            result = verify_audit(str(path))
            self.assertFalse(result["valid"])
            self.assertIn("Hash mismatch", result["error"])

    def test_append_refuses_invalid_existing_chain(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.jsonl"
            path.write_text('{"not":"a valid chain"}\\n', encoding="utf-8")
            with self.assertRaises(ValueError):
                append_audit(self.make_result(), str(path))


if __name__ == "__main__":
    unittest.main()
