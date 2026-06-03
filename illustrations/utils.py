"""Shared utilities for textbook illustrations.

Colorblind-safe palette, LaTeX-compatible fonts, common figure save wrapper.
"""
from __future__ import annotations

import os
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------------
# Paths
# ----------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent
FIG_DIR = ROOT / "figures"
GV_DIR = ROOT / "gv"
ASSESS_DIR = ROOT / "assess"
for d in (FIG_DIR, GV_DIR, ASSESS_DIR):
    d.mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------------------------------
# Colorblind-safe palette  (Wong 2011 / Okabe-Ito)
# ----------------------------------------------------------------------------
PALETTE = {
    "black":   "#000000",
    "orange":  "#E69F00",
    "skyblue": "#56B4E9",
    "green":   "#009E73",
    "yellow":  "#F0E442",
    "blue":    "#0072B2",
    "vermil":  "#D55E00",
    "purple":  "#CC79A7",
    "gray":    "#999999",
}
# Semantic mappings
COLOR_FANO    = PALETTE["blue"]
COLOR_HR      = PALETTE["vermil"]
COLOR_LENS    = PALETTE["yellow"]
COLOR_CELL    = PALETTE["orange"]
COLOR_NODE0   = PALETTE["skyblue"]
COLOR_NODE1   = PALETTE["vermil"]
COLOR_HIGHLT  = PALETTE["purple"]
COLOR_ACCENT  = PALETTE["green"]


def setup_matplotlib():
    """Apply consistent global style (LaTeX-compatible fonts, sizes)."""
    mpl.rcParams.update({
        "figure.figsize": (6.4, 4.0),
        "figure.dpi": 120,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "font.family": "serif",
        "font.serif": ["DejaVu Serif", "Times New Roman"],
        "mathtext.fontset": "cm",
        "axes.titlesize": 12,
        "axes.labelsize": 11,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 9,
        "lines.linewidth": 1.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
    })


def save(fig, name: str, formats=("png", "pdf")):
    """Save a figure under FIG_DIR in the requested formats."""
    paths = []
    for ext in formats:
        p = FIG_DIR / f"{name}.{ext}"
        fig.savefig(p)
        paths.append(p)
    plt.close(fig)
    return paths


# ----------------------------------------------------------------------------
# Core math  (binary entropy + inverse, used everywhere in the book)
# ----------------------------------------------------------------------------
import numpy as np


def H_bin(p):
    """Binary entropy in bits.  Vector-safe; H_bin(0)=H_bin(1)=0 by convention."""
    p = np.asarray(p, dtype=float)
    out = np.zeros_like(p)
    mask = (p > 0) & (p < 1)
    pm = p[mask]
    out[mask] = -pm * np.log2(pm) - (1 - pm) * np.log2(1 - pm)
    return out if out.shape else float(out)


def H_bin_inv(h, tol: float = 1e-12, max_iter: int = 80):
    """Inverse of H_bin on the left branch [0, 1/2]. Bisection. Vector-safe."""
    h = np.asarray(h, dtype=float)
    lo = np.zeros_like(h)
    hi = np.full_like(h, 0.5)
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        # H_bin increasing on [0, 1/2]
        f = H_bin(mid) - h
        hi = np.where(f > 0, mid, hi)
        lo = np.where(f <= 0, mid, lo)
        if float(np.max(hi - lo)) < tol:
            break
    return 0.5 * (lo + hi) if hi.shape else float(0.5 * (lo + hi))


def bracket_width(h):
    """w(H) = H/2 - H_bin_inv(H).  Single-peaked at H* ~ 0.722, max ~ 0.1610."""
    return 0.5 * np.asarray(h) - H_bin_inv(h)
