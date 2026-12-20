#!/usr/bin/env python3
"""Validate a project created from the MC Animation Skills templates."""
from __future__ import annotations
import csv, sys
from pathlib import Path

REQUIRED = ["project.yaml", "story-bible.md", "episode-outline.md", "beat-sheet.csv", "shot-list.csv"]

def check_csv(path: Path, required: set[str]) -> list[str]:
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = csv.reader(f)
        try:
            header = next(rows)
            fields = set(header)
        except StopIteration:
            return sorted(required)
        if len(fields) != len(header):
            return ['(duplicate header)']
        for number, row in enumerate(rows, 2):
            if len(row) != len(header):
                return [f'(row {number} has {len(row)} columns, expected {len(header)})']
    return sorted(required - fields)

def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_project.py PROJECT_DIR", file=sys.stderr)
        return 2
    root = Path(sys.argv[1])
    errors = []
    for name in REQUIRED:
        if not (root / name).is_file():
            errors.append(f"missing {name}")
    if (root / "beat-sheet.csv").is_file():
        errors += [f"beat-sheet.csv column error {x}" for x in check_csv(root / "beat-sheet.csv", {"beat_id", "chapter_id", "actor", "action", "visible_evidence"})]
    if (root / "shot-list.csv").is_file():
        errors += [f"shot-list.csv column error {x}" for x in check_csv(root / "shot-list.csv", {"shot_id", "beat_id", "story_job", "framing", "edit_reason", "evidence_level"})]
    print("PASS" if not errors else "FAIL")
    for error in errors:
        print(f"- {error}")
    return 0 if not errors else 1

if __name__ == "__main__":
    raise SystemExit(main())
