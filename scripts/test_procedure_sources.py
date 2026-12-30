"""Small validation regression suite for procedure sources, no network."""
import copy
import unittest
from pathlib import Path
import yaml
from validate_procedure_sources import validate

ROOT = Path(__file__).resolve().parents[1]

class ProcedureSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = yaml.safe_load((ROOT/"data/procedure_sources/PROC.yaml").read_text(encoding="utf-8"))
        cls.sources = yaml.safe_load((ROOT/"data/sources/sources.yaml").read_text(encoding="utf-8"))
        cls.registered = next(x for x in cls.records if x["publication_info"]["status"] == "registered")

    def test_current_records(self):
        self.assertEqual(validate(self.records, self.sources), [])

    def test_block_noncommercial(self):
        rec = copy.deepcopy(self.registered); rec["license"]["license"] = "CC BY-NC 4.0"
        self.assertTrue(validate([rec], self.sources))

    def test_block_mismatched_license_link(self):
        rec = copy.deepcopy(self.registered); rec["license"]["license_url"] = "https://creativecommons.org/licenses/by-nc/4.0/"
        self.assertTrue(validate([rec], self.sources))

    def test_four_digit_ps_id(self):
        rec = copy.deepcopy(self.registered)
        rec["id"] = "PS-9999"
        self.assertEqual(validate([rec], self.sources), [])

    def test_block_alias_reuse(self):
        rec = copy.deepcopy(self.registered)
        rec["alias_ids"] = [rec["id"]]
        self.assertTrue(any("duplicate PS ID" in e for e in validate([rec], self.sources)))

    def test_block_observed_link_conflict(self):
        rec = copy.deepcopy(self.registered)
        rec["license"]["link_check"]["status"] = "matched"
        rec["license"]["link_check"]["observed_url"] = "https://creativecommons.org/licenses/by-nc/4.0/"
        self.assertTrue(any("observed license link mismatch" in e for e in validate([rec], self.sources)))

    def test_block_unverified_third_party(self):
        rec = copy.deepcopy(self.registered); rec["license"]["third_party_material"] = "not_checked"
        self.assertTrue(validate([rec], self.sources))

    def test_block_missing_source(self):
        rec = copy.deepcopy(self.registered); rec["src_id"] = "SRC-000"
        self.assertTrue(validate([rec], self.sources))

    def test_block_duplicate(self):
        self.assertTrue(validate([self.registered, self.registered], self.sources))

    def test_block_missing_review(self):
        rec = copy.deepcopy(self.registered); rec["publication_info"]["reviewed_by"] = None
        self.assertTrue(validate([rec], self.sources))

    def test_block_partial(self):
        rec = copy.deepcopy(self.registered); rec["step_completeness"] = "partial"
        self.assertTrue(validate([rec], self.sources))

if __name__ == "__main__":
    unittest.main()
