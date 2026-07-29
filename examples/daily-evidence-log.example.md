# Applied AI capability evidence daily — 2026-01-15

> Synthetic example. All data and results are fictional.

## New capability evidence

- Capability claim: Can design and validate an LLM classification workflow against a non-AI baseline.
  - Evidence: 100 labeled examples, rules baseline, per-class metrics, error taxonomy, and human escalation.
  - Strength: `verified`
  - Relevance: `core`

## Reusable method

- Method: Baseline-first contextual evaluation.
  - Suitable context: Small domain classification workflows.
  - Decision or QA: Freeze the test set, compare macro-F1, inspect every high-risk error, and escalate uncertainty.
  - Boundary: Does not establish production reliability or business impact.

## Application-ready material

- Resume bullet: Built a reproducible ticket-routing evaluation using a rules baseline, 100 labeled examples, per-class metrics, error analysis, and confidence-based human escalation.
- SOP or interview story: Turned a vague automation request into a measurable workflow and defined which cases should remain human decisions.
- GitHub or portfolio action: Publish the synthetic evaluation set, harness, model card, and error taxonomy.

## Evidence gap and next proof action

- Most important gap: No production-like latency, cost, drift, or reviewer-agreement evidence.
- Next proof action: Run a monitored pilot with versioned inputs, outputs, outcomes, and rollback criteria.
- Completion criteria: Pilot report with latency, cost, error slices, reviewer agreement, drift observations, and failure handling.
