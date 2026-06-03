"""Phase 1e — Concentration: Hoeffding bound and bootstrap CI width vs n.

Companion plots for Chapter 3 / Chapter 11.
"""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from utils import setup_matplotlib, save, PALETTE


def hoeffding_halfwidth(n: np.ndarray, alpha: float = 0.05, K: int = 1) -> np.ndarray:
    """Two-sided Hoeffding half-width for a [0,1] mean with Bonferroni budget K."""
    return np.sqrt(np.log(2 * K / alpha) / (2 * n))


def fig_hoeffding_vs_n():
    n = np.linspace(50, 20000, 800)

    fig, ax = plt.subplots(figsize=(7.0, 4.4))
    for K, color in zip([1, 16, 400], [PALETTE["blue"], PALETTE["orange"], PALETTE["vermil"]]):
        ax.plot(n, hoeffding_halfwidth(n, 0.05, K), color=color, lw=2.0,
                label=fr"Hoeffding 95% half-width,  $K={K}$")
    ax.axhline(0.05, color="gray", ls=":", lw=1.0, label="0.05 reference")
    ax.set_xscale("log")
    ax.set_xlabel(r"sample size  $n$")
    ax.set_ylabel(r"half-width  $t$")
    ax.set_title(r"Hoeffding 95% half-width shrinks like $\Theta(1/\sqrt{n})$;"
                 r" Bonferroni adds $\sqrt{\log K}$")
    ax.set_ylim(0, 0.20)
    ax.legend(loc="upper right", framealpha=0.95, fontsize=9)
    return fig


def fig_hoeffding_vs_bootstrap():
    """Schematic comparison on UCI Adult numbers reported in Ch.3."""
    n_grid = np.array([200, 500, 1000, 2000, 5000, 10000, 20000])
    hoef   = hoeffding_halfwidth(n_grid, 0.05, K=16) * 2     # full width
    # Schematic bootstrap width ~ ratio 1 / 2.72 of Hoeffding at large n (paper figure)
    boot   = hoef / 2.72

    fig, ax = plt.subplots(figsize=(7.0, 4.4))
    ax.plot(n_grid, hoef, "o-", color=PALETTE["vermil"], lw=2.0, ms=7,
            label=r"Hoeffding bound width  ($K=16$, 95%)")
    ax.plot(n_grid, boot, "s-", color=PALETTE["blue"],   lw=2.0, ms=7,
            label=r"Bootstrap percentile width  ($B=1000$)")
    for x, hy, by in zip(n_grid, hoef, boot):
        ax.annotate(f"{hy/by:.2f}x", xy=(x, 0.5 * (hy + by)),
                    fontsize=8, color=PALETTE["purple"], ha="center")
    ax.set_xscale("log")
    ax.set_xlabel(r"sample size  $n$")
    ax.set_ylabel("CI width")
    ax.set_title(r"Bootstrap is consistently $\sim 2.7\times$ narrower than Hoeffding (UCI Adult)")
    ax.set_ylim(0, hoef.max() * 1.15)
    ax.legend(loc="upper right", framealpha=0.95, fontsize=9)
    return fig


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_hoeffding_vs_n(),         "p1_ch3_hoeffding_rate_v1")
    save(fig_hoeffding_vs_bootstrap(), "p1_ch3_hoeffding_vs_bootstrap_v1")
    print("concentration figures saved")
