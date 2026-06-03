"""Phase 1f + Phase 2 — Tower rule (cost of coarsening) and distribution heatmaps."""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

from utils import (
    setup_matplotlib, save, H_bin,
    COLOR_FANO, COLOR_HR, COLOR_HIGHLT, COLOR_ACCENT, PALETTE,
)


# ---------------------------------------------------------------------------
# Income joint distribution (Ch.1 Table 1.1)
# ---------------------------------------------------------------------------
INCOME = np.array([
    [0.32, 0.04],   # HS
    [0.28, 0.07],   # Some-College
    [0.14, 0.15],   # College+
])
INCOME_ROWS = ["HS",  "Some-College",  "College+"]
INCOME_COLS = [r"$Y=0$  (≤50K)", r"$Y=1$  (>50K)"]


# ---------------------------------------------------------------------------
# Traffic joint distribution (Ch.1 Table 1.2)  — 5x4 placeholder consistent with text
# ---------------------------------------------------------------------------
TRAFFIC = np.array([
    [0.10, 0.00, 0.00, 0.00],   # Q=0
    [0.15, 0.05, 0.00, 0.00],   # Q=1
    [0.05, 0.15, 0.05, 0.00],   # Q=2
    [0.00, 0.10, 0.10, 0.05],   # Q=3
    [0.00, 0.02, 0.08, 0.10],   # Q=4+
])
TRAFFIC_ROWS = ["Q=0", "Q=1", "Q=2", "Q=3", "Q=4+"]
TRAFFIC_COLS = ["W=0", "W=1", "W=2", "W=3"]


# ---------------------------------------------------------------------------
# Heatmap helper
# ---------------------------------------------------------------------------
def heatmap_with_marginals(joint, rows, cols, title, fname):
    pE = joint.sum(axis=1)        # row marginal
    pY = joint.sum(axis=0)        # col marginal

    fig = plt.figure(figsize=(7.6, 5.4))
    gs = fig.add_gridspec(2, 2, width_ratios=[5, 1], height_ratios=[1, 5],
                          hspace=0.05, wspace=0.05)
    ax_top   = fig.add_subplot(gs[0, 0])
    ax_main  = fig.add_subplot(gs[1, 0])
    ax_right = fig.add_subplot(gs[1, 1])

    cmap = mcolors.LinearSegmentedColormap.from_list(
        "warm", ["#FFFFFF", PALETTE["yellow"], PALETTE["orange"], PALETTE["vermil"]]
    )
    im = ax_main.imshow(joint, aspect="auto", cmap=cmap,
                        vmin=0, vmax=float(joint.max()))
    for i in range(joint.shape[0]):
        for j in range(joint.shape[1]):
            ax_main.text(j, i, f"{joint[i, j]:.2f}",
                         ha="center", va="center", fontsize=10, color="black")
    ax_main.set_xticks(range(len(cols)), cols, fontsize=10)
    ax_main.set_yticks(range(len(rows)), rows, fontsize=10)
    ax_main.set_xlabel("")
    ax_main.grid(False)

    # Top: column marginals
    ax_top.bar(range(len(cols)), pY, color=PALETTE["blue"], alpha=0.85)
    for j, v in enumerate(pY):
        ax_top.text(j, v + 0.01, f"{v:.2f}", ha="center", fontsize=9)
    ax_top.set_xlim(-0.5, len(cols) - 0.5)
    ax_top.set_xticks([])
    ax_top.set_ylabel(r"$p_Y$", fontsize=10)
    ax_top.set_title(title, fontsize=12)
    ax_top.grid(False)

    # Right: row marginals
    ax_right.barh(range(len(rows)), pE, color=PALETTE["green"], alpha=0.85)
    for i, v in enumerate(pE):
        ax_right.text(v + 0.005, i, f"{v:.2f}", va="center", fontsize=9)
    ax_right.set_ylim(len(rows) - 0.5, -0.5)
    ax_right.set_yticks([])
    ax_right.set_xlabel(r"$p_E$", fontsize=10)
    ax_right.grid(False)

    return fig


def fig_income_heatmap():
    return heatmap_with_marginals(INCOME, INCOME_ROWS, INCOME_COLS,
                                   "UCI Adult — joint distribution of (Education, Income)",
                                   "")


def fig_traffic_heatmap():
    return heatmap_with_marginals(TRAFFIC, TRAFFIC_ROWS, TRAFFIC_COLS,
                                   "Traffic queue — joint distribution of (Q, W)",
                                   "")


# ---------------------------------------------------------------------------
# Conditional entropy decomposition  (Ch.4)
# ---------------------------------------------------------------------------
def fig_cond_entropy_decomposition():
    """Stacked-bar of q_C * H_bin(P_C) per cell; total = H(f|Pi)."""
    pE  = INCOME.sum(axis=1)
    PC  = INCOME[:, 1] / pE          # cell posterior P(Y=1 | E=c)
    HC  = H_bin(PC)
    contribs = pE * HC               # contributions to H(f|Pi)
    total = float(contribs.sum())

    fig, ax = plt.subplots(figsize=(7.4, 4.4))
    colors = [PALETTE["blue"], PALETTE["orange"], PALETTE["vermil"]]
    bottom = 0
    for i, c in enumerate(contribs):
        ax.bar(0, c, bottom=bottom, color=colors[i], edgecolor="white", lw=1.5,
               label=fr"{INCOME_ROWS[i]}:  $q_C={pE[i]:.2f},\ P_C={PC[i]:.3f},\ H_{{\rm bin}}={HC[i]:.3f}$")
        ax.text(0, bottom + c / 2,
                f"{INCOME_ROWS[i]}\n{c:.3f} bits",
                ha="center", va="center", fontsize=9, color="white", fontweight="bold")
        bottom += c

    ax.axhline(total, color="black", ls="--", lw=1.0)
    ax.text(0.55, total, f"  total $H(f\\mid\\Pi) = {total:.3f}$ bits",
            va="center", fontsize=10, fontweight="bold")
    # Reference: H(Y) alone
    HY = float(H_bin(INCOME.sum(axis=0)[1]))
    ax.axhline(HY, color=COLOR_FANO, ls=":", lw=1.0)
    ax.text(0.55, HY, fr"  $H(Y) = {HY:.3f}$ bits  (prior)", va="center",
            fontsize=10, color=COLOR_FANO)

    ax.set_xlim(-0.6, 1.6)
    ax.set_ylim(0, max(HY, total) * 1.15)
    ax.set_xticks([])
    ax.set_ylabel("bits")
    ax.set_title(r"Conditional entropy decomposition  $H(f\mid\Pi) = \sum_C q_C\,H_{\rm bin}(P_C)$"
                 + f"\nMutual information  $I(Y;E) = H(Y) - H(f\\mid\\Pi) = {HY - total:.3f}$ bits")
    ax.legend(loc="upper right", framealpha=0.95, fontsize=8.5)
    return fig


# ---------------------------------------------------------------------------
# Tower rule  /  cost of coarsening  (Ch.2)
# ---------------------------------------------------------------------------
def fig_tower_rule():
    pE = INCOME.sum(axis=1)
    PC = INCOME[:, 1] / pE          # E[Y | E=c]
    EY = float((pE * PC).sum())     # tower:  E[Y] = sum_c p(c) E[Y|c]

    fig, ax = plt.subplots(figsize=(7.4, 4.4))
    bars = ax.bar(INCOME_ROWS, PC,
                  color=[PALETTE["blue"], PALETTE["orange"], PALETTE["vermil"]],
                  edgecolor="black", alpha=0.85)
    # Annotate each cell with its mass q_C
    for b, q, p in zip(bars, pE, PC):
        ax.text(b.get_x() + b.get_width() / 2, p + 0.02,
                f"$P_C = {p:.3f}$\n($q_C = {q:.2f}$)",
                ha="center", fontsize=9)
    ax.axhline(EY, color="black", ls="--", lw=1.2,
               label=fr"$\mathbb{{E}}[Y] = \sum_c q_C P_C = {EY:.3f}$  (tower rule)")
    ax.axhline(0.5, color=COLOR_HIGHLT, ls=":", lw=1.0,
               label=r"majority-rule threshold $\frac{1}{2}$")
    ax.set_ylabel(r"cell posterior  $P_C = \Pr[Y{=}1\mid E{=}c]$")
    ax.set_title(r"Tower rule on Income: $\mathbb{E}[Y] = \mathbb{E}[\mathbb{E}[Y\mid E]]$")
    ax.set_ylim(0, 0.7)
    ax.legend(loc="upper left", framealpha=0.95, fontsize=9)
    return fig


def fig_cost_of_coarsening():
    """Per-point predictions (10% error) vs cell-constant (42%) — Ch.2 corrected example."""
    fig, ax = plt.subplots(figsize=(7.0, 4.4))
    # Conceptual: bucket of size 1 with mixed posteriors {0.90, 0.10}
    # individual error = 0.10, cell-constant error = 0.42
    labels = ["per-point predictor\n(uses full feature)",
              "cell-constant predictor\n(uses partition only)"]
    err    = [0.10, 0.42]
    colors = [PALETTE["green"], PALETTE["vermil"]]
    bars = ax.bar(labels, err, color=colors, edgecolor="black", alpha=0.9)
    for b, e in zip(bars, err):
        ax.text(b.get_x() + b.get_width() / 2, e + 0.012, f"{e:.2%}",
                ha="center", fontsize=11, fontweight="bold")
    ax.set_ylim(0, 0.55)
    ax.set_ylabel("Bayes error")
    ax.set_title("Cost of coarsening: 60% with posterior 0.90, 40% with 0.10\n"
                 r"$\varepsilon_{\rm fine} = 0.10$, $\varepsilon^\star_\Pi = 0.42$"
                 + "  —  more than 4× worse")
    return fig


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_income_heatmap(),              "p1_ch1_income_joint_v1")
    save(fig_traffic_heatmap(),             "p1_ch1_traffic_joint_v1")
    save(fig_cond_entropy_decomposition(),  "p2_ch4_cond_entropy_decomp_v1")
    save(fig_tower_rule(),                  "p1_ch2_tower_rule_v1")
    save(fig_cost_of_coarsening(),          "p1_ch2_cost_of_coarsening_v1")
    print("distribution + tower figures saved")
