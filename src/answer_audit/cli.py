import argparse
import json

from .audit import build_audit_report, load_audit_records, write_json_report


def main():
    parser = argparse.ArgumentParser(description="Summarise a human-led evidence audit of AI-generated factual claims.")
    parser.add_argument("csv_file", help="Path to the claim-audit CSV.")
    parser.add_argument("--report", help="Optional path for a JSON audit report.")
    args = parser.parse_args()
    records = load_audit_records(args.csv_file)
    report = build_audit_report(records)
    print(json.dumps(report, indent=2))
    if args.report:
        report_path = write_json_report(report, args.report)
        print(f"\nReport saved to: {report_path}")


if __name__ == "__main__":
    main()
