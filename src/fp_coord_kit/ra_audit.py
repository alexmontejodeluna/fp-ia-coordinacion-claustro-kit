"""Tool 3: Auditoría integral de programaciones docentes (cobertura RAs BOE y defensa oral)."""

from __future__ import annotations

import json
from pathlib import Path

from fp_coord_kit.scheduler import _score


def evaluate_ra_auditor(syllabi_path: Path) -> dict:
    """Compare weight-sum check vs full BOE RA coverage + >=30% supervised/oral minimum."""
    payload = json.loads(syllabi_path.read_text(encoding="utf-8"))
    min_oral = int(payload["min_supervised_oral_pct"])
    syllabi: list[dict] = payload["syllabi"]

    y_defect = [not bool(s["is_valid_expected"]) for s in syllabi]
    pred_sum_only: list[bool] = []
    pred_full: list[bool] = []

    for s in syllabi:
        w_sum = int(s["practical_pct"]) + int(s["oral_and_supervised_pct"])
        sum_ok = w_sum == 100
        pred_sum_only.append(not sum_ok)

        expected_ras = set(range(1, int(s["required_ra_count"]) + 1))
        covered_ras = set(int(r) for r in s["covered_ras"])
        ra_ok = covered_ras == expected_ras
        oral_ok = int(s["oral_and_supervised_pct"]) >= min_oral
        pred_full.append(not (sum_ok and ra_ok and oral_ok))

    return {
        "n_syllabi": len(syllabi),
        "n_compliant": sum(1 for d in y_defect if not d),
        "n_defective": sum(1 for d in y_defect if d),
        "min_supervised_oral_pct": min_oral,
        "strategies": {
            "weight_sum_only_check": _score(y_defect, pred_sum_only),
            "full_ra_integrity_auditor": _score(y_defect, pred_full),
        },
    }
