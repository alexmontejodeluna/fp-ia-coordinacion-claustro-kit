"""Pruebas de Tool 1: validador DAG de programaciones anuales de 600 h."""

from __future__ import annotations

from pathlib import Path

from fp_coord_kit.scheduler import evaluate_schedule_validators

ROOT = Path(__file__).resolve().parents[1]


def test_dag_scheduler_catches_all_silent_boe_and_prereq_violations() -> None:
    res = evaluate_schedule_validators(ROOT / "data" / "annual_schedules.json")
    assert res["n_plans"] == 24
    assert res["n_defective"] == 12

    naive = res["strategies"]["total_hours_only_check"]
    dag = res["strategies"]["coordinator_dag_validator"]

    assert naive["tp"] == 2
    assert dag["tp"] == 12
    assert dag["fp"] == 0
    assert dag["recall"] == 1.0
    assert dag["f1"] == 1.0
