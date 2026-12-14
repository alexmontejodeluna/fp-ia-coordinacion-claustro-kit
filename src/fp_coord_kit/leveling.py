"""Tool 2: Simulación pedagógica de nivelación por vías de acceso (Art. 13 RD 279/2021)."""

from __future__ import annotations

import json
from pathlib import Path


def simulate_art13_leveling(cohort_path: Path) -> dict:
    """Compare uniform Term-1 start vs targeted diagnostic micro-bridge on 90 synthetic students."""
    payload = json.loads(cohort_path.read_text(encoding="utf-8"))
    ready_cut = int(payload["readiness_threshold"])
    bottleneck_cut = int(payload["critical_bottleneck_threshold"])
    bridge_gain = int(payload["simulated_bridge_gain_points"])
    students: list[dict] = payload["students"]

    uniform_ready = 0
    uniform_bottleneck = 0
    bridge_ready = 0
    bridge_bottleneck = 0
    by_title: dict[str, dict] = {}

    for stu in students:
        title = stu["access_title"]
        scores = stu["baseline"]
        bucket = by_title.setdefault(
            title,
            {"n": 0, "uniform_ready": 0, "bridge_ready": 0, "uniform_bottlenecks": 0, "bridge_bottlenecks": 0},
        )
        bucket["n"] += 1

        u_ok = all(v >= ready_cut for v in scores.values())
        u_low = any(v < bottleneck_cut for v in scores.values())
        uniform_ready += int(u_ok)
        uniform_bottleneck += int(u_low)
        bucket["uniform_ready"] += int(u_ok)
        bucket["uniform_bottlenecks"] += int(u_low)

        # Targeted 2-week bridge boosts only pillars below readiness_threshold
        post_scores = {
            k: min(100, v + bridge_gain) if v < ready_cut else v
            for k, v in scores.items()
        }
        b_ok = all(v >= ready_cut for v in post_scores.values())
        b_low = any(v < bottleneck_cut for v in post_scores.values())
        bridge_ready += int(b_ok)
        bridge_bottleneck += int(b_low)
        bucket["bridge_ready"] += int(b_ok)
        bucket["bridge_bottlenecks"] += int(b_low)

    n = len(students)
    per_title_summary = {
        t: {
            "n": v["n"],
            "uniform_ready_pct": round((v["uniform_ready"] / v["n"]) * 100.0, 2),
            "bridge_ready_pct": round((v["bridge_ready"] / v["n"]) * 100.0, 2),
            "uniform_bottlenecks": v["uniform_bottlenecks"],
            "bridge_bottlenecks": v["bridge_bottlenecks"],
        }
        for t, v in by_title.items()
    }

    return {
        "n_students": n,
        "readiness_threshold": ready_cut,
        "critical_bottleneck_threshold": bottleneck_cut,
        "simulated_bridge_gain_points": bridge_gain,
        "simulation_caveat": "Deterministic model applying +20 pts (capped at 100) on weak baseline pillars; not empirical cohort telemetry.",
        "uniform_day1_start": {
            "ready_count": uniform_ready,
            "ready_pct": round((uniform_ready / n) * 100.0, 2),
            "critical_bottlenecks": uniform_bottleneck,
            "bottleneck_pct": round((uniform_bottleneck / n) * 100.0, 2),
        },
        "diagnostic_bridge_tracks": {
            "ready_count": bridge_ready,
            "ready_pct": round((bridge_ready / n) * 100.0, 2),
            "critical_bottlenecks": bridge_bottleneck,
            "bottleneck_pct": round((bridge_bottleneck / n) * 100.0, 2),
        },
        "by_access_title": per_title_summary,
    }
