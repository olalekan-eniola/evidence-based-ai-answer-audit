import csv
import json
from pathlib import Path

VALID_VERDICTS = {"supported", "contradicted", "insufficient evidence", "unverified"}
REQUIRED_COLUMNS = {"case_id", "question", "model_claim", "expected_answer", "source_title", "source_url", "source_type", "evidence_excerpt", "verdict", "reviewer_notes"}


def load_audit_records(csv_path):
    path = Path(csv_path)
    if not path.is_file():
        raise FileNotFoundError(f"Audit file not found: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing required CSV columns: " + ", ".join(sorted(missing)))
        records = []
        for line_number, raw in enumerate(reader, start=2):
            row = {key: (value or "").strip() for key, value in raw.items()}
            verdict = row["verdict"].lower()
            if verdict not in VALID_VERDICTS:
                raise ValueError(f"Invalid verdict on CSV line {line_number}: {row['verdict']!r}.")
            if not row["case_id"] or not row["question"] or not row["model_claim"]:
                raise ValueError(f"Case ID, question and model claim are required on line {line_number}.")
            row["verdict"] = verdict
            records.append(row)
    if not records:
        raise ValueError("The audit CSV contains no records.")
    return records


def build_audit_report(records):
    counts = {verdict: 0 for verdict in VALID_VERDICTS}
    evidence_gaps = []
    for row in records:
        verdict = row["verdict"].strip().lower()
        if verdict not in VALID_VERDICTS:
            raise ValueError(f"Unsupported verdict: {row['verdict']!r}")
        counts[verdict] += 1
        missing_evidence = [field for field in ("source_title", "source_url", "source_type", "evidence_excerpt") if not row.get(field, "").strip()]
        if missing_evidence:
            evidence_gaps.append({"case_id": row["case_id"], "missing_fields": missing_evidence})
    total = len(records)
    return {
        "total_claims_reviewed": total,
        "verdict_counts": counts,
        "records_with_complete_evidence_fields": total - len(evidence_gaps),
        "records_with_evidence_gaps": len(evidence_gaps),
        "evidence_gaps": evidence_gaps,
    }


def write_json_report(report, output_path):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return path
