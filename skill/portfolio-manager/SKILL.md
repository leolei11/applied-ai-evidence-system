---
name: portfolio-manager
description: Convert completed projects into archived artifacts, reusable methods, auditable Applied AI capability evidence, and application-ready material during explicit or scheduled daily closeout without overstating the user's contribution or results.
---

# Portfolio Manager

## Purpose

Build a traceable chain from completed work to:

- stable artifacts;
- reproducible evidence;
- reusable experience;
- bounded capability claims;
- resume, SOP, interview, GitHub, and portfolio material.

This is not an activity tracker.

## Trigger

Read the nearest `AGENTS.md`.

Run closeout either when the user gives an unambiguous closeout command or when
the daily automation explicitly starts scheduled closeout.

During scheduled closeout, require all three conditions:

1. the requested deliverable exists;
2. proportionate validation is complete;
3. no unresolved blocker, approval, or revision remains.

Idle status, a final answer, completed tools, or files in an output directory
may support the decision but cannot establish completion alone. Route incomplete
or currently running work to `active`.

## Deliver first

1. Complete the user's primary task.
2. Validate the result in proportion to risk.
3. Keep the deliverable available.
4. Only then perform closeout.

## Route

Choose exactly one:

- `archive`: completed work with a retained artifact, QA record, or reproducible implementation;
- `knowledge`: reusable conclusion or method without a retained final artifact;
- `active`: incomplete, interrupted, blocked, or materially uncommitted;
- `temporary`: one-off guidance or troubleshooting with no durable value;
- `pending-classification`: completion state or project destination cannot be determined reliably.

Only `archive` creates or updates a canonical project.

For scheduled runs, record the stable task key, artifact fingerprint, route, and
result in the closeout ledger. Skip a previously successful task when its
fingerprint is unchanged.

## Archive

- Use semantic project names.
- Merge with an existing project when subject and capability chain match.
- Preserve the original task directory.
- Put final artifacts in `outputs/`.
- Put reusable code, selected sources, and process material in `work/`.
- Exclude environments, caches, credentials, renders, logs, and replaceable temporary files.
- Do not overwrite different content.
- Verify copied artifacts before reporting success.

## Evidence entry

Use `assets/project-evidence-entry-template.md`.

Every entry must state:

- target program or role;
- evidence relevance and strength;
- one bounded capability claim;
- real problem and personal contribution;
- inputs, data, method, decisions, and output;
- baseline or success criteria;
- tests, QA, evaluation, real-use evidence, and artifact links;
- reusable method with scope and boundary;
- privacy, security, bias, limitations, and human review;
- application-ready material;
- next proof action.

## Claim boundaries

- A claim must be narrower than its evidence.
- A test count proves tested behavior, not user impact.
- A local prototype proves implementation, not production operation.
- A conversation proves intent, not capability.
- AI-assisted work must distinguish user decisions and validation from generated implementation.
- Never infer accuracy, adoption, business impact, time saved, or independent authorship.
- Using an AI tool is not Applied AI evidence by itself.

## Evidence labels

Strength:

- `verified`
- `showable`
- `claim-only`
- `gap`

Relevance:

- `core`
- `supporting`
- `not-counted`

## Capability matrix

Update only domains genuinely supported:

1. Problem framing and product judgment
2. Data sourcing and engineering
3. AI, ML, or LLM system building
4. Evaluation and reliability
5. Software engineering and MLOps
6. Responsible AI
7. Communication and business impact

The matrix is not a score. Use it to select the next proof action.

## Promotion

Create application material only from verified facts.

Promote a method into a reusable skill only after at least two independent verified cases demonstrate stable inputs, steps, decisions, outputs, and QA.

## Privacy

De-identify published narratives. Never publish credentials, account numbers, private paths, customer identifiers, raw sensitive data, or automation IDs.

## Completion report

Report:

1. route decision;
2. canonical project;
3. artifacts and verification;
4. capability claim;
5. evidence strength and relevance;
6. application-ready material;
7. evidence gap and next proof action;
8. cleanup readiness.
