"""Tool 1: Validador DAG de programaciones anuales de 600 h (RD 279/2021)."""

from __future__ import annotations

import json
from pathlib import Path


def _score(y_defect: list[bool], y_pred: list[bool]) -> dict:
    tp = sum(1 for t, p in zip(y_defect, y_pred) if t and p)
    fp = sum(1 for t, p in zip(y_defect, y_pred) if not t and p)
    fn = sum(1 for t, p in zip(y_defect, y_pred) if t and not p)
    tn = sum(1 for t, p in zip(y_defect, y_pred) if not t and not p)
    recall = round(tp / (tp + fn), 4) if (tp + fn) else 0.0
    precision = round(tp / (tp + fp), 4) if (tp + fp) else 0.0
    fpr = round(fp / (fp + tn), 4) if (fp + tn) else 0.0
    f1 = round((2 * precision * recall) / (precision + recall), 4) if (precision + recall) else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "recall": recall, "precision": precision, "fpr": fpr, "f1": f1}


def evaluate_schedule_validators(schedules_path: Path) -> dict:
    """Compare naive 600h-sum check vs BOE minimums + DAG prerequisites + lab concurrency gate."""
    payload = json.loads(schedules_path.read_text(encoding="utf-8"))
    boe_refs: dict = payload["boe_reference"]
    plans: list[dict] = payload["plans"]

    y_defect = [not bool(p["is_valid_expected"]) for p in plans]
    pred_total_only: list[bool] = []
    pred_dag: list[bool] = []
    defect_breakdown: dict[str, int] = {}

    for p in plans:
        mod_sum = sum(m["hours"] for m in p["modules"].values())
        term_sum = sum(p["term_hours"].values())
        total_ok = mod_sum == p["total_target_hours"] and term_sum == p["total_target_hours"]
        pred_total_only.append(not total_ok)

        issues: list[str] = []
        if not total_ok:
            issues.append("total_hours_mismatch")
        for mcode, mmeta in boe_refs.items():
            if p["modules"][mcode]["hours"] < mmeta["min_hours"]:
                issues.append(f"below_boe_min_{mcode}")
        # Prerequisite DAG: 5074 must precede/co-start 5075; 5073 must start in Term 1 before 5072
        if p["modules"]["5075"]["term_start"] <= p["modules"]["5074"]["term_start"]:
            issues.append("dag_5075_before_5074")
        if p["modules"]["5072"]["term_start"] <= p["modules"]["5073"]["term_start"]:
            issues.append("dag_5072_before_5073")
        if any(h > p["max_term_lab_hours"] for h in p["term_hours"].values()):
            issues.append("lab_room_overload")

        pred_dag.append(len(issues) > 0)
        if issues:
            reason = str(p["defect_type"])
            defect_breakdown[reason] = defect_breakdown.get(reason, 0) + 1

    return {
        "n_plans": len(plans),
        "n_valid": sum(1 for d in y_defect if not d),
        "n_defective": sum(1 for d in y_defect if d),
        "strategies": {
            "total_hours_only_check": _score(y_defect, pred_total_only),
            "coordinator_dag_validator": _score(y_defect, pred_dag),
        },
        "defective_categories": dict(sorted(defect_breakdown.items())),
    }
