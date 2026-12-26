#!/usr/bin/env python3
"""Aggregate a predeclared release review; does not perform the reviews."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

STATUSES = {"pass", "fail", "not_verified", "not_applicable"}
ID = re.compile(r"[a-z][a-z0-9-]{0,63}\Z")

def index_rows(rows, label):
    if not isinstance(rows, list):
        raise ValueError(f"{label} must be an array")
    result = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not ID.fullmatch(row["id"]):
            raise ValueError(f"Invalid {label} identifier")
        key = row["id"]
        if key in result:
            raise ValueError(f"Duplicate {label} identifier")
        result[key] = row
    return result

def evaluate(document):
    if not isinstance(document, dict):
        raise ValueError("Expected a review object")
    plan = index_rows(document.get("checks"), "check")
    results = index_rows(document.get("results"), "result")
    if not plan or any(type(row.get("required")) is not bool for row in plan.values()):
        raise ValueError("A nonempty plan with explicit required flags is needed")
    if not any(row["required"] for row in plan.values()):
        raise ValueError("At least one required check is needed")
    if results.keys() - plan.keys():
        raise ValueError("Result has no planned check")
    decisions = []
    for key, spec in plan.items():
        row = results.get(key)
        if row is None:
            status = "not_verified"
        else:
            status = row.get("status")
            if not isinstance(status, str) or status not in STATUSES:
                raise ValueError("Invalid observed status")
            evidence = row.get("evidence")
            if not isinstance(evidence, str) or not evidence.strip():
                raise ValueError("Each observation needs evidence or a stated limitation")
            if status == "not_applicable" and spec["required"]:
                raise ValueError("Required check cannot be marked not applicable")
        decisions.append({"id": key, "required": spec["required"], "status": status})
    required = [row["status"] for row in decisions if row["required"]]
    verdict = "blocked" if "fail" in required else "unverified" if any(s != "pass" for s in required) else "ready"
    return {
        "verdict": verdict,
        "checks": decisions,
        "optional_gaps": [r["id"] for r in decisions if not r["required"] and r["status"] in {"fail", "not_verified"}],
        "limitation": "Consistent supplied evidence records; evidence itself was not independently verified."
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    args = parser.parse_args()
    try:
        report = evaluate(json.loads(args.review.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError):
        print(json.dumps({"verdict": "invalid_input", "error": "Review plan or evidence format is invalid."}))
        return 3
    print(json.dumps(report, indent=2))
    return {"ready": 0, "blocked": 1, "unverified": 2}[report["verdict"]]

if __name__ == "__main__":
    raise SystemExit(main())
