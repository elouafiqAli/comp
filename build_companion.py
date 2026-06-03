"""
Assemble the four part-markdowns into one illustrated companion document.
Run from the textbook root:
    python build_companion.py
"""
from pathlib import Path
import shutil

ROOT = Path("/mnt/c/Users/aelouafiq/textbook")
SRC  = ROOT / "src"
OUT  = ROOT / "textbook-companion.md"
IMG  = "illustrations/figures"   # relative path used in markdown src attrs

# ── helpers ──────────────────────────────────────────────────────────────────

def fig_block(filename, caption, width="88%", ext="png"):
    """Return a markdown figure block (HTML img + italic caption)."""
    path = f"{IMG}/{filename}.{ext}"
    return (
        f'\n\n<p align="center">'
        f'<img src="{path}" width="{width}" alt="{filename}"></p>\n\n'
        f'<p align="center"><em>{caption}</em></p>\n'
    )

def inject(text: str, anchor: str, block: str, after_newlines: int = 1) -> str:
    """Insert `block` immediately after the first occurrence of `anchor`."""
    idx = text.find(anchor)
    if idx == -1:
        print(f"  [WARN] anchor not found: {anchor[:60]!r}")
        return text
    insert_at = idx + len(anchor)
    return text[:insert_at] + block + text[insert_at:]

# ── figure blocks ─────────────────────────────────────────────────────────────

F = {
    # Part 1
    "income_joint":      fig_block("p1_ch1_income_joint_v1",
        "Joint distribution $p(Y,E)$ on the income example (heatmap). "
        "Row mass $q_E$ is the marginal over education; cell colour encodes joint probability."),

    "traffic_joint":     fig_block("p1_ch1_traffic_joint_v1",
        "Joint distribution $p(D,L)$ on the traffic-queue example. "
        "Darker cells are more probable joint states."),

    "stats_parts":       fig_block("p3_ch7_statistics_as_partitions_v1",
        "Four statistics on the same finite universe, each viewed as a partition. "
        "The constant statistic gives one cell (knows nothing); the identity gives singletons "
        "(knows everything). The label $f$ may agree on some cells and disagree on others — "
        "that is exactly what the per-cell error vector records.", width="90%"),

    "stats_and_wl":      fig_block("p3_ch7_statistics_as_partitions_v1",
        "Four statistics on the same finite universe, each viewed as a partition. "
        "The constant statistic gives one cell (knows nothing); the identity gives singletons "
        "(knows everything). The label $f$ may agree on some cells and disagree on others — "
        "that is exactly what the per-cell error vector records.", width="90%") +
        fig_block("p3_ch12_wl_iterations_v1",
        "1-WL colour refinement on a 6-vertex demo graph (two triangles sharing a vertex), "
        "depths 0–3.  Depth-$L$ MPNN must assign one prediction per colour class — "
        "this colour count is the cell budget of any depth-$L$ message-passing model.", width="95%"),

    "wl_iter":           fig_block("p3_ch12_wl_iterations_v1",
        "1-WL colour refinement on a 6-vertex demo graph (two triangles sharing a vertex), "
        "depths 0–3. Depth-$L$ MPNN must assign one prediction per colour class — "
        "this colour count is the cell budget of any depth-$L$ message-passing model.", width="95%"),

    "cost_coarsening":   fig_block("p1_ch2_cost_of_coarsening_v1",
        "Coarsening $E\\to E'$ raises the conditional entropy: the two merged cells mix "
        "label-positive and label-negative individuals, destroying information."),

    "tower_rule":        fig_block("p1_ch2_tower_rule_v1",
        "Tower rule on the income example: "
        "$\\mathbb{E}[Y] = \\sum_c q_c P_c = 0.36(0.111)+0.35(0.200)+0.29(0.517) = 0.261$.  "
        "The dashed line is the mass-weighted average of the bars."),

    "jensen":            fig_block("p1_ch3_jensen_chord_v1",
        "Jensen's inequality visualised for the concave $H_{\\rm bin}$. "
        "The chord between two pmf points lies below the curve; "
        "the expected entropy (curve) exceeds the entropy of the mixture (chord)."),

    "hoeffding_rate":    fig_block("p1_ch3_hoeffding_rate_v1",
        "Hoeffding half-width $\\varepsilon(n,K,\\delta)$ as a function of $n$ "
        "for several alphabet sizes $K$ (log scale)."),

    "hoeffding_bs":      fig_block("p1_ch3_hoeffding_vs_bootstrap_v1",
        "Bootstrap percentile interval vs. Hoeffding on the income problem. "
        "Bootstrap is roughly $2.7\\times$ narrower while achieving the same nominal coverage."),

    # Part 2
    "entropy_main":      fig_block("p2_ch4_entropy_main_v1",
        "$H_{\\rm bin}(p)$ on $[0,1]$: concave, symmetric, peak 1 bit at $p=\\tfrac12$, "
        "zero at the deterministic endpoints.  Also shown: the Jensen chord illustrating "
        "$H_{\\rm bin}(\\lambda p + (1-\\lambda)q) \\ge \\lambda H_{\\rm bin}(p) + (1-\\lambda)H_{\\rm bin}(q)$."),

    "cond_entropy":      fig_block("p2_ch4_cond_entropy_decomp_v1",
        "Conditional entropy decomposition $H(f\\mid\\Pi)=\\sum_C q_C H_{\\rm bin}(P_C)$ "
        "on the income partition.  Dashed line: prior $H(Y)=0.827$; "
        "gap is mutual information $I(Y;E)\\approx 0.103$ bits.", width="72%"),

    "renyi":             fig_block("p2_ch4_renyi_family_v1",
        "Rényi family on the distribution $(0.55,0.25,0.15,0.05)$: "
        "$R_0 \\ge H \\ge R_2 \\ge R_\\infty$.  Shannon entropy is the continuous "
        "bridge between the extremes."),

    "lens":              fig_block("p2_ch5_achievable_lens_v1",
        "The achievable region in $(H(f\\mid\\Pi),\\,\\varepsilon^*_\\Pi)$ space. "
        "Fano lower boundary (convex curve) and Hellman–Raviv upper boundary (line $\\varepsilon=H/2$) "
        "bound the lens exactly.  Income income is the witness point at $(0.724,0.250)$; "
        "the width-maximising point sits at $H^*=H_{\\rm bin}(1/5)\\approx 0.722$.", width="88%"),

    "bracket_slice":     fig_block("p2_ch5_bracket_slice_v1",
        "A vertical slice through the lens at $H=0.724$: "
        "the bracket $[H_{\\rm bin}^{-1}(0.724),\\,0.724/2]=[0.201,0.362]$."),

    "width_fn":          fig_block("p2_ch6_width_function_v1",
        "Bracket width $w(H) = H/2 - H_{\\rm bin}^{-1}(H)$ as a function of $H$. "
        "Single-peaked with maximum $0.1610$ at $H^*\\approx 0.722$.  "
        "Refinements that carry $H$ above $H^*$ will widen the bracket even as entropy falls."),

    # Part 3
    "triple":            fig_block("p3_ch7_triple_networkx_v1",
        "The triple $(V,\\Pi,f)$ on a 12-vertex universe.  "
        "Three colour-coded cells of mass $q_C=4/12$ each carry posteriors "
        "$P_C\\in\\{0.25,0.50,0.75\\}$.  Circles = $f(v)=0$; squares = $f(v)=1$.", width="82%"),

    "ref_lattice":       fig_block("p3_ch10_refinement_lattice_v1",
        "Refinement lattice on a 4-element ground set (Hasse diagram). "
        "The trivial partition $\\{V\\}$ sits at the top, the discrete partition at the bottom. "
        "Proposition 4 says $H(f\\mid\\cdot)$ and $\\varepsilon^*$ are weakly monotone "
        "walking downward.", width="62%"),

    "ref_widens":        fig_block("p2_ch10_refinement_widens_v1",
        "The counterexample on the bracket-width curve $w(H)$.  "
        "Coarse partition $\\Pi$ at $(H,w)=(0.881,0.1405)$; refined $\\Pi'$ at $(0.846,0.1512)$.  "
        "Because both points lie above $H^*$, leftward motion increases $w$."),

    "aggregators":       fig_block("p3_ch12_aggregator_sensitivity_v1",
        "Sensitivity of sum / mean / symmetric-norm aggregators on an 8-leaf star "
        "($\\Delta_{\\max}=8$).  Sum amplifies hub perturbations by $\\Delta_{\\max}$; "
        "mean and sym-norm cap amplification at 1.", width="92%"),

    # Part 5
    "orbit":             fig_block("p3_ch12_gnn_orbit_ambiguity_v1",
        "Orbit ambiguity on a star graph: leaves $v_1,v_2,v_3$ share a single "
        "$\\mathrm{Aut}(G)$ orbit, so any depth-$L$ MPNN gives them identical embeddings.  "
        "Links $(v_0,v_1)$ and $(v_0,v_2)$ are non-isomorphic but GNN-indistinguishable "
        "— the labeling trick exists to break this symmetry.", width="75%"),
}

# ── injection specs ──────────────────────────────────────────────────────────
# (anchor_string, figure_key)   anchor must be UNIQUE in the part text.

PART1_INJECTIONS = [
    ("## 1.1 Discrete Random Variables and Their Distributions\n",  "income_joint"),
    ("## 1.2 Marginal and Conditional Distributions\n",             "traffic_joint"),
    ("weights, must emit one prediction per colour class.\n",        "stats_and_wl"),
    # wl_iter injected together with stats_parts (combined block, same anchor handled below)
    ("## 2.5 Why Coarsening Costs You",                             "cost_coarsening"),
    ("## 3.1 Jensen's Inequality\n",                                "jensen"),
    ("## 3.2 Hoeffding's Inequality\n",                             "hoeffding_rate"),
    ("## 3.3 The Bootstrap Percentile Interval\n",                  "hoeffding_bs"),
]

PART2_INJECTIONS = [
    ("## 4.2 Binary Entropy and Its Inverse\n",                     "entropy_main"),
    ("Keep this number $0.724$; we will run it through",            "cond_entropy"),
    ("## 4.6 Rényi Entropies and the Min-Entropy\n",               "renyi"),
    ("## 5.0 The Sandwich, in One Picture\n",                       "lens"),
    ("## 5.3 Feder\u2013Merhav: The Region Is Exactly the Lens\n",  "bracket_slice"),
    ("## 5.4 The Witnesses, Explicitly (and the Width Constant)\n", "width_fn"),
]

PART3_INJECTIONS = [
    ("## 7.1 The Triple, and the Three Scalars Built From It\n",    "triple"),
    ("## 10.1 What Is True: The Two Scalars Decrease\n",            "ref_lattice"),
    ("## 10.3 An Explicit Counterexample You Can Check by Hand\n",  "ref_widens"),
    ("## 12.1 Three Aggregators, Three Operator Norms\n",           "aggregators"),
]

PART5_INJECTIONS = [
    ("## 17.1 The Three-Term Identity\n",                           "orbit"),
]

# ── assemble ──────────────────────────────────────────────────────────────────

def apply_injections(text: str, injections: list) -> str:
    for anchor, fig_key in injections:
        block = F[fig_key]
        new = inject(text, anchor, block)
        if new is text:
            # try without trailing newline
            anchor2 = anchor.rstrip("\n")
            new = inject(text, anchor2, block)
        text = new
    return text

def load(fname: str) -> str:
    return (ROOT / fname).read_text(encoding="utf-8")

# --- move source files to src/ ---
SRC.mkdir(exist_ok=True)
for md in ["part1-textbook.md", "part2-textbook.md",
           "part3-and-beyond-textbook.md", "part5-experiments-textbook.md"]:
    src_path = ROOT / md
    dst_path = SRC / md
    if src_path.exists() and not dst_path.exists():
        shutil.copy2(src_path, dst_path)
        print(f"  archived → src/{md}")
    elif dst_path.exists():
        print(f"  already archived: src/{md}")

p1 = load("part1-textbook.md")
p2 = load("part2-textbook.md")
p3 = load("part3-and-beyond-textbook.md")
p5 = load("part5-experiments-textbook.md")

p1 = apply_injections(p1, PART1_INJECTIONS)
p2 = apply_injections(p2, PART2_INJECTIONS)
p3 = apply_injections(p3, PART3_INJECTIONS)
p5 = apply_injections(p5, PART5_INJECTIONS)

HEADER = """\
# Bayes Error, Entropy, and Partition-Constant Models
## Illustrated Companion Textbook
### arXiv:2304.10074v2

> **One document.** This file combines Parts 1, 2, 3 and 5 of the companion
> textbook, with all illustrations embedded inline.  The figures were produced
> by the Python scripts in `illustrations/` using NetworkX, GraphViz, matplotlib,
> and seaborn; source images live in `illustrations/figures/`.  The LaTeX source
> that generated the typeset PDF is in `textbook-main.tex`.

---

"""

DIVIDER = "\n\n---\n\n"

combined = (
    HEADER
    + p1.lstrip()
    + DIVIDER
    + p2.lstrip()
    + DIVIDER
    + p3.lstrip()
    + DIVIDER
    + p5.lstrip()
)

OUT.write_text(combined, encoding="utf-8")
lines = combined.count("\n")
print(f"\nWrote {OUT.name}  ({lines} lines, {len(combined)//1024} KB)")
print(f"Figures injected: {len(PART1_INJECTIONS)+len(PART2_INJECTIONS)+len(PART3_INJECTIONS)+len(PART5_INJECTIONS)}")
