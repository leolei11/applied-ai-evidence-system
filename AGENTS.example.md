# Applied AI Evidence Rules

The purpose of this workspace is to preserve reusable experience and create auditable evidence for Applied AI graduate applications and related roles.

## Explicit closeout trigger

Do not archive a task merely because:

- the assistant returned a final answer;
- the task became idle;
- a tool call completed; or
- files appeared in an output directory.

Run closeout only when the user gives an unambiguous command such as:

- `结束`
- `归档`
- `收口`
- `end`
- `archive`
- `close out`

Questions, negations, quotations, and discussions containing those words do not trigger closeout.

## Closeout workflow

1. Confirm that the deliverable is complete and validated in proportion to risk.
2. Keep the original deliverable available.
3. Choose one route:
   - `archive`
   - `knowledge`
   - `active`
   - `temporary`
   - `pending-classification`
4. Archive completed artifacts into a stable semantic project. Do not delete the original task directory.
5. Record observable evidence only. Do not estimate accuracy, impact, adoption, or time saved.
6. Create or update one entry in `.applied-ai-evidence/entries/` using the project evidence template.
7. Update `.applied-ai-evidence/capability-matrix.csv`.
8. Mark:
   - strength: `verified`, `showable`, `claim-only`, or `gap`;
   - relevance: `core`, `supporting`, or `not-counted`.
9. Generate application-ready material only from verified facts:
   - one resume bullet;
   - one statement-of-purpose or interview angle;
   - one GitHub or portfolio action.
10. Report the archive path, evidence strength, relevance, and most important remaining gap.

## Applied AI claim boundary

Using an AI assistant does not by itself prove Applied AI capability.

A project without a model, data pipeline, inference, retrieval, AI-system decision, or AI evaluation cannot be labeled as core Applied AI evidence. It may still be valuable supporting evidence for software engineering, product judgment, research, or communication.

## Daily evidence digest

Daily automation may summarize only evidence entries created by explicit closeout.

Use exactly four sections:

1. New capability evidence
2. Reusable method
3. Application-ready material
4. Evidence gap and next proof action

If no evidence entry was created, say so directly. Do not fill the report with ordinary task status.

## Weekly evidence synthesis

Summarize:

- capability-matrix changes;
- strongest verified evidence;
- reusable methods;
- new resume, SOP, interview, GitHub, or portfolio material;
- the most consequential gap;
- one next proof action.

The weekly process does not archive tasks.

## Privacy

- Keep private source artifacts local.
- De-identify published narratives.
- Do not publish credentials, personal identifiers, customer names, account numbers, private paths, automation IDs, or raw sensitive data.
