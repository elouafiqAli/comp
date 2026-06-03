"""Phase 3d/3e — WL Colouring iteration  and  GNN Node-orbit expressivity.

3d. Run 1-WL on a symmetric example graph; show colour refinement at depths 0..3
3e. Show that nodes in the same orbit get identical WL colours; therefore (v1,v2)
    vs (v1,v3) are indistinguishable to a GNN of any depth on this graph.
"""
from __future__ import annotations

from pathlib import Path
from collections import defaultdict

import matplotlib.pyplot as plt
import networkx as nx
import graphviz as gv

from utils import setup_matplotlib, save, FIG_DIR, GV_DIR, PALETTE


# A 6-node graph with a non-trivial automorphism:  v2 <-> v3, v5 <-> v6
# Layout: two triangles sharing a vertex
def make_demo_graph():
    G = nx.Graph()
    edges = [(0, 1), (0, 2), (1, 2),    # triangle  {0,1,2}
             (0, 3), (3, 4), (3, 5), (4, 5)]  # second cluster
    G.add_edges_from(edges)
    return G


def wl_colour_iteration(G, max_depth=3):
    """Standard 1-WL.  Returns list of colour-dicts (depth 0..max_depth)."""
    # depth 0: all nodes start with same colour
    cols = [{v: 0 for v in G.nodes()}]
    for _ in range(max_depth):
        prev = cols[-1]
        new = {}
        sig_to_id = {}
        next_id = 0
        for v in G.nodes():
            sig = (prev[v], tuple(sorted(prev[u] for u in G.neighbors(v))))
            if sig not in sig_to_id:
                sig_to_id[sig] = next_id; next_id += 1
            new[v] = sig_to_id[sig]
        cols.append(new)
    return cols


# ---------------------------------------------------------------------------
# 3d — NetworkX panel: 4 subplots showing depth-0..3 WL colours
# ---------------------------------------------------------------------------
def fig_wl_iterations():
    G = make_demo_graph()
    cols = wl_colour_iteration(G, max_depth=3)
    pos = nx.spring_layout(G, seed=42)

    palette = [PALETTE["yellow"], PALETTE["orange"], PALETTE["vermil"],
               PALETTE["purple"], PALETTE["green"], PALETTE["skyblue"],
               PALETTE["blue"], PALETTE["gray"]]

    fig, axes = plt.subplots(1, 4, figsize=(14.4, 3.8))
    for depth, ax in enumerate(axes):
        c = cols[depth]
        node_colors = [palette[c[v] % len(palette)] for v in G.nodes()]
        nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#888888", width=1.4)
        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors,
                                node_size=720, edgecolors="black", linewidths=1.2)
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=10, font_weight="bold")
        nclasses = len(set(c.values()))
        ax.set_title(f"WL depth {depth}    {nclasses} colour class{'es' if nclasses != 1 else ''}",
                     fontsize=11)
        ax.set_xticks([]); ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_visible(False)
    fig.suptitle("1-WL colour refinement: depth-L MPNN must give one prediction per colour class",
                 fontsize=12, fontweight="bold", y=1.04)
    fig.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# 3e — GNN orbit ambiguity: build a symmetric graph where v1 and v2 are in the
# same orbit, so the links (v0, v1) and (v0, v2) are non-isomorphic but the
# GNN cannot tell them apart from aggregated node embeddings.
# ---------------------------------------------------------------------------
def fig_gnn_orbit_ambiguity():
    # Star-like graph: central node 0, three leaves 1,2,3.  Nodes 1,2,3 are
    # in the same orbit of Aut(G), so any GNN gives them identical embeddings.
    G = nx.Graph()
    G.add_edges_from([(0, 1), (0, 2), (0, 3)])
    pos = {0: (0, 0), 1: (-1, 0.7), 2: (0, 1.0), 3: (1, 0.7)}

    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.2))

    # LEFT:  highlight link  (0, 1)
    for ax, target_link, panel_title in [
        (axes[0], (0, 1), "Link  (v0, v1)"),
        (axes[1], (0, 2), "Link  (v0, v2)"),
    ]:
        edge_colors = ["#444444"] * len(G.edges())
        for i, e in enumerate(G.edges()):
            if set(e) == set(target_link):
                edge_colors[i] = PALETTE["vermil"]
        edge_widths = [3.6 if set(e) == set(target_link) else 1.2 for e in G.edges()]
        # Nodes 1,2,3 same colour (same orbit -> same GNN embedding)
        node_colors = [PALETTE["skyblue"]] + [PALETTE["orange"]] * 3
        nx.draw_networkx_edges(G, pos, ax=ax, edge_color=edge_colors, width=edge_widths)
        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors,
                                node_size=900, edgecolors="black", linewidths=1.2)
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=10, font_weight="bold")
        ax.set_title(panel_title, fontsize=11)
        ax.set_xticks([]); ax.set_yticks([])
        for spine in ax.spines.values(): spine.set_visible(False)
        ax.set_xlim(-1.5, 1.5); ax.set_ylim(-0.6, 1.4)

    fig.suptitle("v1, v2, v3 are in the same Aut(G) orbit  →  GNN gives identical embeddings\n"
                 "Links  (v0,v1)  and  (v0,v2)  are non-isomorphic but GNN cannot distinguish them",
                 fontsize=11, fontweight="bold", y=1.06)
    fig.tight_layout()
    return fig


# ---------------------------------------------------------------------------
# GraphViz production render — WL colouring 4-panel via subgraph clusters
# ---------------------------------------------------------------------------
def gv_wl_panels(name="p3_ch12_wl_panels_v1"):
    G = make_demo_graph()
    cols = wl_colour_iteration(G, max_depth=3)
    palette = ["#F0E442", "#E69F00", "#D55E00", "#CC79A7",
               "#009E73", "#56B4E9", "#0072B2", "#999999"]

    dot = gv.Graph("wl_panels", engine="dot")
    dot.attr(label="1-WL colour refinement on a 6-node demo graph\n"
                   "Depth-L MPNN gives one prediction per colour class",
             labelloc="t", fontname="Helvetica", fontsize="13",
             rankdir="LR", compound="true", nodesep="0.4")
    dot.attr("node", shape="circle", style="filled", fontname="Helvetica",
             fontsize="10", fixedsize="true", width="0.4", height="0.4")

    for depth in range(4):
        c = cols[depth]
        n_classes = len(set(c.values()))
        with dot.subgraph(name=f"cluster_d{depth}") as sub:
            sub.attr(label=f"depth {depth}  ({n_classes} colour class{'es' if n_classes != 1 else ''})",
                     style="rounded", color="#999999", fontsize="11")
            for v in G.nodes():
                sub.node(f"d{depth}_{v}", label=str(v),
                         fillcolor=palette[c[v] % len(palette)], fontcolor="black")
            for u, v in G.edges():
                sub.edge(f"d{depth}_{u}", f"d{depth}_{v}", color="#666666", penwidth="1.2")

    out = dot.render(GV_DIR / name, format="png", cleanup=False)
    Path(out).replace(FIG_DIR / f"{name}.png")
    return name


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_wl_iterations(),         "p3_ch12_wl_iterations_v1")
    save(fig_gnn_orbit_ambiguity(),   "p3_ch12_gnn_orbit_ambiguity_v1")
    gv_wl_panels("p3_ch12_wl_panels_v1")
    print("WL + orbit figures saved")
