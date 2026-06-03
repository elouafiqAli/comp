"""Phase 1c — Bracket width w(H) = H/2 - H_bin_inv(H).

Single-peaked at H* = H_bin(1/5) ~ 0.722, max w* ~ 0.1610.
Includes a counterexample showing refinement can WIDEN the bracket.
"""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from utils import (
    setup_matplotlib, save, H_bin, H_bin_inv, bracket_width,
    COLOR_FANO, COLOR_HR, COLOR_HIGHLT, COLOR_ACCENT, PALETTE,
)


def fig_width_function():
    h = np.linspace(1e-6, 1 - 1e-6, 801)
    w = bracket_width(h)

    H_star = float(H_bin(0.2))                # ~ 0.7219
    w_star = float(bracket_width(H_star))     # ~ 0.1610

    fig, ax = plt.subplots(figsize=(7.0, 4.4))
    ax.fill_between(h, 0, w, color=PALETTE["yellow"], alpha=0.35)
    ax.plot(h, w, color="black", lw=2.4, label=r"$w(H) = H/2 - H_{\mathrm{bin}}^{-1}(H)$")

    ax.axvline(H_star, color=COLOR_HIGHLT, lw=1.0, ls=":")
    ax.plot(H_star, w_star, "o", color=COLOR_HIGHLT, ms=10, mec="black", mew=0.8, zorder=5)
    ax.annotate(rf"$H^\star \approx {H_star:.4f}$"+"\n"+rf"$w^\star \approx {w_star:.4f}$",
                xy=(H_star, w_star),
                xytext=(H_star + 0.05, w_star + 0.012),
                fontsize=10, color=COLOR_HIGHLT,
                arrowprops=dict(arrowstyle="->", color=COLOR_HIGHLT, lw=0.8))

    # Tangent direction annotations
    ax.annotate(r"rising  ($w'(0^+) = 1/2$)",
                xy=(0.18, bracket_width(0.18)), xytext=(0.02, 0.155),
                fontsize=9, color=COLOR_FANO,
                arrowprops=dict(arrowstyle="->", color=COLOR_FANO, lw=0.8))
    ax.annotate(r"falling  ($w'(1) = -\infty$)",
                xy=(0.93, bracket_width(0.93)), xytext=(0.72, 0.018),
                fontsize=9, color=COLOR_HR,
                arrowprops=dict(arrowstyle="->", color=COLOR_HR, lw=0.8))

    ax.set_xlabel(r"$H = H(f \mid \Pi)$  (bits)")
    ax.set_ylabel(r"bracket width  $w(H)$")
    ax.set_title(r"Bracket width is single-peaked, not monotone")
    ax.set_xlim(0, 1); ax.set_ylim(0, 0.18)
    ax.legend(loc="upper right", framealpha=0.95)
    return fig


def fig_counterexample():
    """Refinement can WIDEN the bracket — explicit two-point demo from Ch.10."""
    h = np.linspace(1e-6, 1 - 1e-6, 801)
    w = bracket_width(h)

    # Coarse  Pi : single cell, 6/20 ones -> p = 0.30
    H_coarse = float(H_bin(0.30))
    w_coarse = float(bracket_width(H_coarse))
    # Refined Pi': two cells of equal mass, A: 4/10 ones, B: 2/10 ones
    H_ref = 0.5 * float(H_bin(0.4)) + 0.5 * float(H_bin(0.2))
    w_ref = float(bracket_width(H_ref))

    fig, ax = plt.subplots(figsize=(7.0, 4.4))
    ax.plot(h, w, color="black", lw=2.0)
    ax.fill_between(h, 0, w, color=PALETTE["yellow"], alpha=0.22)

    ax.plot(H_coarse, w_coarse, "o", color=COLOR_HR, ms=11, zorder=5,
            label=fr"coarse $\Pi$: $H={H_coarse:.3f},\ w={w_coarse:.4f}$")
    ax.plot(H_ref,    w_ref,    "s", color=COLOR_ACCENT, ms=11, zorder=5,
            label=fr"refined $\Pi'$: $H={H_ref:.3f},\ w={w_ref:.4f}$")
    # Arrow from coarse to refined
    ax.annotate("", xy=(H_ref, w_ref), xytext=(H_coarse, w_coarse),
                arrowprops=dict(arrowstyle="->", color=COLOR_HIGHLT, lw=2.0))
    ax.text(0.5 * (H_coarse + H_ref), 0.5 * (w_coarse + w_ref) + 0.008,
            "refinement\n($H$ \u2193 but $w$ \u2191)",
            ha="center", fontsize=9, color=COLOR_HIGHLT)

    ax.set_xlabel(r"$H(f \mid \Pi)$  (bits)")
    ax.set_ylabel(r"$w(H)$")
    ax.set_title("Counterexample: refining "
                 r"$\Pi \to \Pi'$ lowers $H$ but $\it{widens}$ the bracket")
    ax.set_xlim(0, 1); ax.set_ylim(0, 0.18)
    ax.legend(loc="upper right", framealpha=0.95, fontsize=9)
    return fig


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_width_function(),  "p2_ch6_width_function_v1")
    save(fig_counterexample(),  "p2_ch10_refinement_widens_v1")
    print("width figures saved")
