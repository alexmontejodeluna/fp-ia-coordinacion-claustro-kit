"""Pruebas de Tool 3 (auditoría de RAs) y CLI verify-saved."""

from __future__ import annotations

from pathlib import Path

from fp_coord_kit.cli import main
from fp_coord_kit.ra_audit import evaluate_ra_auditor

ROOT = Path(__file__).resolve().parents[1]


def test_ra_auditor_catches_missing_ras_and_low_oral_weight() -> None:
    res = evaluate_ra_auditor(ROOT / "data" / "department_syllabi.json")
    assert res["n_syllabi"] == 20
    assert res["n_defective"] == 10

    naive = res["strategies"]["weight_sum_only_check"]
    full = res["strategies"]["full_ra_integrity_auditor"]

    assert naive["tp"] == 2
    assert full["tp"] == 10
    assert full["fp"] == 0
    assert full["recall"] == 1.0
    assert full["f1"] == 1.0


def test_verify_saved_cli() -> None:
    assert main(["verify-saved"]) == 0
