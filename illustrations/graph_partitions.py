"""Phase 3b/3c — Statistics as Partitions  and  the Refinement Lattice.

3b. Die example: coarsening hierarchy  {constant -> parity -> mod3 -> identity}
3c. Refinement lattice (Hasse) annotated with  (H(f|Pi), eps*_Pi)
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import graphviz as gv

from utils import (
    setup_matplotlib, save, H_bin, FIG_DIR, GV_DIR,
    PALETTE, COLOR_NODE0, COLOR_NODE1, COLOR_ACCENT, COLOR_HIGHLT,
)


# ---------------------------------------------------------------------------
# 3b — Statistics as partitions of a 12-point universe with a binary label
# Use SAME (V, label) as graph_triple, then partition by 4 statistics
# ---------------------------------------------------------------------------
V = list(range(12))
LABEL = {0:0,1:0,2:0,3:1, 4:0,5:0,6:1,7:1, 8:0,9:1,10:1,11:1}

PARTITIONS = {
    "constant T(v)=0":            {"P0": V},
    "parity T(v)=v mod 2":        {"even": [v for v in V if v % 2 == 0],
                                    "odd":  [v for v in V if v % 2 == 1]},
    "education-style T(v)=v // 4": {"C1": [0,1,2,3],
                                    "C2": [4,5,6,7],
                                    "C3": [8,9,10,11]},
    "deeper T(v)=v // 2":         {f"B{i}": [2*i, 2*i+1] for i in range(6)},
}


def cell_stats(cell_nodes):
    n = len(cell_nodes)
    k = sum(LABEL[v] for v in cell_nodes)
    P = k / n
    return n, k, P


def partition_summary(P):
    """Returns (H_cond, eps_star)."""
    N = len(V)
    H_cond = 0.0
    eps    = 0.0
    for cell, nodes in P.items():
        n, k, p = cell_stats(nodes)
        q = n / N
        H_cond += q * float(H_bin(p))
        eps    += q * min(p, 1 - p)
    return H_cond, eps


def fig_statistics_as_partitions():
    fig, axes = plt.subplots(2, 2, figsize=(11.0, 7.2))
    palette = [PALETTE["yellow"], PALETTE["orange"], PALETTE["purple"],
               PALETTE["green"], PALETTE["skyblue"], PALETTE["vermil"]]

    for ax, (title, P) in zip(axes.flat, PARTITIONS.items()):
        H_c, eps = partition_summary(P)
        # 12-node row layout
        positions = {v: (v, 0) for v in V}
        for ci, (cell, nodes) in enumerate(P.items()):
            xs = [positions[v][0] for v in nodes]
            pad = 0.45
            rect = plt.Rectangle((min(xs) - pad, -0.55),
                                 (max(xs) - min(xs)) + 2 * pad, 1.10,
                                 facecolor=palette[ci % len(palette)], alpha=0.28,
                                 edgecolor=palette[ci % len(palette)], lw=2.2,
                                 linestyle="--", zorder=0)
            ax.add_patch(rect)
            n, k, p = cell_stats(nodes)
            ax.text((min(xs) + max(xs)) / 2, 0.75,
                    f"{cell}\n"+r"$P_C=%.2f$" % p,
                    ha="center", fontsize=8.5)
        for v in V:
            color = COLOR_NODE0 if LABEL[v] == 0 else COLOR_NODE1
            marker = "o" if LABEL[v] == 0 else "s"
            ax.scatter([v], [0], s=260, c=color, marker=marker,
                       edgecolors="black", lw=1.0, zorder=3)
            ax.text(v, 0, str(v), ha="center", va="center",
                    color="white", fontsize=8, fontweight="bold", zorder=4)

        ax.set_xlim(-1, 12)
        ax.set_ylim(-1.0, 1.4)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(f"{title}\n"
                     + r"$H(f\mid\Pi)=%.3f$ bits,  $\varepsilon^\star_\Pi=%.3f$" % (H_c, eps),
                     fontsize=10)

    fig.suptitle("Each statistic induces a partition (coarse → fine)",
                 fontsize=12, fontweight="bold", y=1.02)
    fig.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# 3c — Refinement lattice as a GraphViz DAG
# ---------------------------------------------------------------------------
LATTICE_NODES = [
    ("PI0", "constant\n{V}",          {"P0": V}),
    ("PIa", "parity\n{even, odd}",    PARTITIONS["parity T(v)=v mod 2"]),
    ("PIb", "education\n{C1, C2, C3}", PARTITIONS["education-style T(v)=v // 4"]),
    ("PIc", "deeper\n{B0..B5}",       PARTITIONS["deeper T(v)=v // 2"]),
]

LATTICE_EDGES = [
    ("PI0", "PIa"),
    ("PI0", "PIb"),
    ("PIa", "PIc"),
    ("PIb", "PIc"),
]


def gv_refinement_lattice(name="p3_ch10_refinement_lattice_v1"):
    dot = gv.Digraph("refinement_lattice", engine="dot")
    dot.attr(rankdir="BT",
             label="Refinement lattice  (Pi' < Pi iff every cell of Pi' lies inside one cell of Pi)\n"
                   "Each node annotated with  (H(f|Pi), eps*_Pi)",
             labelloc="t", fontname="Helvetica", fontsize="12",
             nodesep="0.5", ranksep="0.9")
    dot.attr("node", shape="box", style="rounded,filled", fontname="Helvetica",
             fontsize="10", penwidth="1.4")

    color_map = {
        "PI0": PALETTE["skyblue"] + "30",
        "PIa": PALETTE["orange"] + "30",
        "PIb": PALETTE["yellow"] + "30",
        "PIc": PALETTE["green"] + "30",
    }

    for nid, label, part in LATTICE_NODES:
        H_c, eps = partition_summary(part)
        node_label = (
            f"<<b>{label}</b><br/>"
            f"<font point-size='9'>H(f|Pi)={H_c:.3f}  bits<br/>"
            f"eps*_Pi={eps:.3f}</font>>"
        )
        dot.node(nid, label=node_label, fillcolor=color_map[nid])

    for u, v in LATTICE_EDGES:
        H_u, e_u = partition_summary(dict(LATTICE_NODES[[n[0] for n in LATTICE_NODES].index(u)][2]))
        H_v, e_v = partition_summary(dict(LATTICE_NODES[[n[0] for n in LATTICE_NODES].index(v)][2]))
        edge_label = f"H: {H_u:.2f} → {H_v:.2f}\\neps*: {e_u:.2f} → {e_v:.2f}"
        dot.edge(u, v, label=edge_label, fontsize="8", fontcolor="#555555",
                 color="#555555")

    out = dot.render(GV_DIR / name, format="png", cleanup=False)
    Path(out).replace(FIG_DIR / f"{name}.png")
    return name


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_statistics_as_partitions(), "p3_ch7_statistics_as_partitions_v1")
    gv_refinement_lattice("p3_ch10_refinement_lattice_v1")
    print("partition figures saved")
