"""CLI reproducible del kit de coordinación académica FP (Módulos 5071–5075)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from fp_coord_kit.charts import render_overview_chart
from fp_coord_kit.leveling import simulate_art13_leveling
from fp_coord_kit.ra_audit import evaluate_ra_auditor
from fp_coord_kit.scheduler import evaluate_schedule_validators

ROOT = Path(__file__).resolve().parents[2]
RESULTS_PATH = ROOT / "results" / "metrics.json"
CHART_PATH = ROOT / "assets" / "fp_coord_overview.png"


def compute_all_metrics(root: Path = ROOT) -> dict:
    d_dir = root / "data"
    return {
        "program": "Curso de Especialización en IA y Big Data (600 h, 36 ECTS)",
        "regulations": ["RD 279/2021 (BOE-A-2021-7686)", "RD 497/2024 (BOE-A-2024-10682)"],
        "synthetic_disclaimer": "100% synthetic schedules, Art. 13 student cohort, and syllabi (seed=20261215).",
        "tool1_schedules": evaluate_schedule_validators(d_dir / "annual_schedules.json"),
        "tool2_leveling": simulate_art13_leveling(d_dir / "art13_cohort.json"),
        "tool3_ra_audit": evaluate_ra_auditor(d_dir / "department_syllabi.json"),
    }


def cmd_build_fixtures(_: argparse.Namespace) -> int:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from scripts.build_coord_fixtures import build_all

    print(json.dumps(build_all(), indent=2, ensure_ascii=False))
    return 0


def cmd_run_audit(_: argparse.Namespace) -> int:
    metrics = compute_all_metrics(ROOT)
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    render_overview_chart(metrics, CHART_PATH)
    print(f"Saved metrics -> {RESULTS_PATH}")
    print(f"Saved chart   -> {CHART_PATH}")
    return 0


def cmd_verify_saved(_: argparse.Namespace) -> int:
    if not RESULTS_PATH.exists():
        print(f"Missing saved audit file: {RESULTS_PATH}", file=sys.stderr)
        return 1
    saved = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    fresh = compute_all_metrics(ROOT)
    if saved != fresh:
        print("MISMATCH between results/metrics.json and fresh execution!", file=sys.stderr)
        return 1
    print("OK: saved deterministic metrics match fresh execution 100%.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="fp-coord", description="Kit de coordinación docente FP IA y Big Data CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build-fixtures")
    sub.add_parser("run-audit")
    sub.add_parser("verify-saved")

    args = parser.parse_args(argv)
    if args.command == "build-fixtures":
        return cmd_build_fixtures(args)
    if args.command == "run-audit":
        return cmd_run_audit(args)
    if args.command == "verify-saved":
        return cmd_verify_saved(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
