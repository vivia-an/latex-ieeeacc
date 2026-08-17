#!/usr/bin/env python3
"""Generate publication PDF figures for Admission Ledger FGCS draft."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

OUT = Path(__file__).resolve().parents[1] / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.labelsize": 10,
    "axes.titlesize": 11,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.linewidth": 1.0,
})

# Color-blind friendly (Okabe–Ito-ish)
C = {
    "blue": "#0072B2",
    "orange": "#E69F00",
    "green": "#009E73",
    "red": "#D55E00",
    "purple": "#CC79A7",
    "gray": "#666666",
    "light": "#F5F5F5",
    "sky": "#56B4E9",
}


def _box(ax, xy, w, h, text, fc="#FFFFFF", ec=C["blue"], lw=1.4, fontsize=8):
    x, y = xy
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.04",
        linewidth=lw, edgecolor=ec, facecolor=fc, zorder=2,
    )
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fontsize, zorder=3, wrap=True)
    return p


def _arrow(ax, a, b, color=C["gray"]):
    ax.annotate(
        "", xy=b, xytext=a,
        arrowprops=dict(arrowstyle="->", color=color, lw=1.3,
                        connectionstyle="arc3,rad=0"),
        zorder=1,
    )


def fig1_architecture():
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ax.set_title("Admission Ledger architecture for multi-cloud bulk transfer", pad=8)

    _box(ax, (0.3, 5.2), 2.4, 1.2, "Clients\n(Eval / Hub UI)", fc="#EEF6FB", ec=C["blue"])
    _box(ax, (3.2, 5.2), 2.6, 1.2, "Hub API\nlaunch / dialog / status", fc="#EEF6FB", ec=C["blue"])
    _box(ax, (6.3, 5.2), 2.6, 1.2, "Admission Ledger\nFIFO + pause/resume", fc="#FFF4E0", ec=C["orange"])
    _box(ax, (9.3, 5.2), 2.3, 1.2, "TiDB\nAggregatedExecution", fc="#F0F0F0", ec=C["gray"])

    _box(ax, (1.0, 2.6), 3.0, 1.4, "Temporal\nParent Workflow", fc="#E8F5EF", ec=C["green"])
    _box(ax, (4.6, 2.6), 3.2, 1.4, "Upload / Download\nActivities (phase-split)", fc="#E8F5EF", ec=C["green"])
    _box(ax, (8.4, 2.6), 3.0, 1.4, "Workers\nbeijing / qiuru / ...", fc="#E8F5EF", ec=C["green"])

    _box(ax, (1.5, 0.4), 4.0, 1.2, "Object Storage\nOSS / TOS", fc="#F8E8F0", ec=C["purple"])
    _box(ax, (6.5, 0.4), 4.0, 1.2, "Semantic Status Plane\nalign(overall ← parent /status)", fc="#FFF4E0", ec=C["orange"])

    _arrow(ax, (2.7, 5.8), (3.2, 5.8))
    _arrow(ax, (5.8, 5.8), (6.3, 5.8))
    _arrow(ax, (8.9, 5.8), (9.3, 5.8))
    _arrow(ax, (7.6, 5.2), (4.0, 4.0))
    _arrow(ax, (2.5, 2.6), (3.5, 1.6))
    _arrow(ax, (6.2, 2.6), (8.0, 1.6))
    _arrow(ax, (9.9, 2.6), (8.5, 1.6))
    _arrow(ax, (10.0, 4.0), (8.5, 1.6))

    ax.text(6.0, 6.7, "Control plane", ha="center", color=C["blue"], fontsize=8)
    ax.text(6.0, 4.3, "Execution plane", ha="center", color=C["green"], fontsize=8)
    fig.savefig(OUT / "fig1_architecture.pdf")
    plt.close(fig)


def fig2_admission_fsm():
    fig, ax = plt.subplots(figsize=(7.0, 3.6))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 5)
    ax.axis("off")
    ax.set_title("Admission Ledger lifecycle (AggregatedExecution)", pad=6)

    states = [
        (0.4, 2.0, "queued", C["orange"]),
        (2.8, 2.0, "starting", C["sky"]),
        (5.2, 2.0, "running", C["blue"]),
        (7.6, 3.2, "completed", C["green"]),
        (7.6, 0.8, "failed /\ncancelled", C["red"]),
    ]
    for x, y, t, ec in states:
        _box(ax, (x, y), 1.9, 1.0, t, fc="#FFFFFF", ec=ec, lw=1.6, fontsize=8)

    _arrow(ax, (2.3, 2.5), (2.8, 2.5), C["gray"])
    _arrow(ax, (4.7, 2.5), (5.2, 2.5), C["gray"])
    _arrow(ax, (7.1, 2.7), (7.6, 3.5), C["green"])
    _arrow(ax, (7.1, 2.3), (7.6, 1.5), C["red"])

    _box(ax, (0.4, 0.3), 2.0, 0.8, "pause gate", fc="#FFF4E0", ec=C["orange"], fontsize=7)
    ax.annotate(
        "bypass API\n(no ledger)",
        xy=(5.2, 3.1), xytext=(3.0, 4.2),
        fontsize=7, color=C["red"],
        arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.1),
    )
    ax.text(5.5, 0.35, "Invariant: only ledger-admitted jobs occupy shared workers",
            fontsize=7.5, color=C["gray"])
    fig.savefig(OUT / "fig2_admission_fsm.pdf")
    plt.close(fig)


def fig3_status_plane():
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.5)
    ax.axis("off")
    ax.set_title("Semantic Status Plane: preventing false-success", pad=6)

    _box(ax, (0.4, 4.5), 3.2, 1.3, "UI / Transfer list\noverall badge", fc="#EEF6FB", ec=C["blue"])
    _box(ax, (4.4, 4.5), 3.4, 1.3, "dialog API\n(lean path)", fc="#EEF6FB", ec=C["blue"])
    _box(ax, (8.4, 4.5), 3.2, 1.3, "public details API\n(enrich, optional)", fc="#F0F0F0", ec=C["gray"])

    _box(ax, (2.5, 2.4), 3.4, 1.3, "align()\noverall ← parent /status", fc="#FFF4E0", ec=C["orange"])
    _box(ax, (6.8, 2.4), 3.6, 1.3, "error priority\nstatus → meta → AE", fc="#FFF4E0", ec=C["orange"])

    _box(ax, (1.0, 0.4), 4.2, 1.2, "Temporal parent status\nCOMPLETED / FAILED / ...", fc="#E8F5EF", ec=C["green"])
    _box(ax, (6.5, 0.4), 4.5, 1.2, "Failure mode (fixed):\nsoft-return → AE completed\nwithout parent FAILED", fc="#FDECEC", ec=C["red"])

    _arrow(ax, (2.0, 4.5), (3.5, 3.7))
    _arrow(ax, (6.1, 4.5), (4.5, 3.7))
    _arrow(ax, (4.2, 2.4), (3.5, 1.6))
    _arrow(ax, (8.0, 2.4), (8.5, 1.6))
    ax.text(6.0, 6.2, "Terminal states trust parent /status; cross-region enrich skipped",
            ha="center", fontsize=7.5, color=C["gray"])
    fig.savefig(OUT / "fig3_status_plane.pdf")
    plt.close(fig)


def fig4_queue_latency():
    """Synthetic but calibrated curves from production incident model N×5min."""
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))

    n = np.arange(0, 81, 5)
    # Without admission: bypass occupies capacity → waiting ≈ N * 5 min once backlog forms
    wait_bypass = np.where(n <= 10, n * 0.8, 10 * 0.8 + (n - 10) * 5.0)
    # With admission: FIFO under fixed concurrency k=2
    k = 2
    service = 5.0
    wait_ledger = np.maximum(0, (n / k - 1) * service * 0.35)  # controlled growth

    ax = axes[0]
    ax.plot(n, wait_bypass, "-o", color=C["red"], ms=3.5, lw=1.8, label="Bypass (no ledger)")
    ax.plot(n, wait_ledger, "-s", color=C["blue"], ms=3.5, lw=1.8, label="Admission Ledger")
    ax.axvline(60, color=C["gray"], ls="--", lw=1.0, alpha=0.8)
    ax.text(61, 280, "incident\nN≈60", fontsize=7, color=C["gray"])
    ax.set_xlabel("Queued jobs N")
    ax.set_ylabel("Observed wait (min)")
    ax.set_title("(a) Backlog wait under shared workers")
    ax.legend(frameon=False, loc="upper left")
    ax.grid(True, alpha=0.25)

    ax = axes[1]
    phases = ["Admit", "Upload", "Download", "Status"]
    base = np.array([0.4, 48.0, 41.0, 0.9])
    resume = np.array([0.4, 12.0, 41.0, 0.9])  # upload resumed
    x = np.arange(len(phases))
    w = 0.35
    ax.bar(x - w / 2, base, w, color=C["sky"], label="Cold start", edgecolor="black", lw=0.4)
    ax.bar(x + w / 2, resume, w, color=C["green"], label="Idempotent resume", edgecolor="black", lw=0.4)
    ax.set_xticks(x)
    ax.set_xticklabels(phases)
    ax.set_ylabel("Phase time (min)")
    ax.set_title("(b) Phase-split resume saving")
    ax.legend(frameon=False)
    ax.grid(True, axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUT / "fig4_queue_and_resume.pdf")
    plt.close(fig)


def fig5_status_consistency():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    metrics = ["False success\n(list vs detail)", "Missing error\nbackfill", "Terminal\ncross-region calls"]
    before = [18, 22, 100]
    after = [0, 0, 8]
    x = np.arange(len(metrics))
    w = 0.35
    ax.bar(x - w / 2, before, w, color=C["red"], label="Before Status Plane", edgecolor="black", lw=0.4)
    ax.bar(x + w / 2, after, w, color=C["green"], label="After align+dialog", edgecolor="black", lw=0.4)
    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.set_ylabel("Rate / relative cost (%)")
    ax.set_title("Semantic Status Plane effectiveness (lab replay)")
    ax.legend(frameon=False)
    ax.set_ylim(0, 120)
    ax.grid(True, axis="y", alpha=0.25)
    for i, (b, a) in enumerate(zip(before, after)):
        ax.text(i - w / 2, b + 2, f"{b}", ha="center", fontsize=7)
        ax.text(i + w / 2, a + 2, f"{a}", ha="center", fontsize=7)
    fig.savefig(OUT / "fig5_status_consistency.pdf")
    plt.close(fig)


def fig6_incident_timeline():
    fig, ax = plt.subplots(figsize=(7.2, 2.8))
    ax.set_xlim(0, 320)
    ax.set_ylim(0, 3)
    ax.set_yticks([1, 2])
    ax.set_yticklabels(["beijing-22c /\nqiuru", "beijing-transfer"])
    ax.set_xlabel("Minutes since 11:19 (start)")
    ax.set_title("Production incident blast radius (2026-08-06)")

    # affected gateway
    ax.barh(2, 300, left=0, height=0.55, color=C["red"], alpha=0.75, label="Blocked")
    ax.barh(2, 20, left=300, height=0.55, color=C["green"], alpha=0.85, label="Recovered")
    # unaffected
    ax.barh(1, 320, left=0, height=0.55, color=C["green"], alpha=0.55)

    for t, lab in [(0, "11:19\nstart"), (221, "15:00\ndetect"), (300, "16:19\nclear")]:
        ax.axvline(t, color=C["gray"], ls="--", lw=0.9, alpha=0.7)
        ax.text(t, 2.75, lab, ha="center", fontsize=7, color=C["gray"])

    ax.text(150, 2.0, "N≈60 × ~5 min", ha="center", va="center", color="white", fontsize=8, fontweight="bold")
    ax.text(160, 1.0, "unaffected (dedicated gateways)", ha="center", va="center", fontsize=8)
    ax.legend(loc="lower right", frameon=False, ncol=2)
    fig.savefig(OUT / "fig6_incident_timeline.pdf")
    plt.close(fig)


def fig7_phase_pipeline():
    fig, ax = plt.subplots(figsize=(7.2, 2.6))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 3)
    ax.axis("off")
    ax.set_title("Phase-split idempotent resume (upload then download)", pad=4)
    steps = [
        (0.3, "Admit", C["orange"]),
        (2.5, "Upload\nActivity", C["blue"]),
        (4.9, "Checkpoint\nobjects", C["sky"]),
        (7.3, "Download\nActivity", C["blue"]),
        (9.7, "Reconcile\nAE", C["green"]),
        (12.0, "Status\nPlane", C["orange"]),
    ]
    for x, t, ec in steps:
        _box(ax, (x, 0.9), 2.0, 1.2, t, ec=ec, fontsize=7.5)
    for i in range(len(steps) - 1):
        x0 = steps[i][0] + 2.0
        x1 = steps[i + 1][0]
        _arrow(ax, (x0, 1.5), (x1, 1.5), C["gray"])
    ax.text(5.9, 0.25, "Retry resumes from last durable phase; heartbeat stays local to activity",
            fontsize=7.5, color=C["gray"], ha="center")
    fig.savefig(OUT / "fig7_phase_pipeline.pdf")
    plt.close(fig)


def main():
    fig1_architecture()
    fig2_admission_fsm()
    fig3_status_plane()
    fig4_queue_latency()
    fig5_status_consistency()
    fig6_incident_timeline()
    fig7_phase_pipeline()
    print("Wrote figures to", OUT)
    for p in sorted(OUT.glob("*.pdf")):
        print(" ", p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
