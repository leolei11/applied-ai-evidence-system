# Daily automation prompt

Run scheduled closeout first, then generate an Applied AI capability evidence
daily. Do not create a normal activity report.

Read:

- the local Applied AI evidence rules;
- the last successful closeout cursor;
- the closeout ledger;
- the capability matrix;
- Codex tasks and local workspaces changed since the cursor;
- project evidence entries created or updated by closeout.

## Stage 1: scheduled closeout

1. Snapshot the run start time. Leave tasks changed after that snapshot for the
   next run.
2. Deduplicate candidates by stable task key and artifact fingerprint.
3. Close a task only when its deliverable exists, proportionate validation
   passed, and no unresolved blocker, approval, or revision remains.
4. Choose exactly one route:
   - `archive`: preserve artifacts, update the canonical project and evidence;
   - `knowledge`: retain a reusable conclusion or method;
   - `active`: do not archive incomplete or currently running work;
   - `temporary`: record the decision only;
   - `pending-classification`: preserve completed but ambiguous work for review.
5. Never delete originals, overwrite different content, move desktop files,
   publish a Portfolio case, or create a Skill.
6. Record every decision in the closeout ledger. Skip successful unchanged
   tasks on later runs.

If the computer was off, resume from the last successful cursor rather than
limiting the scan to the calendar day.

## Stage 2: evidence daily

Use exactly four sections:

1. `New capability evidence`
2. `Reusable method`
3. `Application-ready material`
4. `Evidence gap and next proof action`

Requirements:

- Every claim links to an artifact, test, QA record, evaluation, or real-use record.
- Mark strength as `verified`, `showable`, or `claim-only`.
- Mark relevance as `core`, `supporting`, or `not-counted`.
- Do not treat AI-assisted implementation as proof of Applied AI capability.
- Generate resume, SOP, interview, GitHub, or portfolio material only from verified facts.
- If no new evidence entry exists, write `No new application-ready capability evidence today.` and select one next proof action from the capability matrix.
- Write and validate the daily file before reporting success.
- Prepend one compact closeout count:
  `archive / knowledge / active / temporary / pending-classification`.
- Advance the cursor only after closeout, ledger, evidence, and daily-file
  writes all succeed. On partial failure, retain the previous cursor and report
  the exact failed candidate.
