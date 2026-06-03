"""Phase 1a — Binary entropy H_bin(p), plus Jensen, Hellman-Raviv, Fano overlays.

Two figures:
  fig01_entropy_main.png  — H_bin with min(p,1-p) and H/2 overlays
  fig02_jensen_chord.png  — H_bin with chord visualising Jensen's inequality
"""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from utils import (
    setup_matplotlib, save, H_bin, H_bin_inv,
    COLOR_FANO, COLOR_HR, COLOR_ACCENT, COLOR_HIGHLT, PALETTE,
)


def fig_entropy_main():
    p = np.linspace(0, 1, 401)
    h = H_bin(p)
    bayes = np.minimum(p, 1 - p)        # Bayes error
    hr = 0.5 * h                          # Hellman-Raviv upper bound on error

    fig, ax = plt.subplots(figsize=(6.8, 4.2))
    ax.plot(p, h,      color="black",      lw=2.2, label=r"$H_{\mathrm{bin}}(p)$ (binary entropy)")
    ax.plot(p, hr,     color=COLOR_HR,     lw=1.8, ls="--",
            label=r"$\frac{1}{2}H_{\mathrm{bin}}(p)$  — Hellman-Raviv upper bound")
    ax.plot(p, bayes,  color=COLOR_FANO,   lw=1.8,
            label=r"$\min(p,\,1{-}p)$  — Bayes error")
    ax.fill_between(p, bayes, hr, color=PALETTE["yellow"], alpha=0.25,
                    label=r"gap $\frac{1}{2}H_{\mathrm{bin}} - \min(p,1{-}p)$")

    # max width of the gap (at e* = 1/5, gap = w*/2  per-cell scalar Hellman-Raviv)
    p_star = 1 / 5
    ax.axvline(p_star, color=COLOR_HIGHLT, lw=1.0, ls=":")
    ax.annotate(rf"$p^\star = \frac{{1}}{{5}}$"+"\nmax gap atom",
                xy=(p_star, 0.5 * H_bin(p_star)),
                xytext=(0.32, 0.78),
                fontsize=9, color=COLOR_HIGHLT,
                arrowprops=dict(arrowstyle="->", color=COLOR_HIGHLT, lw=0.8))

    ax.set_xlabel(r"$p = \Pr[Y=1]$")
    ax.set_ylabel("bits")
    ax.set_title(r"Binary entropy, Bayes error, and the Hellman-Raviv envelope")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.04)
    ax.legend(loc="upper right", framealpha=0.9)
    return fig


def fig_jensen_chord():
    """Show concavity of H_bin via a chord between two cell posteriors."""
    p = np.linspace(0, 1, 401)
    h = H_bin(p)

    # Two example "cell posteriors" with equal mass; chord under the curve
    p1, p2 = 0.10, 0.70
    q1, q2 = 0.5, 0.5                              # cell masses
    p_avg = q1 * p1 + q2 * p2                      # parent mean = 0.40
    h_chord = q1 * H_bin(p1) + q2 * H_bin(p2)      # = E[H_bin(P_C)]   (low side)
    h_curve = H_bin(p_avg)                          # H_bin(E[P_C])     (high side)

    fig, ax = plt.subplots(figsize=(6.8, 4.2))
    ax.plot(p, h, color="black", lw=2.2, label=r"$H_{\mathrm{bin}}(p)$")
    # chord
    ax.plot([p1, p2], [H_bin(p1), H_bin(p2)], color=COLOR_HR, lw=1.8, ls="--",
            label=r"chord $q_1 H_{\mathrm{bin}}(p_1)+q_2 H_{\mathrm{bin}}(p_2)$")
    # endpoints
    for pp in (p1, p2):
        ax.plot(pp, H_bin(pp), "o", color=COLOR_HR, ms=6)
    # parent mean / Jensen gap
    ax.plot(p_avg, h_curve, "o", color=COLOR_ACCENT, ms=7)
    ax.plot(p_avg, h_chord, "s", color=COLOR_HR, ms=7)
    ax.vlines(p_avg, h_chord, h_curve, color=COLOR_HIGHLT, lw=2.4)
    ax.annotate("Jensen gap\n"+r"$H_{\mathrm{bin}}(\mathbb{E}[P])-\mathbb{E}[H_{\mathrm{bin}}(P)]$",
                xy=(p_avg, 0.5 * (h_chord + h_curve)),
                xytext=(p_avg + 0.08, 0.5 * (h_chord + h_curve)),
                fontsize=9, color=COLOR_HIGHLT,
                arrowprops=dict(arrowstyle="->", color=COLOR_HIGHLT, lw=0.8))

    ax.annotate(rf"$p_1={p1}$", xy=(p1, H_bin(p1)), xytext=(p1 - 0.02, H_bin(p1) + 0.07),
                fontsize=9, ha="right")
    ax.annotate(rf"$p_2={p2}$", xy=(p2, H_bin(p2)), xytext=(p2 + 0.02, H_bin(p2) + 0.07),
                fontsize=9, ha="left")
    ax.annotate(rf"parent  $\bar p={p_avg}$", xy=(p_avg, h_curve),
                xytext=(p_avg - 0.20, h_curve + 0.04), fontsize=9, color=COLOR_ACCENT)

    ax.set_xlabel(r"$p$")
    ax.set_ylabel("bits")
    ax.set_title(r"Jensen on concave $H_{\mathrm{bin}}$: refinement lowers expected entropy")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.08)
    ax.legend(loc="upper right", framealpha=0.9)
    return fig


def fig_hbin_inv():
    """Inverse of H_bin on the left branch — convex; basis for Fano lower bound."""
    h = np.linspace(0, 1, 401)
    einv = H_bin_inv(h)

    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    ax.plot(h, einv, color=COLOR_FANO, lw=2.2,
            label=r"$H_{\mathrm{bin}}^{-1}(H)$  (Fano lower bound)")
    ax.plot(h, 0.5 * h, color=COLOR_HR, lw=1.8, ls="--",
            label=r"$H/2$  (Hellman-Raviv upper bound)")
    ax.fill_between(h, einv, 0.5 * h, color=PALETTE["yellow"], alpha=0.25,
                    label="achievable bracket width")
    ax.set_xlabel(r"conditional entropy  $H = H(f \mid \Pi)$ (bits)")
    ax.set_ylabel(r"Bayes error  $\varepsilon^\star_\Pi$")
    ax.set_title(r"The Bracket: $H_{\mathrm{bin}}^{-1}(H) \leq \varepsilon^\star_\Pi \leq H/2$")
    ax.set_xlim(0, 1); ax.set_ylim(0, 0.55)
    ax.legend(loc="upper left", framealpha=0.9)
    return fig


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_entropy_main(), "p2_ch4_entropy_main_v1")
    save(fig_jensen_chord(), "p1_ch3_jensen_chord_v1")
    save(fig_hbin_inv(),     "p2_ch5_bracket_simple_v1")
    print("entropy figures saved")
