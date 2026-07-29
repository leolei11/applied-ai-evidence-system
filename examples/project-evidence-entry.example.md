# Project capability evidence — Support Ticket Triage Assistant

> Synthetic example. All names, data, and results are fictional.

- Date: 2026-01-15
- Target: Applied AI master's / AI Engineer
- Relevance: `core`
- Strength: `verified`

## Capability claim

Can translate a domain-specific routing problem into a reproducible LLM evaluation with a rules baseline, labeled test set, error taxonomy, and human escalation policy.

## Problem and personal contribution

- Real problem: Route incoming support tickets to one of five specialist queues.
- My role: Defined the taxonomy, prepared the evaluation set, implemented the baseline and LLM workflow, reviewed errors, and documented limitations.
- I personally completed: Problem framing, label guide, evaluation harness, error analysis, and final review.
- AI or others completed: An LLM generated routing predictions; two fictional domain reviewers provided labels for the synthetic example.

## System and method

- Inputs and data: 100 de-identified, labeled support tickets across five queues.
- Method or system: Rules baseline, structured LLM output, confidence threshold, and human escalation.
- Key decisions: Macro-F1 was selected because queue sizes were imbalanced. Low-confidence predictions were escalated instead of guessed.
- Outputs: Reproducible evaluation script, labeled example set, error report, and model card.

## Evaluation and evidence

- Baseline or success criteria: Improve macro-F1 over the rules baseline without increasing high-risk misroutes.
- Tests, QA, or evaluation: Fixed 100-ticket test set; per-class metrics; manual review of every error.
- Scale and results: Synthetic example only—rules baseline macro-F1 `0.61`; LLM workflow macro-F1 `0.78`; 12 low-confidence tickets escalated.
- Artifact links: `examples/triage-eval/` in a hypothetical public repository.

## Reusable method

- Suitable contexts: Small classification workflows where labels and human review are available.
- Stable steps: Define taxonomy → label examples → build baseline → evaluate → classify errors → add escalation → rerun.
- QA: Frozen test set, per-class metrics, error review, and regression checks.
- Boundary: The example does not prove performance on multilingual tickets or production traffic.

## Responsible AI

- Privacy: Source text is de-identified.
- Security: The model receives ticket text only, not customer account data.
- Bias and limitations: Rare queues have fewer examples and wider uncertainty.
- Human review: Low-confidence and high-risk tickets are escalated.

## Application conversion

- Resume bullet: Built a reproducible ticket-routing evaluation using a rules baseline, 100 labeled examples, per-class metrics, error analysis, and confidence-based human escalation.
- SOP or interview story: Explain how an initially vague automation request became a measurable workflow with an explicit non-automation boundary.
- GitHub or portfolio action: Publish the evaluation harness, synthetic data, model card, and error taxonomy.

## Evidence gap

- This project cannot prove: Production latency, cost, drift behavior, or real customer impact.
- Next proof action: Run a time-bounded pilot with monitored production-like traffic.
- Completion criteria: Versioned logs, latency and cost metrics, reviewer agreement, drift checks, and rollback criteria.
