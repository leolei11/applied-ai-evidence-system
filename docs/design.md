# Design

## Design goal

Convert completed work into a traceable chain:

```text
artifact → evaluation → capability claim → reusable method → application material
```

The system separates five concepts that ordinary work journals often mix together:

1. **Activity**: something was done.
2. **Artifact**: something viewable was produced.
3. **Evaluation**: the artifact was tested against explicit criteria.
4. **Capability claim**: the evidence supports a bounded statement about ability.
5. **Application material**: the verified claim is translated for a specific audience.

Only the last four belong in the evidence log.

## Why two labels

Evidence strength and Applied AI relevance are independent.

A polished web application with comprehensive tests may be `verified` but only `supporting` if it contains no AI system. Conversely, an experimental LLM workflow may be `core` but only `showable` if it lacks an evaluation set.

Keeping the labels separate prevents two common errors:

- treating any software project as AI evidence;
- treating an AI-themed prototype as verified capability.

## Why dual closeout triggers

Task status is ambiguous:

- `idle` may mean paused, not completed;
- a final response may be followed by revisions;
- files may exist before quality checks finish.

An explicit closeout command remains the fastest way to capture evidence
immediately. The scheduled daily trigger removes the dependence on remembering
that command.

The scheduled trigger does not equate `idle` with complete. It requires a
deliverable, proportionate validation, and no unresolved blocker, approval, or
revision. Every decision is written to an idempotent ledger. This combination
provides automatic accumulation without silently turning unfinished work into
portfolio evidence.

## Why the capability matrix matters

Project logs tend to accumulate around existing strengths. The matrix makes missing evidence visible across seven domains:

1. Problem framing and product judgment
2. Data sourcing and engineering
3. AI, ML, or LLM system building
4. Evaluation and reliability
5. Software engineering and MLOps
6. Responsible AI
7. Communication and business impact

The matrix is not a score. It is a decision aid for choosing the next project, evaluation, or external review that will close the most important gap.

## Why the daily report stays short

The detailed record belongs in the project evidence entry. The daily digest exists only to surface new evidence and the next proof action.

Repeating task status would add volume without improving an application.

## Promotion rules

### Resume

Use verified facts and concise contribution-impact structure. Do not claim impact that was not measured.

### Statement of purpose or interview

Use a problem-decision-evidence-limitations narrative. Explain why the problem mattered, what judgment was required, how the system was evaluated, and what remained unresolved.

### GitHub

Publish only de-identified repositories with:

- a clear problem statement;
- setup and reproducibility instructions;
- architecture or method;
- evaluation;
- limitations;
- responsible-AI considerations;
- representative results.

### Reusable skill

Promote a method into a reusable skill only after at least two independent verified cases demonstrate stable inputs, steps, decisions, outputs, and QA.
