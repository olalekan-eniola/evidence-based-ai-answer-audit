# Evidence-Based AI Answer Audit

A practical research-review toolkit for documenting whether factual claims in AI-generated answers are supported by traceable evidence.

## Project purpose

The project models a human-led verification workflow: break an answer into factual claims, identify the evidence needed, record source details, assign a review outcome and flag gaps that need further research. It is designed as a portfolio demonstration of structured fact-checking and source-audit practice.

**Scope note:** The included records are fictional examples for demonstrating the workflow. They are not completed investigations, real source checks or official benchmark tasks. The toolkit does not browse the web or certify that a URL is credible; the reviewer must inspect each source.

## Case study and sample results

![Synthetic demonstration results for the claim audit CSV](docs/images/evidence-audit-results.svg)

Read the [full case study](docs/case-study.md) for the claim-verification methodology, verdict definitions, evidence-gap analysis, implementation details and limitations.

## What it does

- Stores question, model claim, expected answer and source metadata in a CSV.
- Supports `Supported`, `Contradicted`, `Insufficient Evidence` and `Unverified` outcomes.
- Flags records that lack a source URL, source title or evidence excerpt.
- Summarises review outcomes and evidence completeness.
- Exports a JSON audit report.

## Repository structure

```text
.
├── data/
│   └── sample_claim_audit.csv
├── docs/
│   ├── case-study.md
│   └── images/
│       └── evidence-audit-results.svg
├── templates/
│   └── claim_audit_template.csv
├── src/
│   └── answer_audit/
│       ├── __init__.py
│       ├── audit.py
│       └── cli.py
├── tests/
│   └── test_audit.py
└── pyproject.toml
```

## Requirements and setup

- Python 3.9 or newer
- No third-party packages required

```bash
pip install -e .
answer-audit data/sample_claim_audit.csv --report reports/sample_audit.json
```

Or run without installing:

```bash
python -m src.answer_audit.cli data/sample_claim_audit.csv --report reports/sample_audit.json
```

## CSV fields

| Field | Purpose |
|---|---|
| `case_id` | Unique review case |
| `question` | Original factual question |
| `model_claim` | Claim made by the model |
| `expected_answer` | Current expected answer or reference position |
| `source_title` | Title of the source reviewed |
| `source_url` | Direct URL to the source |
| `source_type` | Primary, official, academic, secondary or other |
| `evidence_excerpt` | Short passage or data point relevant to the claim |
| `verdict` | Supported, Contradicted, Insufficient Evidence or Unverified |
| `reviewer_notes` | Explanation, limitations and next research step |

## Suggested source-review procedure

1. Break the answer into independently checkable claims.
2. Search for primary sources first, such as official records, original research, government datasets or institutional publications.
3. Record the exact page URL and a concise evidence excerpt.
4. Check publication date, author or issuing institution, scope and whether the source directly supports the claim.
5. Seek a second independent source when the claim is contested or the first source is incomplete.
6. Record contradictions and unresolved gaps rather than forcing a conclusion.
7. Assign a verdict and explain the reasoning in reviewer notes.

## Verdict definitions

- **Supported:** The cited evidence directly supports the model claim.
- **Contradicted:** Reliable evidence conflicts with the model claim.
- **Insufficient Evidence:** The available evidence does not settle the claim.
- **Unverified:** The reviewer has not yet completed the source check.

## Limitations

- This is a documentation and quality-control tool, not an automated fact-checker.
- It does not crawl websites, assess source credibility automatically or generate reference answers.
- Example records are fictional and should not be presented as real research findings.
- A reviewer should never mark a claim Supported solely because a URL is present.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Portfolio transparency

This repository is an independent portfolio demonstration. Its fictional sample records and placeholder sources must not be presented as completed real-world research.
