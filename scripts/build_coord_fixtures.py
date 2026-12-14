"""Generador determinista (seed=20261215) de fixtures 100 % sintéticos para coordinación FP."""

from __future__ import annotations

import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
SEED = 20261215

# Datos oficiales verificados en BOE (Real Decreto 279/2021, BOE-A-2021-7686)
BOE_MODULES = {
    "5071": {"name": "Modelos de Inteligencia Artificial", "ects": 4, "min_hours": 40, "ra_count": 6},
    "5072": {"name": "Sistemas de Aprendizaje Automático", "ects": 5, "min_hours": 50, "ra_count": 6},
    "5073": {"name": "Programación de Inteligencia Artificial", "ects": 12, "min_hours": 110, "ra_count": 4},
    "5074": {"name": "Sistemas de Big Data", "ects": 6, "min_hours": 55, "ra_count": 4},
    "5075": {"name": "Big Data aplicado", "ects": 8, "min_hours": 75, "ra_count": 5},
}

ART13_TITLES = [
    "DAM",
    "DAW",
    "ASIR",
    "STI",
    "Mecatrónica Industrial",
    "Automatización y Robótica Industrial",
]


def build_annual_schedules(rng: random.Random) -> dict:
    """Create 24 synthetic 600h annual course plans (12 compliant + 12 defective)."""
    plans: list[dict] = []

    def make_valid_plan(idx: int) -> dict:
        # 600h total split safely across 3 terms (<= 220h per term) respecting BOE mins & DAG
        return {
            "plan_id": f"PLAN-OK-{idx+1:02d}",
            "total_target_hours": 600,
            "max_term_lab_hours": 220,
            "modules": {
                "5071": {"hours": 75, "term_start": 1, "term_end": 2},
                "5073": {"hours": 185, "term_start": 1, "term_end": 2},
                "5074": {"hours": 100, "term_start": 1, "term_end": 2},
                "5072": {"hours": 115, "term_start": 2, "term_end": 3},
                "5075": {"hours": 125, "term_start": 2, "term_end": 3},
            },
            "term_hours": {"T1": 180, "T2": 215, "T3": 205},
            "is_valid_expected": True,
            "defect_type": "clean",
        }

    for i in range(12):
        plans.append(make_valid_plan(i))

    # 12 defective plans
    defects = [
        ("bad_total_hours", {"term_hours": {"T1": 180, "T2": 190, "T3": 190}, "mod_hours": {"5073": 145}}),
        ("bad_total_hours", {"term_hours": {"T1": 210, "T2": 210, "T3": 200}, "mod_hours": {"5075": 145}}),
        ("below_boe_module_minimum", {"mod_hours": {"5073": 90, "5071": 170}}),
        ("below_boe_module_minimum", {"mod_hours": {"5075": 60, "5074": 165}}),
        ("below_boe_module_minimum", {"mod_hours": {"5072": 40, "5073": 260}}),
        ("dag_prereq_violation", {"starts": {"5075": 1, "5074": 2}}),
        ("dag_prereq_violation", {"starts": {"5072": 1, "5073": 2}}),
        ("dag_prereq_violation", {"starts": {"5075": 1, "5074": 3}}),
        ("dag_prereq_violation", {"starts": {"5072": 1, "5073": 3}}),
        ("term_lab_overload", {"term_hours": {"T1": 260, "T2": 180, "T3": 160}}),
        ("term_lab_overload", {"term_hours": {"T1": 160, "T2": 255, "T3": 185}}),
        ("term_lab_overload", {"term_hours": {"T1": 170, "T2": 180, "T3": 250}}),
    ]
    for j, (reason, ov) in enumerate(defects):
        p = make_valid_plan(j)
        p["plan_id"] = f"PLAN-DEF-{j+1:02d}"
        p["is_valid_expected"] = False
        p["defect_type"] = reason
        if "term_hours" in ov:
            p["term_hours"] = ov["term_hours"]
        if "mod_hours" in ov:
            for mcode, hrs in ov["mod_hours"].items():
                p["modules"][mcode]["hours"] = hrs
        if "starts" in ov:
            for mcode, tstart in ov["starts"].items():
                p["modules"][mcode]["term_start"] = tstart
        plans.append(p)

    rng.shuffle(plans)
    payload = {
        "synthetic_disclaimer": "100% synthetic annual 600h coordination schedules (seed=20261215).",
        "boe_reference": BOE_MODULES,
        "plans": plans,
    }
    (DATA_DIR / "annual_schedules.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"plans": len(plans), "valid": 12, "defective": 12}


def build_art13_cohort(rng: random.Random) -> dict:
    """Create 90 synthetic incoming FP students across all 6 official Art. 13 access titles."""
    # Baseline score centers per Art. 13 background before micro-bridge leveling
    profiles = {
        "DAM": {"python": 68, "sql": 78, "stats": 52, "linux_sys": 56},
        "DAW": {"python": 65, "sql": 76, "stats": 50, "linux_sys": 55},
        "ASIR": {"python": 48, "sql": 74, "stats": 49, "linux_sys": 86},
        "STI": {"python": 45, "sql": 50, "stats": 56, "linux_sys": 72},
        "Mecatrónica Industrial": {"python": 42, "sql": 44, "stats": 62, "linux_sys": 52},
        "Automatización y Robótica Industrial": {"python": 47, "sql": 46, "stats": 64, "linux_sys": 56},
    }
    students: list[dict] = []
    sid = 1
    for title in ART13_TITLES:
        base = profiles[title]
        for _ in range(15):
            students.append(
                {
                    "student_id": f"STU-{sid:03d}",
                    "access_title": title,
                    "baseline": {
                        k: max(20, min(98, v + rng.randint(-9, 9)))
                        for k, v in base.items()
                    },
                }
            )
            sid += 1

    payload = {
        "synthetic_disclaimer": "100% synthetic cohort modeling official Art. 13 access titles (zero real students).",
        "readiness_threshold": 60,
        "critical_bottleneck_threshold": 45,
        "simulated_bridge_gain_points": 20,
        "students": students,
    }
    (DATA_DIR / "art13_cohort.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"students": len(students), "access_titles": len(ART13_TITLES)}


def build_department_syllabi(rng: random.Random) -> dict:
    """Create 20 synthetic module syllabi (10 compliant + 10 defective)."""
    syllabi: list[dict] = []
    codes = list(BOE_MODULES.keys())

    for i in range(10):
        code = codes[i % len(codes)]
        ra_total = BOE_MODULES[code]["ra_count"]
        syllabi.append(
            {
                "syllabus_id": f"SYL-OK-{i+1:02d}",
                "module_code": code,
                "required_ra_count": ra_total,
                "covered_ras": list(range(1, ra_total + 1)),
                "practical_pct": 60,
                "oral_and_supervised_pct": 40,
                "is_valid_expected": True,
                "defect_type": "clean",
            }
        )

    defects = [
        ("bad_weight_sum", {"practical_pct": 55, "oral_and_supervised_pct": 35}),
        ("bad_weight_sum", {"practical_pct": 70, "oral_and_supervised_pct": 40}),
        ("missing_boe_ras", {"drop_ras": 1}),
        ("missing_boe_ras", {"drop_ras": 1}),
        ("missing_boe_ras", {"drop_ras": 2}),
        ("missing_boe_ras", {"drop_ras": 1}),
        ("insufficient_supervised_oral", {"practical_pct": 85, "oral_and_supervised_pct": 15}),
        ("insufficient_supervised_oral", {"practical_pct": 80, "oral_and_supervised_pct": 20}),
        ("insufficient_supervised_oral", {"practical_pct": 90, "oral_and_supervised_pct": 10}),
        ("insufficient_supervised_oral", {"practical_pct": 78, "oral_and_supervised_pct": 22}),
    ]
    for j, (reason, ov) in enumerate(defects):
        code = codes[(j + 1) % len(codes)]
        ra_total = BOE_MODULES[code]["ra_count"]
        covered = list(range(1, ra_total + 1))
        if "drop_ras" in ov:
            covered = covered[: ra_total - ov["drop_ras"]]
        syllabi.append(
            {
                "syllabus_id": f"SYL-DEF-{j+1:02d}",
                "module_code": code,
                "required_ra_count": ra_total,
                "covered_ras": covered,
                "practical_pct": ov.get("practical_pct", 60),
                "oral_and_supervised_pct": ov.get("oral_and_supervised_pct", 40),
                "is_valid_expected": False,
                "defect_type": reason,
            }
        )

    rng.shuffle(syllabi)
    payload = {
        "synthetic_disclaimer": "100% synthetic department module syllabi (seed=20261215).",
        "min_supervised_oral_pct": 30,
        "syllabi": syllabi,
    }
    (DATA_DIR / "department_syllabi.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"syllabi": len(syllabi), "valid": 10, "defective": 10}


def build_all() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    rng = random.Random(SEED)
    return {
        "annual_schedules": build_annual_schedules(rng),
        "art13_cohort": build_art13_cohort(rng),
        "department_syllabi": build_department_syllabi(rng),
    }


if __name__ == "__main__":
    print(json.dumps(build_all(), indent=2, ensure_ascii=False))
