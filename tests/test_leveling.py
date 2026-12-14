"""Pruebas de Tool 2: simulación de nivelación por vías de acceso Art. 13."""

from __future__ import annotations

from pathlib import Path

from fp_coord_kit.leveling import simulate_art13_leveling

ROOT = Path(__file__).resolve().parents[1]


def test_diagnostic_bridge_reduces_bottlenecks_across_art13_titles() -> None:
    res = simulate_art13_leveling(ROOT / "data" / "art13_cohort.json")
    assert res["n_students"] == 90
    assert len(res["by_access_title"]) == 6

    u = res["uniform_day1_start"]
    b = res["diagnostic_bridge_tracks"]
    assert b["ready_pct"] > u["ready_pct"]
    assert b["critical_bottlenecks"] < u["critical_bottlenecks"]
