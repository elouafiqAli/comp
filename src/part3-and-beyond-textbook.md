# Part 3 and Beyond — The Paper's Core Construction and Its Reproduction
## A Step-by-Step Textbook Treatment for the Companion Reader

> **What this document is.** This covers Macro-tasks 3.1–3.5 in full textbook
> depth (Chapters 7–12, continuing the numbering from Parts 1 and 2), then walks
> Parts 4–9 of the Companion Reader as a guided reproduction manual rather than a
> proof course, since those parts are about discipline, code, and drills. Two
> passages carry the results of an adversarial audit: Chapter 10 corrects a
> monotonicity claim that appears, in mutually contradictory forms, in both the
> Companion Reader and the paper's Proposition 4.5, and Chapter 11 flags one
> constant I could not verify against this markdown twin. Where I correct or
> cannot confirm something, it is marked plainly.

---

# Chapter 7 — Setup Vocabulary

## 7.1 The Triple, and the Three Scalars Built From It

The data of the problem is a triple $(V, \Pi, f)$: a finite set $V$ with
$|V| = n$, a partition $\Pi = \{C_1, \ldots, C_m\}$ of $V$ into nonempty cells,
and a binary label $f : V \to \{0,1\}$. From a partition-constant model's point
of view this is everything — the architecture has already fixed $\Pi$, and $f$ is
the only thing left to fit. Putting the uniform measure on $V$ (non-uniform
weights work identically), each cell carries a **mass** $q_C = |C|/n$, a
**positive fraction** $P_C = |C|^{-1}\sum_{v \in C} f(v)$, and a **per-cell Bayes
error** $e_C = \min(P_C, 1 - P_C) \in [0, \tfrac12]$.

Three scalars are assembled from these, and keeping them distinct is the content
of Macro-task 3.1. The **partition Bayes error** is the smallest error any
cell-constant predictor can achieve,
$$
\varepsilon^*_\Pi = \min_{g:\Pi\to\{0,1\}} \Pr[g(C(v)) \ne f(v)] = \sum_C q_C\, e_C,
$$
attained by the plug-in majority rule $\hat h_\Pi(v) = \mathbf{1}\{P_{C(v)} \ge
\tfrac12\}$ — within each cell, vote for whichever label is more common. The
**partition-conditional entropy**, in bits, is
$$
H(f \mid \Pi) = \sum_C q_C\, H_{\mathrm{bin}}(P_C) = \sum_C q_C\, H_{\mathrm{bin}}(e_C),
$$
the two forms identical by the symmetry of $H_{\mathrm{bin}}$ established in
Part 2, and lying in $[0,1]$ because each $H_{\mathrm{bin}}(P_C) \in [0,1]$ and
the masses sum to one. These two are *single numbers* summarising the whole
partition; the third object, the **error vector** $\{e_C\}_C$, is the granular
list of per-cell errors the bracket operates on before they are collapsed.

## 7.2 Prior versus Conditional Bayes Risk

The Companion Reader insists you separate the **prior** Bayes risk
$\varepsilon_X$ from the **conditional** risk $\varepsilon_{X\mid T}$, and the
cleanest way to hold the difference is through the partition. The prior risk is
the error of guessing the label with *no* side information, which is the one-cell
partition $\Pi = \{V\}$: there $P_C$ is the global positive rate and
$\varepsilon_X = \min(P_C, 1-P_C) = 1 - \max(P_C, 1-P_C)$, exactly the
min-entropy quantity $1 - 2^{-R_\infty}$ from Part 2. The conditional risk
$\varepsilon_{X\mid T} = \varepsilon^*_\Pi$ is the error once the cell $T(v)$ is
revealed — a single number again, but now averaged over a genuine partition.
Refining from the trivial partition to a finer $\Pi$ can only lower the risk, the
gap $\varepsilon_X - \varepsilon^*_\Pi$ measuring how much the statistic $T$ buys.
On the income problem of Parts 1–2 the prior risk is $\min(0.26, 0.74) = 0.26$,
while conditioning on the education partition brings it down to $\varepsilon^*_\Pi
= 0.250$ — education is a weak statistic here, worth only six thousandths of
error.

## 7.3 The Achievable Region versus the Bracket

The last vocabulary distinction is between two kinds of object. The **bracket**
is an *algebraic* pair of bounds on a single number, the statement
$H_{\mathrm{bin}}^{-1}(H) \le \varepsilon^*_\Pi \le \tfrac{H}{2}$ for the
particular $H = H(f\mid\Pi)$ in front of you. The **achievable region** is a
*geometric* object in the plane, the set
$$
\widetilde A_2 = \bigl\{(\varepsilon, H) \in [0,\tfrac12]\times[0,1] : H_{\mathrm{bin}}^{-1}(H) \le \varepsilon \le \tfrac{H}{2}\bigr\},
$$
the lens-shaped collection of *all* pairs $(\varepsilon^*_\Pi, H(f\mid\Pi))$ some
honest partition-and-label can produce. The bracket is one horizontal slice
through this region at a fixed $H$; the region is the union of all such slices,
and Part 2's Feder–Merhav discussion is the statement that the region is *exactly*
the lens — every interior point realised, nothing outside it ever achieved.

---

# Chapter 8 — Theorem 1, Proved Two Ways

## 8.1 The Statement and the Primal Proof

**Theorem 1.** For every finite partition $\Pi$ and binary $f$,
$$
H_{\mathrm{bin}}^{-1}\big(H(f\mid\Pi)\big) \;\le\; \varepsilon^*_\Pi \;\le\; \tfrac12 H(f\mid\Pi).
$$
The proof you already have from Part 2 is the **primal** one: for the upper bound,
apply the scalar inequality $e_C \le \tfrac12 H_{\mathrm{bin}}(P_C)$ in each cell
and sum with the weights $q_C$; for the lower bound, write $H(f\mid\Pi) = \sum_C
q_C H_{\mathrm{bin}}(e_C)$, apply Jensen for the concave $H_{\mathrm{bin}}$ to get
$H(f\mid\Pi) \le H_{\mathrm{bin}}(\varepsilon^*_\Pi)$, and invert on the
increasing branch. Both halves are a one-line scalar fact summed over cells, and
the two face in opposite directions — achievability above, impossibility below.

## 8.2 The Jaynes Dual of the Upper Bound

Carpentry 4.2 asks for a second, independent derivation of the upper envelope as
the value of a constrained-maximisation (Jaynes-style) program, naming every
multiplier. The question it answers is "*what is the worst Bayes error consistent
with a given entropy* $H$?" — and the answer turning out to be exactly $H/2$ is
Hellman–Raviv read as a dual.

Model a partition as a probability distribution over error-values: the masses
$q_C$ are weights and the $e_C \in [0,\tfrac12]$ are atom locations. We seek
$$
\sup \;\; \sum_C q_C e_C
\quad\text{subject to}\quad \sum_C q_C H_{\mathrm{bin}}(e_C) = H, \;\; \sum_C q_C = 1.
$$
Introduce a multiplier $\mu$ for the entropy constraint and $\lambda$ for the
normalisation, and form the Lagrangian
$$
\mathcal{L} = \sum_C q_C e_C - \mu\Big(\sum_C q_C H_{\mathrm{bin}}(e_C) - H\Big) - \lambda\Big(\sum_C q_C - 1\Big).
$$
For fixed $\mu$, maximising over the configuration amounts to maximising the
pointwise function $\varphi_\mu(e) = e - \mu H_{\mathrm{bin}}(e)$ at each atom.
The crucial structural fact is that $\varphi_\mu$ is **convex** on $[0,\tfrac12]$:
it is a linear term minus $\mu$ times the *concave* $H_{\mathrm{bin}}$, and a
convex function on an interval attains its maximum at an endpoint. The endpoints
give $\varphi_\mu(0) = 0$ and $\varphi_\mu(\tfrac12) = \tfrac12 - \mu$, so the
maximiser sits at $e = \tfrac12$ when $\mu \le \tfrac12$ and at $e = 0$ otherwise.
The saddle is at the **shadow price** $\mu^* = \tfrac12$, where the two endpoints
tie ($\varphi_{1/2}(0) = \varphi_{1/2}(\tfrac12) = 0$), the dual is flat, and the
entropy constraint selects the mixture putting mass $H$ at $e = \tfrac12$ and mass
$1-H$ at $e = 0$. Evaluating, the maximal error is $\tfrac12 \cdot H = H/2$, with
the multiplier reading off as $\mu^* = \partial(\text{max error})/\partial H =
\tfrac12$ — the price of one bit of entropy is exactly half a unit of error,
which *is* the Hellman–Raviv coefficient.

There is a reward for doing this dual carefully: it explains the magic number
$1/5$ of Corollary 2 from a second direction. The *interior* stationary point of
$\varphi_\mu$, where $\varphi_\mu'(e) = 1 - \mu H_{\mathrm{bin}}'(e) = 0$, is not
a maximiser but a *minimiser* (since $\varphi_\mu$ is convex), and it traces the
opposite, uniform-error configuration — the Fano lower envelope. At the saddle
price $\mu^* = \tfrac12$ this interior point satisfies $H_{\mathrm{bin}}'(e) = 2$,
i.e. $\log_2\frac{1-e}{e} = 2$, i.e. $e = 1/5$. So the same fixed point
$e = (H'_{\mathrm{bin}})^{-1}(2) = 1/5$ that the width calculus of Corollary 2
finds as the slack-maximiser appears here as the interior critical error at the
Hellman–Raviv shadow price. The Fano envelope (interior minima) and the
Hellman–Raviv envelope (boundary maxima) are farthest apart in $\varepsilon$
exactly at the entropy $H^* = H_{\mathrm{bin}}(1/5) \approx 0.7219$ where that
interior error equals $1/5$, and the gap there is the universal slack $w^* =
\tfrac12 H_{\mathrm{bin}}(1/5) - 1/5 \approx 0.1610$.

---

# Chapter 9 — Sharpness and the Limits of Improvement

## 9.1 The Non-Improvement Theorem

Macro-task 3.3 is about a *negative* result: you cannot, with a simpler
closed-form expression and no knowledge of the prior, beat either side of the
bracket uniformly. Proposition 5 makes this precise in two parts. First, no
constant smaller than $\tfrac12$ works in the upper bound: for every $c < \tfrac12$
there is a partition and label with $\varepsilon^*_\Pi > c\, H(f\mid\Pi)$, so the
coefficient $\tfrac12$ is not improvable. Second, no function $\psi$ dipping below
the Fano curve $H_{\mathrm{bin}}^{-1}$ on any open interval can serve as a valid
lower bound, because some partition realises a pair sitting on the Fano curve
there. Both parts are proved not by delicate analysis but by *exhibiting
witnesses*, which is why the witness families are the heart of the matter.

## 9.2 The Witnesses Are the Proof

Two small families, already met in Part 2, do all the work. The **Fano family**
$\Pi^{\mathrm F}_\varepsilon$ is the single-cell partition with an $\varepsilon$
fraction of ones; it lands exactly on the lower boundary $(\varepsilon,
H_{\mathrm{bin}}(\varepsilon))$ and certifies the Fano floor is attained, so
nothing below it can be valid. The **Hellman–Raviv family**
$\Pi^{\mathrm{HR}}_\alpha$ is the two-cell partition with one pure cell and one
fair-coin cell of mass $\alpha$; it lands exactly on the upper boundary
$(\alpha/2, \alpha)$ and certifies the coefficient $\tfrac12$ is attained, so
nothing smaller can replace it. The discipline the Companion Reader drills
repeatedly is that *any* proposed sharpening must be tested against these two
families before it is announced, because most "improvements" die against one of
them.

## 9.3 Two Instructive Wrong Turns

The Companion Reader's false leads here are the "edges" of the construction. The
first is the temptation to **tighten the upper envelope with collision entropy**:
since the Rényi $R_2$ is never larger than Shannon entropy, replacing
$H_{\mathrm{bin}}$ by a collision-entropy surrogate inside each cell makes the
bound *look* smaller and hence tighter. The test against $\Pi^{\mathrm{HR}}_\alpha$
kills it — on that family the would-be collision-entropy envelope drops *below*
the true error $\alpha/2$, so it is not a valid upper bound at all. The lesson is
that a smaller-looking expression is worthless unless it survives the witnesses;
the witnesses are the verification you owe before claiming an improvement.

The second wrong turn is to **assume a uniform prior** and conclude the bracket
tightens. It genuinely does tighten under uniformity — the prior-aware sharpening
of Proposition 3.6, the Han–Verdú direction flagged in Part 2 — but the
improvement evaporates the instant the prior is perturbed away from uniform. The
non-improvement theorem is a *prior-free* claim, and prior-free and prior-aware
are different games; a sharpening that needs to know the prior does not refute a
theorem that promises to hold for every prior.

---

# Chapter 10 — Refinement Monotonicity, Done Correctly

This chapter is where Macro-task 3.4 lives, and it is also where an adversarial
audit found a genuine problem in the source material. I will first prove the
solid result, then state carefully what is *not* true, with an explicit
counterexample, because the difference is exactly the kind of edge the Companion
Reader wants you to grasp — and the source's own statements of it are mutually
contradictory.

## 10.1 What Is True: The Two Scalars Decrease

Say $\Pi'$ **refines** $\Pi$, written $\Pi' \preceq \Pi$, if every cell of $\Pi'$
sits inside some cell of $\Pi$ — the picture of a deeper tree, a larger codebook,
a deeper message-passing network. Proposition 4 is the clean, provable fact:
refinement weakly lowers *both* the conditional entropy and the Bayes error,
$$
H(f\mid\Pi') \le H(f\mid\Pi), \qquad \varepsilon^*_{\Pi'} \le \varepsilon^*_\Pi.
$$
The proof uses only the tower property and concavity, exactly as Carpentry 4.4
asks. Fix a cell $C \in \Pi$ and write it as a disjoint union $C = \bigsqcup_j
C'_j$ of $\Pi'$-cells with masses $q_{C'_j}$ summing to $q_C$. The parent's
positive fraction is the mass-weighted average of the children's, $P_C = \sum_j
(q_{C'_j}/q_C) P_{C'_j}$ — this is the tower property in disguise, the parent mean
as an average of child means. Concavity of $H_{\mathrm{bin}}$ then gives, by
Jensen on those child weights, $\sum_j q_{C'_j} H_{\mathrm{bin}}(P_{C'_j}) \le q_C
H_{\mathrm{bin}}(P_C)$; summing over all parent cells yields the entropy claim.
The error claim is identical with the concave map $p \mapsto \min(p, 1-p)$ in
place of $H_{\mathrm{bin}}$. This is exactly the deterministic-coarsening case of
the data-processing inequality: looking at the world through a finer partition
never increases the residual uncertainty or the achievable error.

## 10.2 What Is *Not* True: The Bracket Does Not Nest, and Its Width Is Not Monotone

Here the source overreaches, in two opposite directions at once. The Companion
Reader's Macro-task 3.4 states that the refined bracket is *contained in* the
coarse one, while its Bonus 9.3 states that the refined bracket *contains* the
coarse one; the paper's Proposition 4.5 separately asserts the bracket *width* is
"monotonically non-increasing" along a refinement chain. None of these holds in
general, and it is worth seeing precisely why.

The bracket for a partition is the interval $B(\Pi) = \big[H_{\mathrm{bin}}^{-1}(H),
\tfrac{H}{2}\big]$ with $H = H(f\mid\Pi)$, and **both** endpoints are increasing
functions of $H$. Since refinement lowers $H$, both endpoints move *left
together*. So if $B(\Pi) = [a, b]$ and $B(\Pi') = [a', b']$ with $H' \le H$, then
$a' \le a$ and $b' \le b$: the refined interval lies to the left, and neither
contains the other (containment one way needs $a' \ge a$; the other way needs $b'
\ge b$; both fail). The two contradictory source claims are therefore both false
for the literal bracket interval.

The width claim fails because the width function
$$
w(H) = \tfrac{H}{2} - H_{\mathrm{bin}}^{-1}(H)
$$
is **single-peaked**, not monotone. Differentiating, $w'(H) = \tfrac12 -
1/H_{\mathrm{bin}}'(H_{\mathrm{bin}}^{-1}(H))$, which runs from $w'(0^+) = +\tfrac12
> 0$ (because $H_{\mathrm{bin}}'\to +\infty$ at $0$, so its reciprocal vanishes)
to $w'(1) = -\infty < 0$ (because $H_{\mathrm{bin}}'\to 0$ at $\tfrac12$, so its
reciprocal blows up), crossing zero exactly once at the now-familiar $H^* =
H_{\mathrm{bin}}(1/5) \approx 0.722$. So $w$ rises on $[0, H^*]$ and falls on
$[H^*, 1]$. A refinement chain whose entropy starts above $H^*$ and decreases
toward $0$ therefore sees its width *increase* as $H$ falls toward $H^*$, peaking
at $w^*$, before it finally decreases — the opposite of monotone.

## 10.3 An Explicit Counterexample You Can Check by Hand

Take $V$ with twenty points carrying six ones. The one-cell partition $\Pi =
\{V\}$ has positive fraction $P = 0.3$, so $H(f\mid\Pi) = H_{\mathrm{bin}}(0.3) =
0.881$, bracket $[0.300, 0.4405]$, width $0.1405$, and Bayes error $0.300$. Now
refine into two cells of ten, $A$ holding four ones ($P_A = 0.4$) and $B$ holding
two ($P_B = 0.2$). The refined entropy is
$$
H(f\mid\Pi') = \tfrac12 H_{\mathrm{bin}}(0.4) + \tfrac12 H_{\mathrm{bin}}(0.2)
= \tfrac12(0.971) + \tfrac12(0.722) = 0.846,
$$
strictly *below* $0.881$, exactly as Proposition 4 demands. Yet the refined
bracket is $[0.272, 0.4232]$, of width $0.1512$ — **wider** than the coarse
$0.1405$ — and shifted left, nested in neither direction. The Bayes error
meanwhile is $\varepsilon^*_{\Pi'} = \tfrac12(0.4) + \tfrac12(0.2) = 0.300$,
unchanged. So this single refinement step *lowered the entropy* (it helped, as it
must) while *widening the bracket* (it hurt the diagnostic) and *leaving the true
error fixed*. Refining toward $H^*$ from above moves the entropy into the
fat middle of the lens.

## 10.4 The Distinction to Carry Forward, and the Fix

The robust, provable facts are exactly two: the entropy $H(f\mid\Pi)$ and the
Bayes error $\varepsilon^*_\Pi$ each decrease weakly under refinement, and
$\varepsilon^*_\Pi$ remains inside its bracket at every step. What is *not* a
monotone object is the bracket interval itself, nor its width, nor either
endpoint — these can move non-monotonically, and the §7 sharpness witnesses are
where you visualise it. The honest reading of the source's intent is the weaker
true statement: the *Bayes error* (a point) decreases monotonically and stays
bracketed; the brackets *track* it but are not themselves nested. The paper's
Proposition 4.5 is salvageable in a restricted form — its width-monotonicity
claim does hold on the tail where $H(f\mid\Pi_\ell) \le H^* \approx 0.722$, and
its conclusion that the width *tends to zero* as the partition approaches
discreteness is correct, since at the discrete partition $H = 0$ and the lens has
pinched shut. The lesson the Companion Reader is reaching for in Bonus 9.3 —
"adding a cell with mass $q \approx 0$ and error $\tfrac12$ moves the endpoints
non-monotonically" — is right in spirit, but its stated conclusion that "the
interval is the monotone object" is exactly backwards; the monotone object is the
scalar Bayes error, not the interval.

---

# Chapter 11 — From Empirical to Population: The Finite-Sample Bracket

Everything so far has treated $\Pi$, $\{q_C\}$, and $\{P_C\}$ as known exactly.
In practice they are estimated from a finite sample, and Macro-task 3.5 together
with Bonus 9.5 is about controlling the resulting error. The notational
distinction to fix first is that the symbol $\varepsilon^*_\Pi$ used everywhere
above is the **empirical** partition-restricted minimum risk on the finite set
$V$; its **population** analogue $\varepsilon^*_{\Pi,\mu} = \sum_C \mu(C)
\min(\bar P_C, 1 - \bar P_C)$, built from the true cell means $\bar P_C =
\mathbb{E}_\mu[f \mid C]$, is the object Proposition 7 governs, and it
concentrates on the empirical $\varepsilon^*_\Pi$ at the $O(1/\sqrt{n})$ rate.

## 11.1 Per-Cell Hoeffding, Then a Union Bound

The construction is a direct application of Part 1's tools. Within a single cell
$C$ with $n_C$ samples, the empirical error $\widehat e_C$ is a bounded average,
so Hoeffding gives
$$
\Pr\big[|\widehat e_C - e_C| > t\big] \le 2\exp(-2 n_C t^2).
$$
To control *all* $K_T$ cells at once — so that the assembled bracket is valid
simultaneously — apply the union bound across cells,
$$
\Pr\big[\max_C |\widehat e_C - e_C| > t\big] \le 2 K_T \exp(-2 n_C t^2),
$$
and invert at confidence level $\alpha$ to read off the half-width
$$
t = \sqrt{\frac{\log(2 K_T / \alpha)}{2 n_C}} = O\!\big(1/\sqrt{n_C}\big).
$$
This is the finite-sample slack: the bracket endpoints, recomputed from sample
estimates, sit within $t$ of their population values with probability at least
$1 - \alpha$, and the $\sqrt{\log K_T}$ factor is the Bonferroni price of
controlling all cells — the same multiplicity cost from Part 1, now indexed by
partition cardinality.

## 11.2 A Constant I Cannot Verify Against This Twin

Carpentry 4.3 asks you to reproduce a union-bound budget $\tau = K_T \cdot h$ and,
crucially, the prose argument in "§0.5 of `main.md`" for why the Bonferroni
multiplier is **$4\times$** rather than $3\times$ or $5\times$. There is no §0.5
in this markdown twin (`two-sided-v1.md`), so I cannot reproduce that exact
accounting from the available source, and I will not invent it. The verifiable
budget is the one above, with a $2K_T$ factor coming from the two-sided Hoeffding
tail times the $K_T$-fold union bound. A $4\times$ multiplier is consistent with
controlling **two endpoints** of the bracket, each with a **two-sided** tail
($2 \times 2 = 4$), which is the most natural reading — but treat that as a
conjecture to confirm against the missing section, not as established here.

## 11.3 The Failure Regimes, Reported Honestly

The paper's discipline is to report where the finite-sample bracket *fails* with
the same prominence as where it works, and two regimes are worth naming. The
first is **small $n$**: when the smallest cell count $n_C$ is tiny, the half-width
$t$ is large and the bracket is uninformative — this is the regime where the
heterogeneous-menu NAS pre-filter collapses to noise on the small digits-binary
companion ($n_{\mathrm{tr}} \approx 1437$), the predicted price of the
$O(1/\sqrt n)$ rate. The second is **partition-cardinality collapse**: when a
partition becomes nearly discrete (95.6% singleton cells on ogbn-arxiv at depth
three), almost every cell is pure with $e_C = 0$, the entropy and error both pin
near zero, and the bracket reports a (correct but) trivial guarantee — a
*verification* of the discrete-limit behaviour of Chapter 10, not a defect.

There is a sharp false lead here too. One might try to replace Hoeffding by
**Chebyshev** for the per-cell concentration, using the variance rather than the
range. The cost is a strictly worse rate: Chebyshev delivers $O(n^{-1/4})$ rather
than $O(n^{-1/2})$, which would predict the digits-binary failure at
$n_{\mathrm{tr}} \approx 2000$ rather than the observed $\approx 1437$. Tail-bound
sharpness propagates linearly into experimental predictions, which is exactly why
the choice of inequality is not cosmetic. And a final reminder from Part 1: the
bootstrap p95 used in the experiments is a *percentile* of the resampled
distribution, **not** a Hoeffding-style confidence interval, and conflating the
two produces under-conservative claims when the underlying statistic has heavy
tails.

---

# Chapter 12 — Aggregator Constants for Message-Passing Networks

Macro-task 3.5 and Bonus 9.4 concern the one genuinely graph-specific ingredient:
the constants in the $\varepsilon$-robust constancy lemma (the paper's Lemma 6′,
referred to as L11 in the Companion Reader) that quantify how a perturbation to a
network's *initial features* — positional encodings, bounded random features,
identity signals — spreads through one round of message passing. The answer
depends entirely on which **aggregator** the network uses, and the cleanest way
to see it is to write one layer as a matrix update and read off an operator norm.

## 12.1 Three Aggregators, Three Operator Norms

Write a message-passing layer as $X^{(\ell+1)} = \sigma\!\big(M X^{(\ell)}
W^{(\ell)}\big)$, where $M$ encodes the aggregation and $A$ is the graph
adjacency. Differentiating with respect to an input perturbation $\delta$, the
worst-case amplification is governed by an operator norm of $M$, and the three
standard choices give three different answers. **Sum aggregation** uses $M = A$,
and its sensitivity is the maximum row sum $\|A\|_\infty = \Delta_{\max}$, the
largest degree — a degree-coupled blow-up. **Mean aggregation** uses $M = D^{-1}A$
with $D$ the degree diagonal; each row of $D^{-1}A$ sums to one, so $\|D^{-1}A\|_
\infty = 1$ exactly, with no blow-up. **Symmetric normalisation** uses $M =
D^{-1/2} A D^{-1/2}$, whose relevant norm is the spectral one, $\|D^{-1/2} A
D^{-1/2}\|_2 \le 1$, bounded by the spectral radius. The triple of constants is
therefore $r_T = (\Delta_{\max}, 1, 1)$ for $T \in \{\mathrm{sum}, \mathrm{mean},
\mathrm{sym\text{-}norm}\}$, and the most common error in this section is naming
the wrong norm: the first two live on the $\infty$-norm (max row sum), the third
on the $2$-norm (spectral radius). They share the *form* of the L11 bound but not
the operator.

## 12.2 Honest Looseness, Not a Bug

The point of separating these constants is that sum aggregation's $\Delta_{\max}$
factor can make the robust-constancy bound enormously loose on real graphs
without ever being *wrong*. On Cora the maximum degree is $\Delta_{\max} = 168$,
and this single factor drives the bound up to seven orders of magnitude looser
than the realised quantity — yet the bound is never violated, only honestly
slack, and the slack has a named cause. A subtle version of the common mistake is
to re-derive the sum-aggregator bound *without* the $\Delta_{\max}$ factor by
silently assuming bounded degree; on Cora this hides five of the seven orders of
magnitude of looseness. The paper's spectral refinement (Lemma 6″) sharpens the
worst case by replacing the crude $\Delta_{\max}$ with the adjacency Perron root
$\lambda_{\max}(A) \in [\bar d, \Delta_{\max}]$, which recovers the empirically
observed degree-independence of the mean and symmetric-norm aggregators — the
constancy-side analogue of the degree-driven sensitivity the oversquashing
literature studies on the output side.

---

# Part 4 and Beyond — From Proofs to Reproduction

The remaining parts of the Companion Reader are less about new mathematics than
about the discipline of reproducing and stress-testing the paper. Treat what
follows as a manual rather than a chapter.

## Part 4 — The Four Carpentry Proofs

Four board-level proofs must become reflexive, each rehearsed on three
consecutive days with a peer poking at the weakest step. **Carpentry 4.1** is
Hellman–Raviv from scratch in ten lines — the scalar Lemma of Part 2 §5.1 applied
per cell and summed. **Carpentry 4.2** is the Jaynes-dual upper envelope of
Chapter 8 above, naming the multiplier $\mu$ on the entropy constraint, the
multiplier $\lambda$ on normalisation, and the saddle price $\mu^* = \tfrac12$.
**Carpentry 4.3** is the union-bound budget of Chapter 11, including the
$4\times$ Bonferroni argument — which, as flagged, lives in a section absent from
this twin, so reconstruct it from `main.md` directly. **Carpentry 4.4** is
refinement monotonicity via the tower property and concavity, the *correct*
statement of Chapter 10 — the two scalars decrease, and you should be able to say
in the same breath why the bracket interval does not nest.

## Part 5 — Reading the Verifiers as a Specification

The verification suite is a machine-checkable restatement of the theorems, and
the discipline is to treat each verifier as a spec. Open `verify.jl` and map each
`@testset` to the theorem it checks; open the three Python verifiers
(`verify_t1_float.py`, `verify_t3_symbolic.py`, `verify_t4_population.py`) and for
each record the theorem, the witness family, and the tolerance or precision. The
distinction to internalise is that the three verification styles catch different
failure modes: **interval arithmetic** in Julia is rigorous against rounding,
**symbolic** verification in SymPy is exact but limited to closed forms, and
**floating-point witness sweeps** in NumPy are fast but only as good as their
grid density. The mandatory exercise is to *mutate, fail, revert*: flip one sign
in a verifier, watch the test fail, and restore it — this is how you learn which
steps the verifier actually depends on. Bonus 9.6 sharpens the point with a real
trap: replacing rigorous interval arithmetic with naive floating point lets the
$K_T = 2$ certificate pass while the $K_T = 8$ certificate *silently fails* to
catastrophic cancellation that eats the slack. Rigorous arithmetic matters even
when the numbers look harmless, and all four verifiers must be re-run together,
since each carries its own tolerance.

## Part 6 — Experiments, One at a Time

For each experiment the ritual is identical: state the prediction the paper makes
*before* running, then run the script, open the JSON, open the figure, and write
one sentence mapping figure to JSON. The experiments span the three model
families — `e1_trees.py` for the decision-tree sandwich, `e2_vq_proxy.py` and its
marginal-aware companion for vector quantisation, and the `e3_*` suite for the
Weisfeiler–Leman bracket and its additive decomposition — together with the cost
and architecture-search studies (`e6_cost.py`, `e6_nas.py`), the UCI Adult
bootstrap concentration (`e7_pop_concentration.py`, the Part 1 §3.3 experiment),
and the falsification screen (`eK_falsification_protocol.py`). The
architecture-sweep scripts are the long pole and need a GPU; for a laptop
reproduction run only `e3d_arch_audit.py`. A recurring discriminative question
the Companion Reader plants is *when marginal-awareness actually moves the
bracket* — the answer being only when the label marginal is bounded away from
one half, the prior-aware regime of Chapter 9.

## Part 7 — The Adversarial Audit Ritual

For every theorem and experiment, answer four questions in writing: what it
*actually* says (beware informal slippage), what the tightest counterexample or
kill condition is, what calibrated confidence it deserves
(`HIGH`/`MEDIUM`/`LOW`/`UNVERIFIED`), and which adjacent claim it falsifies if
pushed. The single most important distinction in this part is between an **honest
looseness** and a **bug**: an honest looseness is flagged in the prose, survives
every verifier, and has a named cause — the Cora $\Delta_{\max} = 168$ slack of
Chapter 12 is the canonical example — whereas a bug is none of these. This very
document practised the ritual on Chapter 10, where the source's monotonicity
claim survives no clean statement and is therefore a defect to correct rather than
a looseness to excuse; the discipline is to tell the two apart rather than wave at
both.

## Part 8 — The Definition of "Done"

You may claim reproduction when, without notes, you can state Theorem 1 and sketch
both halves of its proof in ten minutes; re-run `make`, `verify.jl`, the three
Python verifiers, and every experiment on a clean checkout with all artefacts
matching the committed JSON and figures; name one experiment whose looseness is
large and explain why it is honest rather than a bug; name two open problems from
the future-work roadmaps and say which theorem each would extend; and explain in
one sentence each the difference between this paper and its sibling framework
paper — this paper (Paper A) binarises the bracket through $H_{\mathrm{bin}}$,
while the framework paper (Paper B) abstracts to a $\phi$-bracket meta-theorem
covering variance, label noise, and Markov-kernel mixing under one roof.

## Part 9 — The Bonus Drills, and Why They Are the Real Test

The bonus drills exist to keep you from tick-the-box reading; each asks you to
recover a result from a different angle or to walk a path that *almost* works and
explain why it does not, and if you cannot do a drill you have skimmed the
underlying section. The most instructive are the false leads, several of which
this treatment has already absorbed: deriving Hellman–Raviv by data processing
yields the strictly weaker $\varepsilon \le 1 - 2^{-H(X\mid Y)}$ (Part 2 §5.5.1),
because opposite-direction bounds need opposite-direction tools; "improving" the
upper envelope with collision entropy violates the Hellman–Raviv witness
(Chapter 9); replacing Hoeffding with Chebyshev costs you the rate and mispredicts
the digits-binary failure point (Chapter 11); and "improving" the non-improvement
theorem by assuming a uniform prior confuses the prior-free game with the
prior-aware one (Chapter 9). The anti-patterns checklist is the negative image of
all this: do not trust the verifier in place of the proof (verifiers check
witnesses, not proof structure), do not announce a sharpening before testing it on
$\Pi^{\mathrm{HR}}_\alpha$ and $\Pi^{\mathrm F}_\varepsilon$, do not conflate
interval inclusion with endpoint monotonicity, do not widen a tolerance to upgrade
an inconclusive verdict, and do not run an experiment without first stating its
prediction. Notably, the "do not conflate interval inclusion with endpoint
monotonicity" rule is the one the source's own Chapter-10 statements violate — a
reminder that the checklist is there because the mistakes are easy even for
authors.

---

# Part 3 Exit Tests

**Exit Test 3.1 (Vocabulary).** For a partition with masses $q = (0.5, 0.3, 0.2)$
and positive fractions $P_C = (0.1, 0.5, 0.9)$, compute the prior Bayes risk (the
one-cell collapse), the conditional risk $\varepsilon^*_\Pi$, and the error
vector $\{e_C\}$, and say which of the three is a single number versus a list.
*(The global positive rate is $0.5(0.1)+0.3(0.5)+0.2(0.9) = 0.38$, prior risk
$0.38$; $e_C = (0.1, 0.5, 0.1)$; $\varepsilon^*_\Pi = 0.5(0.1)+0.3(0.5)+0.2(0.1) =
0.22$.)*

**Exit Test 3.2 (Jaynes dual).** Reproduce the dual derivation of Chapter 8:
write $\varphi_\mu(e) = e - \mu H_{\mathrm{bin}}(e)$, argue it is convex, locate
its maximum on $[0,\tfrac12]$, find the saddle price $\mu^*$, and show the optimal
value is $H/2$. Then identify the interior critical error at $\mu^*$ and confirm
it equals $1/5$.

**Exit Test 3.3 (Monotonicity, the honest version).** Prove that refinement
weakly lowers both $H(f\mid\Pi)$ and $\varepsilon^*_\Pi$. Then take the twenty-point
counterexample of §10.3 and verify by hand that refining $\{V\}$ into the two
ten-point cells lowers the entropy from $0.881$ to $0.846$ while widening the
bracket from width $0.1405$ to $0.1512$, with the Bayes error fixed at $0.300$.
State in one sentence which object is monotone and which is not.

**Exit Test 3.4 (Finite sample).** A partition has $K_T = 8$ cells, each with
$n_C = 250$ samples. Using the two-sided per-cell Hoeffding bound and the union
bound over cells, find the half-width $t$ guaranteeing 95% simultaneous coverage
of all eight per-cell errors, and state the rate in $n_C$.

**Exit Test 3.5 (Aggregators).** State the three aggregator constants and the
operator norm each lives on, and explain in one sentence why the Cora
$\Delta_{\max} = 168$ looseness for sum aggregation is honest rather than a bug.

---

# Summary Table — Part 3 Results and Their Roles

| Result | Statement | Role |
|---|---|---|
| Cell statistics | $q_C, P_C, e_C = \min(P_C, 1-P_C)$ | The granular objects the bracket acts on |
| Three scalars | $\varepsilon_X$ (prior), $\varepsilon^*_\Pi$ (conditional), $\{e_C\}$ (vector) | Distinct levels of summary |
| Theorem 1 (primal) | $H_{\mathrm{bin}}^{-1}(H) \le \varepsilon^*_\Pi \le \tfrac{H}{2}$ | The two-sided bracket |
| Theorem 1 (Jaynes dual) | max error at fixed $H$ is $H/2$, shadow price $\mu^* = \tfrac12$ | Upper bound as a constrained program |
| Non-improvement (Prop 5) | $\tfrac12$ and $H_{\mathrm{bin}}^{-1}$ are both unimprovable prior-free | Sharpness, proved by witnesses |
| Refinement (Prop 4, correct) | $H$ and $\varepsilon^*$ each decrease weakly under $\Pi' \preceq \Pi$ | Model-class growth helps the scalars |
| Non-monotonicity (audit) | bracket interval and width are *not* monotone; $w$ is single-peaked at $H^* \approx 0.722$ | The edge the source misstates |
| Finite sample (Prop 7) | $t = \sqrt{\log(2K_T/\alpha)/(2n_C)} = O(1/\sqrt{n})$ | Empirical-to-population concentration |
| Aggregator triple (L11) | $r_T = (\Delta_{\max}, 1, 1)$ on norms $(\infty, \infty, 2)$ | Robust-constancy constants for MPNNs |
