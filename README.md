# Applied AI Evidence System

[中文说明](#中文说明)

An evidence-first work journal for turning completed projects into reusable methods, auditable capability claims, and application-ready material for Applied AI graduate programs and related roles.

This is not a productivity streak tracker. It is designed to answer four questions:

1. What capability can I credibly claim?
2. What artifact, evaluation, or real-use evidence supports it?
3. What reusable method transfers to another project?
4. What should become a resume bullet, statement-of-purpose story, interview example, or GitHub project?

## Why this exists

Ordinary daily reports record activity: tasks completed, blockers, and tomorrow's plan. Those reports are useful for team coordination but weak as career evidence.

Applied AI admissions and hiring require a different record:

- the real problem and success criteria;
- the applicant's personal contribution;
- data, model, system, and product decisions;
- evaluation and error analysis;
- reproducible artifacts;
- limitations, privacy, and human review;
- a precise boundary around what the work does **not** prove.

The system therefore records **evidence increments**, not busyness.

## Evidence model

Each project entry receives two independent labels.

### Evidence strength

| Label | Meaning | Application use |
| --- | --- | --- |
| `verified` | Viewable artifact plus reproducible test, QA, evaluation, or real-use record | Resume, SOP, interview, portfolio |
| `showable` | Viewable artifact, but evaluation, external use, or contribution evidence is incomplete | GitHub or portfolio candidate |
| `claim-only` | Conversation, plan, or self-description without adequate artifacts | Do not use as proof |
| `gap` | No evidence yet | Convert into a next proof action |

### Applied AI relevance

| Label | Meaning |
| --- | --- |
| `core` | Directly proves Applied AI, data, evaluation, deployment, or responsible-AI capability |
| `supporting` | Proves software engineering, product judgment, research, or communication, but not AI capability by itself |
| `not-counted` | Materially unrelated to the target |

Using an AI tool does not automatically create Applied AI evidence.

## Seven capability domains

1. Problem framing and product judgment
2. Data sourcing and engineering
3. AI, ML, or LLM system building
4. Evaluation and reliability
5. Software engineering and MLOps
6. Responsible AI
7. Communication and business impact

## Workflow

```text
Complete the work
      ↓
Explicit closeout or scheduled daily closeout
      ↓
Archive and verify artifacts
      ↓
Write one project evidence entry
      ↓
Update the capability matrix
      ↓
Generate evidence-only daily and weekly digests
      ↓
Promote verified facts into applications and GitHub
```

The example Codex rule supports two triggers: an immediate command such as
`结束`, `归档`, or `收口`, and an automatic closeout immediately before the
daily report. Scheduled closeout requires a completed deliverable, proportionate
validation, and no unresolved blocker; idle status or a final answer is never
sufficient by itself.

## Repository structure

```text
.
├── AGENTS.example.md
├── automations/
│   ├── daily-prompt.md
│   └── weekly-prompt.md
├── ci/
│   └── github-actions-validate.yml
├── docs/
│   ├── design.md
│   └── sources.md
├── examples/
│   ├── capability-matrix.example.csv
│   ├── daily-evidence-log.example.md
│   └── project-evidence-entry.example.md
├── scripts/
│   ├── install.sh
│   └── validate.py
├── skill/
│   └── portfolio-manager/
├── templates/
│   ├── capability-matrix.csv
│   ├── closeout-ledger.csv
│   ├── daily-evidence-log.md
│   └── project-evidence-entry.md
└── tests/
    └── test_repository.py
```

## Quick start

Validate the repository:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Enable the included GitHub Actions template with credentials that can modify
workflows:

```bash
mkdir -p .github/workflows
cp ci/github-actions-validate.yml .github/workflows/validate.yml
```

Install the evidence workspace without overwriting an existing `AGENTS.md`:

```bash
bash scripts/install.sh --workspace /path/to/your/codex-workspace
```

Optionally install the reusable Codex skill:

```bash
bash scripts/install.sh \
  --workspace /path/to/your/codex-workspace \
  --skill-dir /path/to/your/codex-skills/portfolio-manager
```

The installer creates:

```text
<workspace>/.applied-ai-evidence/
├── entries/
├── templates/
├── closeout-ledger.csv
└── capability-matrix.csv
```

It also writes `AGENTS.applied-ai-evidence.example.md`. Review and merge that file into your own workspace rules; the installer never overwrites `AGENTS.md`.

## Daily output

The daily digest has exactly four sections:

1. New capability evidence
2. Reusable method
3. Application-ready material
4. Evidence gap and next proof action

Before writing the digest, the daily automation closes high-confidence
completed tasks and records every route decision in the closeout ledger. If no
closeout produced new evidence, the correct report is:

> No new application-ready capability evidence today.

It should not be padded with ordinary task status.

## Privacy

- Keep private source artifacts in the local archive.
- De-identify project narratives before publishing.
- Never publish credentials, account numbers, customer names, private paths, automation IDs, or raw sensitive datasets.
- A public evidence entry should preserve scale, method, decisions, evaluation, and limitations—not private content.

Run `python3 scripts/validate.py` before publishing. The validator checks structure, templates, CSV schemas, obvious local paths, and common secret patterns.

## What this system can and cannot do

It can make evidence consistent, traceable, and easier to reuse in applications.

It cannot guarantee admission or employment, turn weak work into strong evidence, or replace external review, real users, technical depth, and honest evaluation.

## 中文说明

这是一套面向 Applied AI 硕士申请和相关岗位的“能力证据日志”，不是普通日报。

每次项目完成后，系统只记录：

- 能证明什么能力；
- 证据文件、测试和评估在哪里；
- 哪套方法可以复用；
- 能否转成简历、文书、面试或 GitHub 内容；
- 还缺什么证据。

没有模型、数据、推理、检索或 AI 评估的项目不能冒充核心 Applied AI 项目；它最多是软件工程、产品或研究的辅助证据。

## License

MIT. See [LICENSE](LICENSE).
