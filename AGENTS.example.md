# Applied AI Evidence Rules

The purpose of this workspace is to preserve reusable experience and create auditable evidence for Applied AI graduate applications and related roles.

## Closeout triggers

Closeout has two valid triggers:

1. **Immediate closeout** when the user gives an unambiguous command such as
   `结束`, `归档`, `收口`, `end`, `archive`, or `close out`.
2. **Scheduled daily closeout** immediately before the evidence daily is
   generated.

The scheduled closeout examines tasks changed since its last successful cursor.
It closes a task only when the requested deliverable exists, proportionate
validation is complete, and no unresolved blocker, approval, or revision remains.

Route incomplete or currently running tasks to `active` without archiving them.
Route a completed task with an uncertain destination to
`pending-classification`. A final answer, idle state, tool completion, or file
appearance is supporting context, not sufficient proof of completion by itself.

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

Record every scheduled decision in `.applied-ai-evidence/closeout-ledger.csv`.
Use a stable task key and artifact fingerprint so a successful, unchanged task
is never archived twice. Advance the daily cursor only after archival, evidence
updates, ledger updates, and the daily file all succeed.

## Applied AI claim boundary

Using an AI assistant does not by itself prove Applied AI capability.

A project without a model, data pipeline, inference, retrieval, AI-system decision, or AI evaluation cannot be labeled as core Applied AI evidence. It may still be valuable supporting evidence for software engineering, product judgment, research, or communication.

## Daily evidence digest

Daily automation first runs scheduled closeout and then summarizes evidence
entries created or updated by either closeout trigger.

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
