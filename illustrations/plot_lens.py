"""Phase 1b — The Achievable Lens (centrepiece figure of Part 2).

Plots the (epsilon, H) region with:
  - lower boundary: Fano curve eps = H_bin_inv(H)  (convex)
  - upper boundary: Hellman-Raviv line eps = H/2   (linear)
  - shaded interior  = achievable region (Feder-Merhav)
  - witness families on each boundary
  - income partition point inside
  - max-width point at e* = 1/5
"""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from utils import (
    setup_matplotlib, save, H_bin, H_bin_inv,
    COLOR_FANO, COLOR_HR, COLOR_HIGHLT, COLOR_ACCENT, PALETTE,
)


def fig_lens():
    h = np.linspace(0.0, 1.0, 801)
    lo = H_bin_inv(h)
    up = 0.5 * h

    fig, ax = plt.subplots(figsize=(7.4, 5.2))

    # Lens interior
    ax.fill_between(h, lo, up, color=PALETTE["yellow"], alpha=0.32,
                    label="achievable region  $\\widetilde A_2$")

    # Boundaries
    ax.plot(h, lo, color=COLOR_FANO, lw=2.4,
            label=r"Fano:  $\varepsilon = H_{\mathrm{bin}}^{-1}(H)$")
    ax.plot(h, up, color=COLOR_HR,   lw=2.4,
            label=r"Hellman-Raviv:  $\varepsilon = H/2$")

    # Witness families (sampled)
    # Fano witness Pi^F_eps: single-cell partition with fraction eps of ones
    eps_F = np.linspace(0.02, 0.5, 18)
    H_F   = H_bin(eps_F)
    ax.plot(H_F, eps_F, "o", color=COLOR_FANO, ms=5.5, mfc="white", mew=1.4,
            label=r"Fano witnesses $\Pi^{\mathrm{F}}_\varepsilon$")

    # Hellman-Raviv witness Pi^HR_alpha:
    # one pure cell + one fair-coin cell of mass alpha  -> (eps, H) = (alpha/2, alpha)
    alpha = np.linspace(0.05, 1.0, 18)
    ax.plot(alpha, alpha / 2, "s", color=COLOR_HR, ms=5.5, mfc="white", mew=1.4,
            label=r"HR witnesses $\Pi^{\mathrm{HR}}_\alpha$")

    # Income partition reference point
    H_inc, e_inc = 0.724, 0.250
    ax.plot(H_inc, e_inc, "*", color=COLOR_ACCENT, ms=18, mec="black", mew=0.8,
            zorder=5, label=fr"Income partition  $(H,\varepsilon^\star)=({H_inc},{e_inc})$")

    # Max-width point: e* = 1/5, H* = H_bin(1/5)
    H_star, e_star = float(H_bin(0.2)), 0.2
    w_star = 0.5 * H_star - e_star
    ax.plot([H_star, H_star], [e_star, 0.5 * H_star],
            color=COLOR_HIGHLT, lw=3.2, solid_capstyle="round", zorder=4)
    ax.plot(H_star, e_star,        "o", color=COLOR_HIGHLT, ms=8, zorder=5)
    ax.plot(H_star, 0.5 * H_star,  "o", color=COLOR_HIGHLT, ms=8, zorder=5)
    ax.annotate(rf"max width  $w^\star = \frac{{1}}{{2}} H_{{\mathrm{{bin}}}}(1/5)-1/5 \approx {w_star:.4f}$"
                + f"\nat  $H^\\star\\approx{H_star:.3f},\\ e^\\star=1/5$",
                xy=(H_star, e_star + 0.5 * (0.5 * H_star - e_star)),
                xytext=(0.30, 0.46),
                fontsize=9, color=COLOR_HIGHLT,
                arrowprops=dict(arrowstyle="->", color=COLOR_HIGHLT, lw=0.8))

    ax.set_xlabel(r"conditional entropy  $H = H(f \mid \Pi)$  (bits)")
    ax.set_ylabel(r"Bayes error  $\varepsilon^\star_\Pi$")
    ax.set_title(r"The Achievable Lens  $\widetilde A_2$  (Theorem 1 + Feder-Merhav)")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 0.55)
    ax.legend(loc="upper left", framealpha=0.92, fontsize=8.5)
    return fig


def fig_lens_with_bracket_slice():
    """Companion: a horizontal slice at fixed H showing the bracket as an interval."""
    h = np.linspace(0.0, 1.0, 801)
    lo = H_bin_inv(h); up = 0.5 * h

    fig, ax = plt.subplots(figsize=(7.4, 5.2))
    ax.fill_between(h, lo, up, color=PALETTE["yellow"], alpha=0.32)
    ax.plot(h, lo, color=COLOR_FANO, lw=2.0)
    ax.plot(h, up, color=COLOR_HR,   lw=2.0)

    # Horizontal slice at H = H_inc
    H0 = 0.724
    L  = float(H_bin_inv(H0))
    U  = 0.5 * H0
    ax.axvline(H0, color="gray", lw=0.8, ls=":")
    ax.plot([H0, H0], [L, U], color=COLOR_HIGHLT, lw=4.0, solid_capstyle="round",
            label=fr"bracket at $H={H0}$:  $[{L:.3f},\,{U:.3f}]$  width$={U-L:.3f}$")
    ax.plot(H0, L, "o", color=COLOR_FANO, ms=8)
    ax.plot(H0, U, "o", color=COLOR_HR,   ms=8)
    ax.plot(H0, 0.250, "*", color=COLOR_ACCENT, ms=18, mec="black", mew=0.8,
            label=r"Income $\varepsilon^\star=0.250$")

    ax.annotate("Fano endpoint", xy=(H0, L), xytext=(H0 - 0.18, L - 0.05),
                fontsize=9, color=COLOR_FANO,
                arrowprops=dict(arrowstyle="->", color=COLOR_FANO, lw=0.8))
    ax.annotate("HR endpoint",   xy=(H0, U), xytext=(H0 + 0.05, U + 0.04),
                fontsize=9, color=COLOR_HR,
                arrowprops=dict(arrowstyle="->", color=COLOR_HR, lw=0.8))

    ax.set_xlabel(r"$H(f \mid \Pi)$  (bits)")
    ax.set_ylabel(r"$\varepsilon^\star_\Pi$")
    ax.set_title(r"Bracket = vertical slice of the lens at fixed $H$")
    ax.set_xlim(0, 1); ax.set_ylim(0, 0.55)
    ax.legend(loc="upper left", framealpha=0.92, fontsize=9)
    return fig


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_lens(),                    "p2_ch5_achievable_lens_v1")
    save(fig_lens_with_bracket_slice(), "p2_ch5_bracket_slice_v1")
    print("lens figures saved")
