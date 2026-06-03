"""Phase 4 — Labeling Trick concepts (arXiv:2304.10074).

4a. Zero-One labeling
4b. DRNL / enclosing subgraph
4c. SPZO labeling
4d. Hasse diagram for posets (used as labels for directed link prediction)
4e. Hypergraph -> bipartite incidence graph
4f. Message-passing aggregator sensitivity (star-graph hub demo)
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import graphviz as gv

from utils import setup_matplotlib, save, FIG_DIR, GV_DIR, PALETTE


# ============================================================================
# 4a — Zero-One labeling
# ============================================================================
def fig_zo_labeling():
    G = nx.Graph()
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0),  # outer ring
             (0, 6), (3, 7), (6, 7)]                            # inner bridge
    G.add_edges_from(edges)
    pos = nx.kamada_kawai_layout(G)

    S = {1, 4}                                          # target node set

    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.4))
    for ax, (title, labels) in zip(axes, [
        ("Unlabeled graph  $\\tilde A$",  None),
        ("Labeled graph  $\\tilde A^{(S)}$ with ZO labels",  True),
    ]):
        node_colors = []
        edge_colors = []
        for v in G.nodes():
            if labels and v in S:
                node_colors.append(PALETTE["vermil"])
            else:
                node_colors.append(PALETTE["skyblue"])
        nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#666666", width=1.4)
        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors,
                                node_size=720, edgecolors="black",
                                linewidths=[2.4 if labels and v in S else 1.0
                                            for v in G.nodes()])
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=10, font_weight="bold",
                                 font_color="white")
        if labels:
            # Show label tensor values
            for v in G.nodes():
                lab = 1 if v in S else 0
                xx, yy = pos[v]
                ax.text(xx, yy - 0.12, f"L={lab}", ha="center", fontsize=8.5,
                        color="black", fontweight="bold")
        ax.set_title(title, fontsize=11)
        ax.set_xticks([]); ax.set_yticks([])
        for spine in ax.spines.values(): spine.set_visible(False)

    fig.suptitle("Zero-One labeling trick: mark target set  $S=\\{1, 4\\}$  in the diagonal of  $L$",
                 fontsize=12, fontweight="bold", y=1.03)
    fig.tight_layout()
    return fig


# ============================================================================
# 4b — DRNL labeling on enclosing subgraph
# ============================================================================
def drnl(d_u: int, d_v: int) -> int:
    """Double-Radius Node Labeling (SEAL, Zhang & Chen 2018)."""
    if d_u == 0 and d_v == 1: return 1
    if d_v == 0 and d_u == 1: return 1
    if d_u == 0 or  d_v == 0: return 0      # disconnected target marker
    d_min = min(d_u, d_v); d_max = max(d_u, d_v)
    d = d_min + d_max
    j = d_max - d_min
    return int(1 + min(d_u, d_v) + (d // 2) * ((d // 2) + (d % 2) - 1))


def fig_drnl_labeling():
    # Build a small graph and the 2-hop enclosing subgraph around link (0, 5)
    G = nx.Graph()
    edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 5),
             (5, 6), (5, 7), (6, 7), (7, 8), (4, 1), (4, 6)]
    G.add_edges_from(edges)
    pos = nx.kamada_kawai_layout(G)

    target = (0, 5)
    h = 2
    enclosing_nodes = set()
    for j in target:
        enclosing_nodes |= {n for n in G.nodes() if nx.shortest_path_length(G, n, j) <= h}
    H = G.subgraph(enclosing_nodes).copy()
    pos_H = {v: pos[v] for v in H.nodes()}

    fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.6))

    # LEFT: full graph with enclosing subgraph highlighted
    ax = axes[0]
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#bbbbbb", width=1.0)
    nx.draw_networkx_edges(H, pos, ax=ax, edge_color="#333333", width=2.2)
    in_S  = lambda v: v in target
    in_H  = lambda v: v in H.nodes()
    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_color=[PALETTE["vermil"] if in_S(v)
                    else PALETTE["yellow"] if in_H(v)
                    else PALETTE["gray"] for v in G.nodes()],
        node_size=580, edgecolors="black", linewidths=1.0,
    )
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=9, font_weight="bold")
    ax.set_title(f"Full graph: 2-hop enclosing subgraph of link {target} highlighted",
                 fontsize=11)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)

    # RIGHT: extracted enclosing subgraph with DRNL labels
    ax = axes[1]
    u, v = target
    nx.draw_networkx_edges(H, pos_H, ax=ax, edge_color="#333333", width=1.8)
    drnl_map = {}
    for n in H.nodes():
        d_u = nx.shortest_path_length(H, n, u) if nx.has_path(H, n, u) else 99
        d_v = nx.shortest_path_length(H, n, v) if nx.has_path(H, n, v) else 99
        drnl_map[n] = drnl(d_u, d_v) if (d_u < 99 and d_v < 99) else 0
    nx.draw_networkx_nodes(
        H, pos_H, ax=ax,
        node_color=[PALETTE["vermil"] if n in target else PALETTE["skyblue"]
                    for n in H.nodes()],
        node_size=620, edgecolors="black", linewidths=1.2,
    )
    for n in H.nodes():
        xx, yy = pos_H[n]
        ax.text(xx, yy, f"{n}\nL={drnl_map[n]}", ha="center", va="center",
                fontsize=8.5, fontweight="bold", color="white")
    ax.set_title("Enclosing subgraph with DRNL labels  $L = f(d_u, d_v)$", fontsize=11)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)

    fig.tight_layout()
    return fig


# ============================================================================
# 4c — SPZO labeling: ZO + shortest-path distance from target set
# ============================================================================
def fig_spzo_labeling():
    G = nx.Graph()
    edges = [(0, 1), (1, 2), (1, 3), (3, 4), (3, 5), (5, 6), (5, 7), (2, 8)]
    G.add_edges_from(edges)
    pos = nx.kamada_kawai_layout(G)

    S = {0, 6}
    spd = {}
    for v in G.nodes():
        d0 = nx.shortest_path_length(G, v, 0)
        d6 = nx.shortest_path_length(G, v, 6)
        spd[v] = (d0, d6)

    fig, ax = plt.subplots(figsize=(7.6, 5.2))
    cmap = plt.cm.viridis
    max_d = max(max(d) for d in spd.values())
    node_colors = [cmap(min(spd[v]) / max_d) for v in G.nodes()]
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#666666", width=1.4)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors,
                            node_size=900, edgecolors="black",
                            linewidths=[2.6 if v in S else 1.0 for v in G.nodes()])
    for v in G.nodes():
        xx, yy = pos[v]
        zo = 1 if v in S else 0
        ax.text(xx, yy, f"{v}\nL=({zo},{spd[v][0]},{spd[v][1]})",
                ha="center", va="center", fontsize=7.8, fontweight="bold", color="white")
    ax.set_title("SPZO labeling: $L_{\\mathrm{spzo}} = (\\mathrm{ZO},\\ \\mathrm{spd}(v,0),\\ \\mathrm{spd}(v,6))$\n"
                 "Colour gradient = distance from target set  $S=\\{0,6\\}$",
                 fontsize=11)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    return fig


# ============================================================================
# 4d — Hasse diagram for a small poset (used for directed link prediction)
# ============================================================================
def gv_hasse(name="p4_arx_hasse_poset_v1"):
    # Poset on {a, b, c, d, e}:  a < c, a < d, b < d, c < e, d < e
    rels = [("a","c"), ("a","d"), ("b","d"), ("c","e"), ("d","e")]
    elements = ["a","b","c","d","e"]

    dot = gv.Digraph("hasse", engine="dot")
    dot.attr(label="Hasse diagram of poset  S=(U, <=_S)\n"
                   "Edges = cover relations (used as node labels for directed link prediction)",
             labelloc="t", fontname="Helvetica", fontsize="12",
             rankdir="BT", nodesep="0.5", ranksep="0.8")
    dot.attr("node", shape="circle", style="filled",
             fillcolor=PALETTE["skyblue"], fontname="Helvetica",
             fontsize="12", fixedsize="true", width="0.5")
    for el in elements:
        dot.node(el)
    # Show cover relations only (transitive reduction)
    import itertools
    # Compute transitive closure, then strip transitives
    le = {(x, x) for x in elements} | set(rels)
    changed = True
    while changed:
        changed = False
        for a, b in list(le):
            for b2, c in list(le):
                if b == b2 and (a, c) not in le:
                    le.add((a, c)); changed = True
    covers = []
    for a, b in rels:
        is_cover = True
        for x in elements:
            if x not in (a, b) and (a, x) in le and (x, b) in le:
                is_cover = False; break
        if is_cover: covers.append((a, b))
    for a, b in covers:
        dot.edge(a, b, color="#333333", penwidth="1.6", arrowsize="0.7")

    out = dot.render(GV_DIR / name, format="png", cleanup=False)
    Path(out).replace(FIG_DIR / f"{name}.png")
    return name


# ============================================================================
# 4e — Hypergraph -> bipartite incidence graph
# ============================================================================
def fig_hypergraph_to_bipartite():
    # 5 nodes, 3 hyperedges
    V = [1, 2, 3, 4, 5]
    E = {"e1": [1, 2, 3], "e2": [3, 4], "e3": [2, 4, 5]}
    S = {1, 4}     # target node set highlighted

    fig, axes = plt.subplots(1, 2, figsize=(12.0, 5.0))

    # LEFT — hypergraph as overlapping shaded blobs
    ax = axes[0]
    pos = {1: (0, 1), 2: (1.5, 1.6), 3: (1.5, 0.4), 4: (3.0, 1.0), 5: (4.5, 1.6)}
    palette = [PALETTE["yellow"], PALETTE["orange"], PALETTE["green"]]
    from matplotlib.patches import Ellipse
    for color, (eid, members) in zip(palette, E.items()):
        xs = [pos[v][0] for v in members]
        ys = [pos[v][1] for v in members]
        cx, cy = np.mean(xs), np.mean(ys)
        w = (max(xs) - min(xs)) + 1.0
        h = (max(ys) - min(ys)) + 0.9
        ell = Ellipse((cx, cy), w, h, alpha=0.32, facecolor=color,
                      edgecolor=color, lw=2.2)
        ax.add_patch(ell)
        ax.text(cx, cy + h / 2 + 0.1, eid, ha="center", fontsize=11,
                fontweight="bold", color=color)
    for v, (xx, yy) in pos.items():
        c = PALETTE["vermil"] if v in S else PALETTE["skyblue"]
        ax.scatter([xx], [yy], s=580, c=c, edgecolors="black",
                    linewidths=2.4 if v in S else 1.0, zorder=5)
        ax.text(xx, yy, str(v), ha="center", va="center", fontsize=10,
                fontweight="bold", color="white", zorder=6)
    ax.set_xlim(-1, 6); ax.set_ylim(-0.6, 3.0)
    ax.set_aspect("equal")
    ax.set_title("Hypergraph  $H=(V,E,H)$  with target set  $S=\\{1,4\\}$", fontsize=11)
    ax.axis("off")

    # RIGHT — bipartite incidence graph IG_H
    ax = axes[1]
    G = nx.Graph()
    for v in V:
        G.add_node(("v", v))
    for eid in E:
        G.add_node(("e", eid))
    for eid, members in E.items():
        for v in members:
            G.add_edge(("v", v), ("e", eid))
    pos2 = {}
    for i, v in enumerate(V):       pos2[("v", v)]   = (0, -i)
    for i, eid in enumerate(E):     pos2[("e", eid)] = (1.6, -i - 1)
    colors = []
    edgew = []
    for n in G.nodes():
        kind, val = n
        if kind == "v":
            colors.append(PALETTE["vermil"] if val in S else PALETTE["skyblue"])
            edgew.append(2.4 if val in S else 1.0)
        else:
            colors.append(PALETTE["yellow"]); edgew.append(1.0)
    shape_map_v = "o"; shape_map_e = "s"
    nx.draw_networkx_edges(G, pos2, ax=ax, edge_color="#666666", width=1.2)
    # split draw by node kind
    v_nodes = [n for n in G.nodes() if n[0] == "v"]
    e_nodes = [n for n in G.nodes() if n[0] == "e"]
    nx.draw_networkx_nodes(G, pos2, nodelist=v_nodes, ax=ax,
                            node_color=[PALETTE["vermil"] if n[1] in S else PALETTE["skyblue"]
                                        for n in v_nodes],
                            node_shape="o", node_size=620, edgecolors="black",
                            linewidths=[2.4 if n[1] in S else 1.0 for n in v_nodes])
    nx.draw_networkx_nodes(G, pos2, nodelist=e_nodes, ax=ax,
                            node_color=PALETTE["yellow"], node_shape="s",
                            node_size=620, edgecolors="black", linewidths=1.0)
    labels = {("v", v): str(v) for v in V} | {("e", e): e for e in E}
    nx.draw_networkx_labels(G, pos2, labels=labels, ax=ax, font_size=10,
                             font_weight="bold")
    ax.set_title("Bipartite incidence graph  $IG_H$\n"
                  "labeling trick on  $IG_H$  recovers structural hyperedge representations",
                  fontsize=10.5)
    ax.axis("off")

    fig.tight_layout()
    return fig


# ============================================================================
# 4f — Aggregator sensitivity (sum / mean / sym-norm) on a star graph
# ============================================================================
def fig_aggregator_sensitivity():
    n_leaves = 8
    G = nx.star_graph(n_leaves)        # node 0 = hub, 1..n_leaves = leaves
    pos = nx.spring_layout(G, seed=4)
    pos[0] = (0, 0)
    for i in range(1, n_leaves + 1):
        ang = 2 * np.pi * (i - 1) / n_leaves
        pos[i] = (np.cos(ang), np.sin(ang))

    delta_max = n_leaves        # max degree (hub)
    aggs = [
        ("Sum:  $M = A$",                 "$\\|M\\|_\\infty = \\Delta_{\\max} = %d$" % delta_max,
         PALETTE["vermil"]),
        ("Mean:  $M = D^{-1}A$",          "$\\|M\\|_\\infty = 1$",   PALETTE["green"]),
        ("Sym-norm:  $M = D^{-1/2}AD^{-1/2}$", "$\\|M\\|_2 \\leq 1$",  PALETTE["blue"]),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(13.0, 4.4))
    for ax, (title, bound, col) in zip(axes, aggs):
        # Highlight hub with size proportional to sensitivity
        sizes = []
        for v in G.nodes():
            if v == 0:
                sizes.append({PALETTE["vermil"]: 2000,
                              PALETTE["green"]: 900,
                              PALETTE["blue"]: 900}[col])
            else:
                sizes.append(620)
        nx.draw_networkx_edges(G, pos, ax=ax, edge_color=col, width=2.0, alpha=0.8)
        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=col, node_size=sizes,
                                edgecolors="black", linewidths=1.2)
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=10, font_weight="bold",
                                font_color="white")
        ax.set_title(f"{title}\n{bound}", fontsize=10.5)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal")
        for s in ax.spines.values(): s.set_visible(False)
    fig.suptitle("Operator-norm sensitivity of aggregators on a star graph  "
                 r"$(\Delta_{\max}=%d)$" % delta_max,
                 fontsize=12, fontweight="bold", y=1.04)
    fig.tight_layout()
    return fig


# ============================================================================
# GraphViz production renders for 4a and 4e
# ============================================================================
def gv_zo_labeled(name="p4_arx_zo_labeled_v1"):
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0),
             (0, 6), (3, 7), (6, 7)]
    S = {1, 4}
    dot = gv.Graph("zo_labeled", engine="neato")
    dot.attr(label="Zero-One labeled graph  A^(S):  target nodes S=(1,4) marked",
             labelloc="t", fontname="Helvetica", fontsize="12", overlap="scale")
    dot.attr("node", shape="circle", style="filled", fontname="Helvetica",
             fontsize="11", fixedsize="true", width="0.55")
    nodes = sorted(set([u for e in edges for u in e]))
    for v in nodes:
        if v in S:
            dot.node(str(v), fillcolor=PALETTE["vermil"], fontcolor="white",
                     penwidth="3", color="black")
        else:
            dot.node(str(v), fillcolor=PALETTE["skyblue"], fontcolor="white")
    for u, v in edges:
        dot.edge(str(u), str(v), color="#666666", penwidth="1.3")
    out = dot.render(GV_DIR / name, format="png", cleanup=False)
    Path(out).replace(FIG_DIR / f"{name}.png")
    return name


def gv_bipartite_incidence(name="p4_arx_bipartite_ig_v1"):
    V = [1, 2, 3, 4, 5]
    E = {"e1": [1, 2, 3], "e2": [3, 4], "e3": [2, 4, 5]}
    S = {1, 4}
    dot = gv.Graph("ig", engine="dot")
    dot.attr(label="Bipartite incidence graph  IG_H  of a hypergraph\n"
                   "Apply labeling trick on IG_H to get hyperedge structural representations",
             labelloc="t", fontname="Helvetica", fontsize="12",
             rankdir="LR", nodesep="0.25", ranksep="1.2")
    with dot.subgraph(name="cluster_V") as c:
        c.attr(label="nodes V", style="rounded", color="#aaaaaa")
        for v in V:
            c.node(f"v{v}", label=str(v), shape="circle", style="filled",
                   fillcolor=PALETTE["vermil"] if v in S else PALETTE["skyblue"],
                   fontcolor="white", fontname="Helvetica", fontsize="11",
                   penwidth="3" if v in S else "1")
    with dot.subgraph(name="cluster_E") as c:
        c.attr(label="hyperedges E", style="rounded", color="#aaaaaa")
        for eid in E:
            c.node(eid, shape="square", style="filled",
                   fillcolor=PALETTE["yellow"], fontname="Helvetica", fontsize="11")
    for eid, members in E.items():
        for v in members:
            dot.edge(f"v{v}", eid, color="#555555")
    out = dot.render(GV_DIR / name, format="png", cleanup=False)
    Path(out).replace(FIG_DIR / f"{name}.png")
    return name


if __name__ == "__main__":
    setup_matplotlib()
    save(fig_zo_labeling(),              "p4_arx_zo_labeling_v1")
    save(fig_drnl_labeling(),            "p4_arx_drnl_labeling_v1")
    save(fig_spzo_labeling(),            "p4_arx_spzo_labeling_v1")
    save(fig_hypergraph_to_bipartite(),  "p4_arx_hypergraph_bipartite_v1")
    save(fig_aggregator_sensitivity(),   "p3_ch12_aggregator_sensitivity_v1")
    gv_hasse("p4_arx_hasse_poset_v1")
    gv_zo_labeled("p4_arx_zo_labeled_gv_v1")
    gv_bipartite_incidence("p4_arx_bipartite_ig_gv_v1")
    print("labeling-trick figures saved")
