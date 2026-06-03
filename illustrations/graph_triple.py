"""Phase 3a — The Triple (V, Pi, f):  finite point set, partition, binary label.

NetworkX prototype (matplotlib) PLUS production GraphViz cluster render.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import graphviz as gv

from utils import setup_matplotlib, save, FIG_DIR, GV_DIR, COLOR_NODE0, COLOR_NODE1, PALETTE

# 12-node universe; 3 cells of size 4; labels chosen so cells differ in P_C
V = list(range(12))
# partition Pi: 3 cells
PI = {
    "C1": [0, 1, 2, 3],     # P_C = 1/4 = 0.25
    "C2": [4, 5, 6, 7],     # P_C = 1/2
    "C3": [8, 9, 10, 11],   # P_C = 3/4
}
# binary labels
LABEL = {
    0: 0, 1: 0, 2: 0, 3: 1,
    4: 0, 5: 0, 6: 1, 7: 1,
    8: 0, 9: 1, 10: 1, 11: 1,
}
CELL_COLOR = {"C1": PALETTE["yellow"], "C2": PALETTE["orange"], "C3": PALETTE["purple"]}


# ---------------------------------------------------------------------------
# NetworkX prototype (matplotlib)
# ---------------------------------------------------------------------------
def fig_triple_networkx():
    G = nx.Graph()
    for v in V:
        G.add_node(v)
    # Grid layout: each cell is a column of 4
    pos = {}
    for ci, (cell, nodes) in enumerate(PI.items()):
        for ri, v in enumerate(nodes):
            pos[v] = (ci * 1.8, -ri * 0.9)

    fig, ax = plt.subplots(figsize=(7.6, 4.6))

    # Cell hulls (rectangles)
    for ci, (cell, nodes) in enumerate(PI.items()):
        xs = [pos[v][0] for v in nodes]
        ys = [pos[v][1] for v in nodes]
        pad = 0.55
        x0, x1 = min(xs) - pad, max(xs) + pad
        y0, y1 = min(ys) - pad, max(ys) + pad
        rect = plt.Rectangle((x0, y0), x1 - x0, y1 - y0,
                             facecolor=CELL_COLOR[cell], alpha=0.30,
                             edgecolor=CELL_COLOR[cell], lw=2.4,
                             linestyle="--", zorder=0)
        ax.add_patch(rect)
        # cell label  with mass and posterior
        nC = len(nodes)
        kC = sum(LABEL[v] for v in nodes)
        PC = kC / nC
        ax.text((x0 + x1) / 2, y1 + 0.18,
                f"{cell}   "
                + r"$q_C=\frac{%d}{12},\ P_C=\frac{%d}{%d}=%.2f$" % (nC, kC, nC, PC),
                ha="center", fontsize=10, fontweight="bold")

    # Nodes:  circle = label 0,  square = label 1
    for v in V:
        x, y = pos[v]
        if LABEL[v] == 0:
            ax.scatter([x], [y], s=520, c=COLOR_NODE0, edgecolors="black", lw=1.2, zorder=3)
        else:
            ax.scatter([x], [y], s=520, c=COLOR_NODE1, edgecolors="black", lw=1.2,
                       marker="s", zorder=3)
        ax.text(x, y, str(v), ha="center", va="center",
                fontsize=10, fontweight="bold", color="white", zorder=4)

    # Legend
    leg = [
        plt.Line2D([], [], marker="o", color="w", markerfacecolor=COLOR_NODE0,
                   markeredgecolor="black", markersize=12, label=r"$f(v)=0$"),
        plt.Line2D([], [], marker="s", color="w", markerfacecolor=COLOR_NODE1,
                   markeredgecolor="black", markersize=12, label=r"$f(v)=1$"),
    ]
    ax.legend(handles=leg, loc="upper right", framealpha=0.95)

    ax.set_xlim(-1, 5.6)
    ax.set_ylim(-3.8, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(r"The triple $(V,\Pi,f)$:  12 vertices, 3-cell partition, binary label")
    return fig


# ---------------------------------------------------------------------------
# GraphViz production render
# ---------------------------------------------------------------------------
def gv_triple(name="p3_ch7_triple_v1"):
    dot = gv.Graph("triple", engine="fdp")
    dot.attr(label=r"\nThe triple (V, Pi, f):  vertices grouped by cell of Pi,  shape encodes f",
             labelloc="t", fontname="Helvetica", fontsize="14", splines="false")
    dot.attr("node", fontname="Helvetica", fontsize="11", style="filled",
             fixedsize="true", width="0.45", height="0.45")
    dot.attr("graph", margin="0.2")

    for cell, nodes in PI.items():
        kC = sum(LABEL[v] for v in nodes); nC = len(nodes)
        with dot.subgraph(name=f"cluster_{cell}") as c:
            c.attr(label=f"{cell}  (q_C={nC}/12, P_C={kC}/{nC}={kC/nC:.2f})",
                   style="filled,dashed", color="#444444",
                   fillcolor=CELL_COLOR[cell] + "60",  # alpha
                   fontsize="11", penwidth="2")
            for v in nodes:
                if LABEL[v] == 0:
                    c.node(str(v), shape="circle", fillcolor=COLOR_NODE0, fontcolor="white")
                else:
                    c.node(str(v), shape="square", fillcolor=COLOR_NODE1, fontcolor="white")

    out = dot.render(GV_DIR / name, format="png", cleanup=False)
    Path(out).replace(FIG_DIR / f"{name}.png")
    return name


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_triple_networkx(), "p3_ch7_triple_networkx_v1")
    gv_triple("p3_ch7_triple_graphviz_v1")
    print("triple figures saved")
