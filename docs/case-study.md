# Case Study: Evidence-Based AI Answer Audit

**Project:** Evidence-Based AI Answer Audit  
**Project type:** Independent portfolio implementation  
**Focus:** Claim-level verification, source traceability, evidence gaps and review decisions

## 1. Problem

An AI-generated answer can contain several factual claims, and each claim may need a different source check. A general impression that an answer "looks right" is not enough for a defensible review. Reviewers need to identify individual claims, record the evidence examined and distinguish a contradiction from a lack of evidence or an unfinished check.

## 2. Objective

This project provides a structured record for human-led audits of factual claims. It helps a reviewer capture the question, model claim, expected answer or current reference position, source title, URL and type, evidence excerpt, review verdict and reasoned notes.

The Python tool validates the audit file, counts verdicts and flags missing evidence fields. It does not search for sources or decide whether a source is trustworthy.

## 3. Research methodology

1. **Decompose the answer:** Separate a multi-part response into individual claims that can be checked independently.
2. **Prioritise authoritative evidence:** Look for primary material first, such as official records, original research, government datasets or the institution responsible for the information.
3. **Assess source context:** Check who published the material, when it was published or updated, what period and population it covers, and whether it directly addresses the claim.
4. **Capture the evidence:** Record the source title, direct URL, source type and a concise excerpt or data point. Preserve enough context to avoid quoting a passage misleadingly.
5. **Cross-check where needed:** Seek independent corroboration for contested or high-impact claims. Record conflicting evidence rather than hiding it.
6. **Assign a transparent verdict:**
   - `Supported`: evidence directly supports the claim.
   - `Contradicted`: reliable evidence conflicts with the claim.
   - `Insufficient Evidence`: available evidence does not settle the claim.
   - `Unverified`: the source review has not been completed.
7. **Document uncertainty:** Explain the decision, limitations and next research step in reviewer notes.
8. **Audit completeness:** Run the tool to count outcomes and identify records with missing evidence fields.

The methodology is human-led. The software supports documentation and quality control; it does not automate web research or source credibility assessment.

## 4. Demonstration results

The repository contains **four fictional demonstration records**, one for each verdict. The current sample produces the following summary:

| Measure | Sample result |
|---|---:|
| Claims in sample | 4 |
| Supported | 1 |
| Contradicted | 1 |
| Insufficient Evidence | 1 |
| Unverified | 1 |
| Records with all evidence fields populated | 2 |
| Records with evidence-field gaps | 2 |

![Synthetic demonstration results for the claim audit CSV](images/evidence-audit-results.svg)

**Important interpretation:** "All evidence fields populated" only means that the source title, URL, source type and excerpt fields contain text. It does not mean the source is real, authoritative or independently verified. The included records are fictional, and the example.org URLs are placeholders.

## 5. What the sample demonstrates

- A claim can be recorded as Supported or Contradicted when the fictional demonstration record contains a corresponding evidence excerpt.
- A claim can remain at Insufficient Evidence when no evidence has been supplied.
- A claim can remain Unverified when the review has not been completed.
- The report identifies the two records with missing evidence fields so a reviewer can see where additional work is required.

These are workflow examples, not findings about real organisations, people or events.

## 6. Implementation

- **Input:** CSV records with claim, source, evidence, verdict and reviewer-note fields.
- **Validation:** Required-column checks, required case details and supported-verdict checks.
- **Audit summary:** Verdict counts, number of records with complete evidence fields and a list of evidence gaps.
- **Output:** JSON report saved to a selected path.
- **Quality checks:** Unit tests for loading the demonstration records, counting verdicts and identifying evidence gaps.
- **Automation:** A GitHub Actions workflow runs the unit tests on pushes and pull requests.

## 7. Reproduce the demonstration

From the repository root:

```bash
python -m src.answer_audit.cli data/sample_claim_audit.csv --report reports/sample_audit.json
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## 8. Limitations

- The records are fictional and the source URLs are placeholders.
- The tool does not browse the web, retrieve documents or verify source credibility.
- A populated evidence field is not proof that the evidence is reliable.
- The verdict is supplied by a human reviewer; the script validates and summarises the supplied data.
- The demonstration is too small to support general conclusions about model accuracy.

## 9. Potential next improvements

- Add source publication date, author or issuing institution fields.
- Support multiple sources for one claim and record corroboration.
- Add reviewer confidence and a second-review workflow.
- Add claim-level links back to the exact answer passage being audited.
- Export a more detailed report of contradictions and unresolved research questions.

## Portfolio transparency

This is an independent portfolio demonstration of a structured evidence-review workflow. Its fictional sample records and placeholder sources must not be presented as completed real-world research.
