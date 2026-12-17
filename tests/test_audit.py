import unittest
from pathlib import Path

from src.answer_audit.audit import build_audit_report, load_audit_records


class AuditTests(unittest.TestCase):
    def test_demo_records_load(self):
        path = Path(__file__).parents[1] / "data" / "sample_claim_audit.csv"
        records = load_audit_records(path)
        self.assertEqual(len(records), 4)

    def test_report_counts_verdicts_and_evidence_gaps(self):
        path = Path(__file__).parents[1] / "data" / "sample_claim_audit.csv"
        report = build_audit_report(load_audit_records(path))
        self.assertEqual(report["total_claims_reviewed"], 4)
        self.assertEqual(report["verdict_counts"]["supported"], 1)
        self.assertEqual(report["verdict_counts"]["contradicted"], 1)
        self.assertEqual(report["records_with_evidence_gaps"], 2)

    def test_report_does_not_call_placeholder_evidence_verified(self):
        path = Path(__file__).parents[1] / "data" / "sample_claim_audit.csv"
        report = build_audit_report(load_audit_records(path))
        self.assertEqual(report["records_with_complete_evidence_fields"], 2)


if __name__ == "__main__":
    unittest.main()
