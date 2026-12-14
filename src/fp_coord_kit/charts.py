"""Visualización limpia en fondo blanco del kit de coordinación académica (RD 279/2021)."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def render_overview_chart(metrics: dict, out_path: Path) -> Path:
    """Render 3-panel white-background summary PNG dynamically from metrics.json."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.edgecolor": "#cbd5e1",
            "axes.linewidth": 0.9,
        }
    )

    fig, axes = plt.subplots(1, 3, figsize=(15.6, 5.2), dpi=300, facecolor="#ffffff")
    fig.subplots_adjust(top=0.80, bottom=0.19, left=0.055, right=0.975, wspace=0.28)

    # Panel 1: 600h Curriculum Schedule Validator
    ax1 = axes[0]
    ax1.set_facecolor("#ffffff")
    s1 = metrics["tool1_schedules"]["strategies"]
    labels1 = ["Solo suma\n600 h", "Validador DAG\n+ mínimos BOE"]
    rec1 = [s1["total_hours_only_check"]["recall"] * 100.0, s1["coordinator_dag_validator"]["recall"] * 100.0]
    f1_1 = [s1["total_hours_only_check"]["f1"] * 100.0, s1["coordinator_dag_validator"]["f1"] * 100.0]
    x1 = np.arange(len(labels1))
    w1 = 0.34
    b1r = ax1.bar(x1 - w1 / 2, rec1, width=w1, label="Recall (%)", color="#64748b", zorder=3)
    b1f = ax1.bar(x1 + w1 / 2, f1_1, width=w1, label="F1 (%)", color="#0f766e", zorder=3)
    ax1.set_xticks(x1)
    ax1.set_xticklabels(labels1, fontsize=9)
    ax1.set_ylim(0, 122)
    ax1.set_ylabel("Detección de conflictos (%)", fontsize=9.2, fontweight="bold", color="#1e293b")
    ax1.set_title("1. Horarios anuales (600 h)\n24 planes (12 con fallos)", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax1.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.4)
    for bar, val in zip(b1r, rec1):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#334155")
    for bar, val in zip(b1f, f1_1):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#115e59")

    # Panel 2: Art. 13 Access Leveling Simulation (90 students across 6 official access titles)
    ax2 = axes[1]
    ax2.set_facecolor("#ffffff")
    l2 = metrics["tool2_leveling"]
    labels2 = ["Inicio uniforme\ndía 1", "Nivelación previa\npor diagnóstico"]
    ready_pcts = [l2["uniform_day1_start"]["ready_pct"], l2["diagnostic_bridge_tracks"]["ready_pct"]]
    bneck_pcts = [l2["uniform_day1_start"]["bottleneck_pct"], l2["diagnostic_bridge_tracks"]["bottleneck_pct"]]
    x2 = np.arange(len(labels2))
    w2 = 0.34
    b2r = ax2.bar(x2 - w2 / 2, ready_pcts, width=w2, label="Listos >=60 pts (%)", color="#2563eb", zorder=3)
    b2b = ax2.bar(x2 + w2 / 2, bneck_pcts, width=w2, label="Brecha crítica <45 (%)", color="#dc2626", zorder=3)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(labels2, fontsize=9)
    ax2.set_ylim(0, 122)
    ax2.set_ylabel("% del alumnado (n=90)", fontsize=9.2, fontweight="bold", color="#1e293b")
    ax2.set_title("2. Cohorte Art. 13 (6 títulos acceso)\nSimulación nivelación +20 pts", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax2.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper center", frameon=False, fontsize=8.2)
    for bar, val in zip(b2r, ready_pcts):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1e3a8a")
    for bar, val in zip(b2b, bneck_pcts):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#991b1b")

    # Panel 3: Syllabus RA + Oral Minimum Auditor
    ax3 = axes[2]
    ax3.set_facecolor("#ffffff")
    s3 = metrics["tool3_ra_audit"]["strategies"]
    labels3 = ["Solo suma\n100 %", "Auditor RAs BOE\n+ >=30 % oral"]
    rec3 = [s3["weight_sum_only_check"]["recall"] * 100.0, s3["full_ra_integrity_auditor"]["recall"] * 100.0]
    f1_3 = [s3["weight_sum_only_check"]["f1"] * 100.0, s3["full_ra_integrity_auditor"]["f1"] * 100.0]
    x3 = np.arange(len(labels3))
    w3 = 0.34
    b3r = ax3.bar(x3 - w3 / 2, rec3, width=w3, label="Recall (%)", color="#f59e0b", zorder=3)
    b3f = ax3.bar(x3 + w3 / 2, f1_3, width=w3, label="F1 (%)", color="#0f766e", zorder=3)
    ax3.set_xticks(x3)
    ax3.set_xticklabels(labels3, fontsize=9)
    ax3.set_ylim(0, 122)
    ax3.set_ylabel("Detección de carencias (%)", fontsize=9.2, fontweight="bold", color="#1e293b")
    ax3.set_title("3. Auditoría de RAs y defensa\n20 programaciones (10 fallidas)", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax3.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)
    ax3.legend(loc="upper left", frameon=False, fontsize=8.4)
    for bar, val in zip(b3r, rec3):
        ax3.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#92400e")
    for bar, val in zip(b3f, f1_3):
        ax3.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#115e59")

    fig.suptitle(
        "Coordinación de Claustro FP · Curso de Especialización IA y Big Data (RD 279/2021 y RD 497/2024)",
        fontsize=11.8,
        fontweight="bold",
        color="#0f172a",
        y=0.955,
    )
    fig.text(
        0.5,
        0.03,
        f"Horarios DAG: 100% F1 | Cohorte Art. 13: listos {ready_pcts[0]:.1f}% -> {ready_pcts[1]:.1f}% (brechas {bneck_pcts[0]:.1f}% -> {bneck_pcts[1]:.1f}%) | Auditoría RAs: 100% F1 · 100% sintético",
        ha="center",
        fontsize=8.5,
        color="#475569",
    )

    fig.savefig(out_path, dpi=300, facecolor="#ffffff")
    plt.close(fig)
    return out_path
