#!/usr/bin/env python3
"""Validate the public Applied AI evidence-system repository."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "AGENTS.example.md",
    "automations/daily-prompt.md",
    "automations/weekly-prompt.md",
    "docs/design.md",
    "docs/sources.md",
    "templates/capability-matrix.csv",
    "templates/closeout-ledger.csv",
    "templates/daily-evidence-log.md",
    "templates/project-evidence-entry.md",
    "examples/capability-matrix.example.csv",
    "examples/daily-evidence-log.example.md",
    "examples/project-evidence-entry.example.md",
    "skill/portfolio-manager/SKILL.md",
)

PROJECT_HEADINGS = (
    "Capability claim",
    "Problem and personal contribution",
    "System and method",
    "Evaluation and evidence",
    "Reusable method",
    "Responsible AI",
    "Capability mapping",
    "Application conversion",
    "Evidence gap",
)

DAILY_HEADINGS = (
    "New capability evidence",
    "Reusable method",
    "Application-ready material",
    "Evidence gap and next proof action",
)

CAPABILITY_FIELDS = (
    "capability_domain",
    "target_requirement",
    "current_claim",
    "evidence_strength",
    "representative_evidence",
    "primary_gap",
    "next_proof_action",
)

CLOSEOUT_FIELDS = (
    "task_key",
    "last_activity_at",
    "closed_at",
    "route",
    "canonical_project",
    "evidence_entry",
    "artifact_fingerprint",
    "status",
    "note",
)

PRIVATE_PATTERNS = (
    re.compile(r"/Users/[A-Za-z0-9._-]+/"),
    re.compile(r"\bautomation-\d+\b"),
    re.compile(r"\b019f[a-f0-9-]{20,}\b", re.IGNORECASE),
    re.compile(r"\b(?:sk|ghp|gho|github_pat)_[A-Za-z0-9_]{12,}\b"),
)

TEXT_SUFFIXES = {".md", ".txt", ".csv", ".yml", ".yaml", ".py", ".sh"}


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def validate_required_files(errors: list[str]) -> None:
    for relative in REQUIRED_FILES:
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"missing required file: {relative}")
        elif path.stat().st_size == 0:
            errors.append(f"empty required file: {relative}")


def validate_headings(errors: list[str]) -> None:
    project = read("templates/project-evidence-entry.md")
    for heading in PROJECT_HEADINGS:
        if heading not in project:
            errors.append(f"project template missing heading: {heading}")

    daily = read("templates/daily-evidence-log.md")
    for heading in DAILY_HEADINGS:
        if heading not in daily:
            errors.append(f"daily template missing heading: {heading}")


def read_csv(relative: str) -> list[dict[str, str]]:
    with (ROOT / relative).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def validate_csv(errors: list[str]) -> None:
    for relative in (
        "templates/capability-matrix.csv",
        "examples/capability-matrix.example.csv",
    ):
        with (ROOT / relative).open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if tuple(reader.fieldnames or ()) != CAPABILITY_FIELDS:
                errors.append(f"unexpected CSV fields: {relative}")
            rows = list(reader)
        if len(rows) != 7:
            errors.append(f"capability matrix must have 7 rows: {relative}")
        domains = [row.get("capability_domain", "") for row in rows]
        if len(set(domains)) != len(domains):
            errors.append(f"duplicate capability domain: {relative}")

    with (ROOT / "templates/closeout-ledger.csv").open(
        encoding="utf-8-sig", newline=""
    ) as handle:
        reader = csv.DictReader(handle)
        if tuple(reader.fieldnames or ()) != CLOSEOUT_FIELDS:
            errors.append("unexpected CSV fields: templates/closeout-ledger.csv")


def validate_privacy(errors: list[str]) -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name != "LICENSE":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        relative = path.relative_to(ROOT)
        for pattern in PRIVATE_PATTERNS:
            if pattern.search(text):
                errors.append(f"private or secret-like pattern in {relative}: {pattern.pattern}")


def main() -> int:
    errors: list[str] = []
    validate_required_files(errors)
    if not errors:
        validate_headings(errors)
        validate_csv(errors)
        validate_privacy(errors)

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("Validation passed.")
    print(f"Required files: {len(REQUIRED_FILES)}")
    print("Capability domains: 7")
    print("Privacy patterns: clear")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
