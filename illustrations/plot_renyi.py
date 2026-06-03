"""Phase 1d — Rényi entropy family on a sample distribution.

Shows R_alpha as a function of alpha for a tilted Bernoulli, plus the named
members:  R_0 (Hartley) >= H (Shannon) >= R_2 (collision) >= R_inf (min-entropy).
"""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from utils import setup_matplotlib, save, PALETTE


def renyi(p_vec: np.ndarray, alpha: float) -> float:
    p = p_vec[p_vec > 0]
    if np.isinf(alpha):
        return float(-np.log2(p.max()))
    if abs(alpha - 1.0) < 1e-9:
        return float(-np.sum(p * np.log2(p)))
    if abs(alpha) < 1e-9:
        return float(np.log2(len(p)))
    return float((1.0 / (1.0 - alpha)) * np.log2(np.sum(p ** alpha)))


def fig_renyi_curve():
    # Choose a skewed 4-outcome distribution; clearly separates all four members
    p = np.array([0.55, 0.25, 0.15, 0.05])

    alphas = np.concatenate([
        np.linspace(0.02, 0.98, 60),
        np.linspace(1.02, 8.0, 120),
    ])
    R = np.array([renyi(p, a) for a in alphas])

    R0   = renyi(p, 0.0)
    Rh   = renyi(p, 1.0)
    R2   = renyi(p, 2.0)
    Rinf = renyi(p, np.inf)

    fig, ax = plt.subplots(figsize=(7.0, 4.4))
    ax.plot(alphas, R, color="black", lw=2.2, label=r"$R_\alpha(X)$")
    # Continuity points
    ax.plot([1], [Rh], "o", color=PALETTE["blue"], ms=8, zorder=5)
    ax.plot([2], [R2], "s", color=PALETTE["vermil"], ms=8, zorder=5)
    # Horizontal asymptotes
    ax.axhline(R0,   color=PALETTE["green"],   ls="--", lw=1.2,
               label=rf"$R_0 = \log_2 |{{\rm supp}}| = {R0:.3f}$  (Hartley)")
    ax.axhline(Rinf, color=PALETTE["purple"], ls="--", lw=1.2,
               label=rf"$R_\infty = -\log_2 \max p = {Rinf:.3f}$  (min-entropy)")
    ax.annotate(rf"$H(X) = {Rh:.3f}$  (Shannon)",
                xy=(1, Rh), xytext=(1.2, Rh + 0.15),
                fontsize=9, color=PALETTE["blue"],
                arrowprops=dict(arrowstyle="->", color=PALETTE["blue"], lw=0.8))
    ax.annotate(rf"$R_2 = {R2:.3f}$  (collision)",
                xy=(2, R2), xytext=(2.3, R2 + 0.15),
                fontsize=9, color=PALETTE["vermil"],
                arrowprops=dict(arrowstyle="->", color=PALETTE["vermil"], lw=0.8))

    ax.set_xlabel(r"order  $\alpha$")
    ax.set_ylabel("bits")
    ax.set_title(
        r"Rényi family $R_\alpha$ on $p=(0.55,0.25,0.15,0.05)$:"
        r"  $R_0 \geq H \geq R_2 \geq R_\infty$"
    )
    ax.set_xlim(0, 8)
    ax.set_ylim(0, R0 + 0.2)
    ax.legend(loc="upper right", framealpha=0.95, fontsize=9)
    return fig


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_renyi_curve(), "p2_ch4_renyi_family_v1")
    print("renyi figure saved")
