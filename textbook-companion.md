# Bayes Error, Entropy, and Partition-Constant Models
## Illustrated Companion Textbook
### arXiv:2304.10074v2

> **One document.** This file combines Parts 1, 2, 3 and 5 of the companion
> textbook, with all illustrations embedded inline.  The figures were produced
> by the Python scripts in `illustrations/` using NetworkX, GraphViz, matplotlib,
> and seaborn; source images live in `illustrations/figures/`.  The LaTeX source
> that generated the typeset PDF is in `textbook-main.tex`.

---

# Part 1 — Probability Without Measure Theory
## A Step-by-Step Textbook Treatment for the Companion Reader

> **What this document is.** This expands Macro-tasks 1.1–1.3 of the Companion
> Reader into a self-contained, prose-driven chapter. It is written in the same
> explanatory register as the Part 2 and Part 3 treatments, with the same
> income-classification and traffic-queue running examples carried throughout so
> that abstract definitions stay tethered to something you can compute on a
> small table. The three goals are unchanged: that you can *recite* every
> definition cold, *compute* every quantity by hand, and *reproduce* every short
> argument with no gaps. This revision corrects two numerical slips from an
> earlier draft, flagged inline where they occur.

---

# Chapter 1 — Random Variables, Distributions, and Statistics

## 1.0 Why We Stay Finite, and Why That Costs Us Nothing

Probability in full generality leans on measure theory — σ-algebras, Lebesgue
integration, the machinery needed to make sense of continuous distributions on
uncountable spaces. None of that is needed here, and it is worth being explicit
about why, because the relief is permanent rather than temporary. The paper's
entire universe is finite: a finite vertex set $V$, a finite partition $\Pi$, a
binary label $f : V \to \{0,1\}$. When every set in sight is finite, probability
reduces to counting with a normalisation, every sum is a finite sum, and the
technical anxieties of the continuous theory — measurability, null sets,
exchange of limit and integral — simply do not arise. A finite probability space
is nothing more than a finite set $\Omega = \{\omega_1, \ldots, \omega_n\}$
together with weights $p(\omega) \ge 0$ summing to one, and everything in this
chapter lives on such a space.

Throughout, the mental picture is that some underlying outcome $\omega$ — a
person drawn from a population, a red-light phase chosen at random — is sampled
once, and every "random variable" is a measurement read off that single
outcome.

## 1.1 Discrete Random Variables and Their Distributions


<p align="center"><img src="illustrations/figures/p1_ch1_income_joint_v1.png" width="88%" alt="p1_ch1_income_joint_v1"></p>

<p align="center"><em>Joint distribution $p(Y,E)$ on the income example (heatmap). Row mass $q_E$ is the marginal over education; cell colour encodes joint probability.</em></p>

A **discrete random variable** $X$ is a function $X : \Omega \to \mathcal{X}$
from the outcome space to some finite alphabet $\mathcal{X}$; it is the
measurement, and $\omega$ is the thing measured. Its **probability mass function**
(pmf) records how much total weight lands on each possible value,
$$
p_X(x) = \Pr[X = x] = \sum_{\omega \,:\, X(\omega) = x} p(\omega),
$$
and these masses sum to one over $\mathcal{X}$. We write $p(x)$ for $p_X(x)$
when no confusion can arise. The distinction between the outcome $\omega$ and the
measurement $X(\omega)$ looks pedantic now but becomes the whole point in §1.3,
where a *statistic* is simply a second measurement applied on top of the first.

It helps to fix three examples now and reuse them for the rest of the chapter.
The cleanest is a **fair die**, $X \in \{1,\ldots,6\}$ with $p_X(x) = 1/6$ for
every face — uniform, no structure, useful precisely because it is featureless.
The example that connects to the paper's experiments is the **income
classification problem** drawn from the UCI Adult census data: we sample one
individual $\omega$ from the population, and read off both a feature vector
$X(\omega)$ (age, education, occupation, and so on) and a binary income label
$Y(\omega) \in \{0,1\}$, where $1$ means the person earns more than \$50{,}000 a
year. To keep tables small we compress education into three levels, $E \in
\{\text{HS}, \text{Some-College}, \text{College+}\}$, and work with an
approximate joint distribution of the pair $(E, Y)$:

| | $Y = 0$ (≤50K) | $Y = 1$ (>50K) | marginal $p_E$ |
|---|---|---|---|
| $E = \text{HS}$ | 0.32 | 0.04 | **0.36** |
| $E = \text{Some-College}$ | 0.28 | 0.07 | **0.35** |
| $E = \text{College+}$ | 0.14 | 0.15 | **0.29** |
| marginal $p_Y$ | **0.74** | **0.26** | 1.00 |

Each interior cell is a joint probability: the entry $0.15$ says that 15% of the
population both holds a college degree and earns more than \$50K. The third
running example is a **traffic queue**. At the start of a randomly chosen
red-light phase, $Q \in \{0,1,2,3,4{+}\}$ is the queue length and $W \in
\{0,1,2,3\}$ is how many full phases a fresh arrival waits before clearing, with
joint distribution

| | $W=0$ | $W=1$ | $W=2$ | $W=3$ | $p_Q$ |
|---|---|---|---|---|---|
| $Q=0$ | 0.10 | 0.00 | 0.00 | 0.00 | **0.10** |
| $Q=1$ | 0.15 | 0.05 | 0.00 | 0.00 | **0.20** |
| $Q=2$ | 0.05 | 0.15 | 0.05 | 0.00 | **0.25** |
| $Q=3$ | 0.00 | 0.10 | 0.10 | 0.05 | **0.25** |
| $Q\ge4$ | 0.00 | 0.02 | 0.08 | 0.10 | **0.20** |
| $p_W$ | **0.30** | **0.32** | **0.23** | **0.15** | 1.00 |

## 1.2 Marginal and Conditional Distributions


<p align="center"><img src="illustrations/figures/p1_ch1_traffic_joint_v1.png" width="88%" alt="p1_ch1_traffic_joint_v1"></p>

<p align="center"><em>Joint distribution $p(D,L)$ on the traffic-queue example. Darker cells are more probable joint states.</em></p>

Given a joint pmf $p_{X,Y}$, the **marginal** of $X$ is recovered by summing the
other variable away, $p_X(x) = \sum_y p_{X,Y}(x,y)$ — collapsing the joint table
onto one axis by adding across the rows or down the columns. Reading the income
table, the marginal probability of a college degree is $p_E(\text{College+}) =
0.14 + 0.15 = 0.29$, and from the traffic table the marginal probability of
waiting exactly one phase is $p_W(1) = 0 + 0.05 + 0.15 + 0.10 + 0.02 = 0.32$.

The **conditional** distribution of $X$ given $Y = y$ restricts attention to the
sub-population where $Y = y$ and renormalises so the surviving probabilities sum
to one,
$$
p_{X\mid Y}(x \mid y) = \frac{p_{X,Y}(x,y)}{p_Y(y)}, \qquad p_Y(y) > 0.
$$
Asking for the income distribution of college-educated people, we divide that
row by its total: $p_{Y\mid E}(0 \mid \text{College+}) = 0.14/0.29 \approx 0.483$
and $p_{Y\mid E}(1 \mid \text{College+}) = 0.15/0.29 \approx 0.517$. Among the
college-educated the split is essentially a coin flip — strikingly different from
the population at large, where only 26% are positive. The traffic conditional is
just as concrete: arriving to a queue of three, the wait distribution is the
$Q=3$ row divided by $0.25$, namely $(0, 0.40, 0.40, 0.20)$ over
$W \in \{0,1,2,3\}$ — you cannot clear on this phase, and you will most likely
wait one or two.

Three confusions reliably trip up first readers here, and naming them in advance
is cheaper than discovering them later. The first is to treat $p_{X\mid Y}$ as a
single number; it is not. For each fixed $y$ it is an *entire distribution* over
$\mathcal{X}$, taking $|\mathcal{X}|$ values that sum to one — in the income case,
$p_{Y\mid E}(\cdot \mid \text{College+})$ is the *pair* $(0.483, 0.517)$, and no
single probability summarises it without first choosing which event you care
about. The second is to confuse marginalising with conditioning because both
start from a joint table: marginalising *sums* over a variable and shrinks the
table, whereas conditioning *divides* by a marginal and rescales one row to total
one. They are, if anything, opposite operations. The third is purely a matter of
hygiene: the conditional is undefined when $p_Y(y) = 0$, since dividing by the
probability of an impossible event makes no sense. In the paper this never bites,
because every partition cell is built to have positive mass, but the assumption
is worth checking whenever you write the formula down.

## 1.3 Statistics and the Partitions They Induce

A **statistic** is any deterministic function applied to a random variable: a
map $T : \mathcal{X} \to \mathcal{T}$ into some finite set, with $T \circ X$
again a random variable. Means, medians, maxima, hashes, cluster labels,
decision-tree leaf indices — all are statistics, and the single property that
matters is that $T$ is deterministic, so $T(x)$ is fixed once $x$ is known, with
no further coin-flipping.

Every statistic slices its domain into groups according to which value it
returns. The **partition induced by $T$** is the collection of preimages
$$
\Pi_T = \bigl\{ T^{-1}(t) : t \in T(\mathcal{X}) \bigr\}, \qquad
T^{-1}(t) = \{x : T(x) = t\},
$$
and because we only include values $t$ that $T$ actually attains, every one of
these **cells** is nonempty; they are pairwise disjoint and together cover
$\mathcal{X}$, which is exactly what it means to be a partition. The
indispensable observation is that the statistic and its induced partition carry
*the same information* in two languages: knowing $T(x)$ tells you which cell $x$
lies in, and knowing the cell tells you $T(x)$, but neither tells you *which*
element of the cell $x$ is. Coarsening to $T$ throws away exactly the
within-cell distinctions.

It is worth seeing this on the example the Companion Reader uses as its exit
test. For a fair die with $T(x) = x \bmod 2$, the map sends the three even faces
to $0$ and the three odd faces to $1$, so the induced partition is
$\bigl\{\{2,4,6\}, \{1,3,5\}\bigr\}$ — even versus odd — and the statistic
itself is a fair coin, $p_T(0) = p_T(1) = 1/2$. We compute the full conditional
$p_{X\mid T}$ at the end of the chapter; for now the qualitative point is that
once you learn the parity, you have narrowed $X$ from six possibilities to three
but learned nothing finer.

The same construction is what every partition-constant model in the paper is
secretly doing. A **decision stump** that splits on education is the statistic
$T_{\text{edu}}(x) = (\text{education level of }x)$, whose induced partition
groups individuals into the HS, Some-College, and College+ cells; any
leaf-constant tree rule must assign one predicted label per cell, the same label
to everyone with a high-school education regardless of how they otherwise differ.
A deeper tree that additionally splits on, say, age over forty corresponds to the
finer statistic $T(x) = (\text{education}, \mathbf{1}[\text{age}>40])$, with up
to six cells — more splits, finer partition, more freedom to fit the label. A
roadside sensor that reports queue length only as $\text{Low}/\text{Medium}/
\text{High}$ is the statistic bucketing $\{0,1\} / \{2,3\} / \{4{+}\}$; any
traffic decision based on it cannot tell a queue of zero from a queue of one,
not because the controller is weak but because the sensor's resolution is a hard
constraint — the induced partition is the system's expressivity bottleneck. And
in the paper's central setting, the depth-$L$ Weisfeiler–Leman colouring is the
statistic $T_{\text{WL},L}(v) = (\text{WL colour of }v)$, whose cells are the WL
equivalence classes; every depth-$L$ message-passing network, whatever its
weights, must emit one prediction per colour class.


<p align="center"><img src="illustrations/figures/p3_ch7_statistics_as_partitions_v1.png" width="90%" alt="p3_ch7_statistics_as_partitions_v1"></p>

<p align="center"><em>Four statistics on the same finite universe, each viewed as a partition. The constant statistic gives one cell (knows nothing); the identity gives singletons (knows everything). The label $f$ may agree on some cells and disagree on others — that is exactly what the per-cell error vector records.</em></p>


<p align="center"><img src="illustrations/figures/p3_ch12_wl_iterations_v1.png" width="95%" alt="p3_ch12_wl_iterations_v1"></p>

<p align="center"><em>1-WL colour refinement on a 6-vertex demo graph (two triangles sharing a vertex), depths 0–3.  Depth-$L$ MPNN must assign one prediction per colour class — this colour count is the cell budget of any depth-$L$ message-passing model.</em></p>

Several boundary behaviours of this construction deserve to be held in memory.
When $T$ is the **identity**, every point is its own cell and the partition is as
fine as possible; knowing $T(X)$ then pins $X$ exactly, which in modelling terms
is a rule that memorises every training point and attains zero training error by
construction. When $T$ is **constant**, there is a single cell containing
everything and the partition is as coarse as possible; knowing $T(X)$ tells you
nothing, which is the majority-class predictor whose error is the minority
probability. Most useful statistics sit between these poles, many-to-one but not
constant. The substantive case — and the entire subject of the paper — is when
$T$ is many-to-one and the label $f$ is *not* constant within some cell: then $T$
has discarded label-relevant information, no cell-constant predictor can be
perfect on that cell, and the question becomes precisely how much predictive
power the coarsening has cost.

A closing remark on vocabulary. The "information in $T$" can be described as the
function $T$, as the partition $\Pi_T$, or as the σ-algebra $\sigma(T)$ of all
unions of cells. In a continuous setting these three diverge and only the
σ-algebra language survives cleanly, which is why measure-theoretic texts speak
that way. In our finite world they carry identical information, and the paper
uses the partition picture throughout because it is the most concrete — a
partition is a colouring of the input space you can literally draw on a board.

## 1.4 The Exit Test, Worked in Full

Take the fair die $X \in \{1,\ldots,6\}$ and $T(x) = x \bmod 2$. The partition is
$\bigl\{\{2,4,6\}, \{1,3,5\}\bigr\}$ and $T$ has pmf $p_T(0) = p_T(1) = 1/2$, as
already noted. For the conditional pmf, observe that because $T$ is a
deterministic function of $X$, the joint mass factors as $p_{X,T}(x,t) = p_X(x)
\cdot \mathbf{1}[T(x) = t]$ — once $X = x$ is fixed, $T$ is forced. Dividing by
$p_T(t) = 1/2$, the conditional is uniform within each cell: $p_{X\mid T}(x \mid
0) = \tfrac{1/6}{1/2} = \tfrac13$ for each even $x$ and zero for odd $x$, and
symmetrically $p_{X\mid T}(x \mid 1) = \tfrac13$ for each odd $x$ and zero for
even $x$. Each conditional sums to one, as it must. The interpretation is the one
to carry forward: observing the parity tells you which cell you are in but leaves
$X$ uniform over the three survivors, so the statistic has reduced uncertainty
without eliminating it.

---

# Chapter 2 — Expectation, Conditioning, and the Tower Rule

## 2.1 Expectation and Its Linearity

For a real-valued random variable, the **expected value** is the
probability-weighted average $\mathbb{E}[X] = \sum_x x\, p_X(x)$, the long-run
mean. For a binary indicator this collapses to a probability: encoding the income
label as $0/1$ gives $\mathbb{E}[Y] = \Pr[Y=1] = 0.26$, and the traffic wait has
$\mathbb{E}[W] = 0(0.30) + 1(0.32) + 2(0.23) + 3(0.15) = 1.23$ phases. The single
most-used property is **linearity**, $\mathbb{E}[aX + bZ] = a\,\mathbb{E}[X] +
b\,\mathbb{E}[Z]$, which holds whether or not $X$ and $Z$ are independent and
follows immediately by regrouping the defining sum. The standing warning is that
linearity covers affine combinations only: in general $\mathbb{E}[f(X)] \ne
f(\mathbb{E}[X])$ for a nonlinear $f$, and the size and direction of that gap is
the subject of Jensen's inequality in Chapter 3.

## 2.2 Conditional Expectation, as a Number and as a Random Variable

Conditioning on a specific value gives a number: $\mathbb{E}[X \mid Y = y] =
\sum_x x\, p_{X\mid Y}(x \mid y)$, the average of $X$ over the stratum where
$Y = y$. Among college-educated individuals the expected income indicator is
$\mathbb{E}[Y \mid E = \text{College+}] = p_{Y\mid E}(1 \mid \text{College+})
\approx 0.517$, nearly double the unconditional $0.26$; given a queue of three the
expected wait is $\mathbb{E}[W \mid Q = 3] = 1(0.40) + 2(0.40) + 3(0.20) = 1.80$
phases, well above the unconditional $1.23$.

The step that separates fluent readers from stuck ones is recognising that
$\mathbb{E}[X \mid Y]$ — without a specific value plugged in — is itself a
*random variable*. It is the function $y \mapsto \mathbb{E}[X \mid Y = y]$
evaluated at the random $Y$: first chance realises some value $Y = y$, then we
read off the corresponding conditional mean. In the income example the three
group means are $g(\text{HS}) = 0.04/0.36 \approx 0.111$, $g(\text{SC}) =
0.07/0.35 = 0.200$, and $g(\text{C+}) = 0.15/0.29 \approx 0.517$, and
$\mathbb{E}[Y \mid E]$ is the random variable that equals whichever of these
matches the realised education level. In machine-learning language
$\mathbb{E}[Y \mid X]$ is the *regression function*, and for a binary label it is
exactly the posterior $\Pr[Y=1 \mid X = x]$; the Bayes-optimal classifier
predicts the positive label precisely when this posterior exceeds one half.

Conditioning on a *statistic* $T(X)$ rather than on $X$ itself is the move the
paper depends on. Because $T(X) = t$ exactly when $X$ falls in the cell
$T^{-1}(t)$, the conditional expectation $\mathbb{E}[Y \mid T(X)]$ is *constant
within each cell* and equals that cell's average label — it is the
piecewise-constant "cell-average map." For the income education partition it
assigns $0.111$ to everyone in the HS cell, $0.200$ to the Some-College cell, and
$0.517$ to the College+ cell. This is the best a cell-constant predictor can do:
unable to separate members of a cell, it falls back on the cell mean.

## 2.3 The Law of Total Expectation

Averaging the cell means back together recovers the global mean. The **law of
total expectation** states $\mathbb{E}[X] = \mathbb{E}\bigl[\mathbb{E}[X \mid
Y]\bigr]$, and its proof is a one-line interchange of summation order: expand
$\mathbb{E}[X\mid Y=y]$, weight by $p_Y(y)$, and the inner conditional masses
recombine with the marginal into the joint, which sums back to $p_X(x)$.
Numerically on the income data, $0.111(0.36) + 0.200(0.35) + 0.517(0.29) =
0.040 + 0.070 + 0.150 = 0.260$, exactly $\mathbb{E}[Y]$. The traffic check is
identical in spirit: the conditional means $\mathbb{E}[W\mid Q]$ across the five
queue lengths are $0, 0.25, 1.00, 1.80, 2.40$, and weighting by the queue masses
$0.10, 0.20, 0.25, 0.25, 0.20$ returns $0 + 0.05 + 0.25 + 0.45 + 0.48 = 1.23$.
The same identity is what lets the paper pass between the global Bayes error and a
sum of per-cell errors: writing $\varepsilon^* = \mathbb{E}_X[\min(p_{Y\mid
X}(1\mid X), p_{Y\mid X}(0 \mid X))]$ and replacing $X$ by the cell index $T(X)$
turns each per-instance minimum into a per-cell minimum, which is the first step
toward the bracket.

## 2.4 The Tower Property for Statistics

The **tower property** states that for a statistic $T$,
$$
\mathbb{E}\bigl[\mathbb{E}[X \mid T(Y)] \;\big|\; Y\bigr] = \mathbb{E}[X \mid T(Y)].
$$
In words: if you already know $Y$, then conditioning $\mathbb{E}[X\mid T(Y)]$
further on $Y$ changes nothing, because $T(Y)$ is already determined by $Y$ — you
knew its value the moment you knew $Y$. The proof is short and worth doing once.
Fix any $y$ and set $t = T(y)$. The quantity $\mathbb{E}[X \mid T(Y) = t]$ is a
*constant* once $t$ is fixed, and the conditional expectation of a constant given
$Y = y$ is that same constant; since $t = T(y)$ this is precisely
$\mathbb{E}[X\mid T(Y)]$ evaluated at $Y = y$. As $y$ was arbitrary, the identity
holds everywhere.

What the property encodes is an information hierarchy: knowing $Y$ is strictly
more than knowing $T(Y)$ unless $T$ is injective, and the finer estimator
$\mathbb{E}[X\mid Y]$ refines the coarser $\mathbb{E}[X\mid T(Y)]$. Concretely the
coarse estimator is obtained from the fine one by a further round of averaging
within cells, $\mathbb{E}[X \mid T(Y) = t] = \mathbb{E}\bigl[\mathbb{E}[X\mid Y]
\mid T(Y) = t\bigr]$ — the cell-average of the cell-averages — and information is
shed at each level of coarsening.

This is also the right place to flag a subtle failure mode the Companion Reader
warns about. The tower property holds because $T$ is a function of $Y$ *alone*.
If instead $T$ depended on some exogenous randomness — say a coin flip
independent of $Y$ — then $T(Y)$ would no longer be determined by $Y$, the step
"$\mathbb{E}[X\mid T(Y)=t]$ is constant given $Y=y$" would fail, and the popular
shortcut of writing $\mathbb{E}[X\mid T(Y)] = \mathbb{E}[\mathbb{E}[X\mid Y]\mid
T(Y)]$ and then "dropping the inner conditioning" becomes invalid. The
determinism of statistics established in §1.3 is exactly what keeps the tower
property safe.

## 2.5 Why Coarsening Costs You

<p align="center"><img src="illustrations/figures/p1_ch2_cost_of_coarsening_v1.png" width="88%" alt="p1_ch2_cost_of_coarsening_v1"></p>

<p align="center"><em>Coarsening $E\to E'$ raises the conditional entropy: the two merged cells mix label-positive and label-negative individuals, destroying information.</em></p>
: Conditioning on $Y$ versus on $T(Y)$

The single most consequential distinction in Part 1 is between conditioning on
$Y$ and on $T(Y)$, and getting it wrong derails everything downstream.
Conditioning on $Y$ produces $\mathbb{E}[X\mid Y]$, a function that takes a
different value for each distinct $y$; conditioning on $T(Y)$ produces
$\mathbb{E}[X\mid T(Y)]$, a function *constant on each cell*. In the income
example $\mathbb{E}[Y \mid X]$ is the posterior $\Pr[Y=1\mid X=x]$ varying across
every individual, while $\mathbb{E}[Y\mid E]$ takes only three values, one per
education group — a coarsened version of the former. The reason this matters for
the Bayes error is that the best predictor with full information acts on the
fine posterior, whereas a cell-constant predictor is forced to act on the cell
average, and if within a cell the posterior straddles one half for different
members, the cell average can sit near one half — near total uncertainty — even
though individual-level prediction would be nearly perfect.

A numerical illustration makes the loss vivid, and this is the example I am
correcting from an earlier draft. Suppose a cell $C$ splits into two kinds of
member: 60% of the cell's mass are people whose true posterior is
$\Pr[Y=1\mid X=x] = 0.90$, and the remaining 40% have $\Pr[Y=1\mid X=x] = 0.10$.
A predictor that sees the full features treats the two kinds separately and errs
with probability $\min(0.90, 0.10) = 0.10$ on each, for a within-cell error of
10% either way. A predictor that sees only the cell label has access to a single
number, the cell-average posterior $0.60(0.90) + 0.40(0.10) = 0.58$. Since $0.58$
exceeds one half, the best cell-constant rule predicts the positive label for the
entire cell, and it is wrong exactly on the members whose true label is negative
— a fraction $1 - 0.58 = 0.42$ of the cell. The cell-constant restriction has
therefore driven the error from 10% to **42%, more than quadrupling it**. (The
earlier draft misstated this as 40%, reasoning that "the 40 negative individuals"
are misclassified; that is wrong, because the 40% low-posterior members are only
90% negative and some of the 60% high-posterior members are negative too. The
correct figure is one minus the cell-average posterior, $0.42$.) The quantity the
paper calls the partition-conditional entropy is precisely a measure of this
within-cell mixing, and its Theorem 1 will pin, from both sides, how much of the
mixing converts into irreducible error.

---

# Chapter 3 — Jensen, Hoeffding, Bootstrap, and Bonferroni

## 3.1 Jensen's Inequality


<p align="center"><img src="illustrations/figures/p1_ch3_jensen_chord_v1.png" width="88%" alt="p1_ch3_jensen_chord_v1"></p>

<p align="center"><em>Jensen's inequality visualised for the concave $H_{\rm bin}$. The chord between two pmf points lies below the curve; the expected entropy (curve) exceeds the entropy of the mixture (chord).</em></p>

A function is **convex** if it lies below each of its chords — formally
$f(\lambda x + (1-\lambda)y) \le \lambda f(x) + (1-\lambda)f(y)$ for
$\lambda \in [0,1]$, equivalently $f'' \ge 0$ when twice differentiable — with
the squared loss $x^2$, the exponential $e^x$, the absolute value, and the
negative log $-\log x$ as the standard instances. A function is **concave** when
$-f$ is convex, the log, the square root, and the binary entropy
$H_{\mathrm{bin}}$ being the cases that recur in the paper. **Jensen's
inequality** then says $\mathbb{E}[f(X)] \ge f(\mathbb{E}[X])$ for convex $f$ and
the reverse, $\mathbb{E}[f(X)] \le f(\mathbb{E}[X])$, for concave $f$; the proof
draws the supporting line at $\mu = \mathbb{E}[X]$, which lies below a convex $f$
everywhere, and takes expectations. Equality holds only when $f$ is affine on the
support of $X$ or when $X$ is degenerate.

The convex direction is the variance bound in disguise — $\mathbb{E}[I^2] \ge
(\mathbb{E}[I])^2$, the gap being $\mathrm{Var}[I]$ — and the queue-theoretic
"nonlinearity penalty," where if wait grows convexly in load then average wait
$\mathbb{E}[Q^{1.5}] \ge (\mathbb{E}[Q])^{1.5}$ exceeds the wait at average load.
The concave direction is the one the paper leans on: because $H_{\mathrm{bin}}$
is strictly concave, the *average* per-cell entropy is at most the entropy of the
*average* positive rate, $\mathbb{E}[H_{\mathrm{bin}}(P)] \le
H_{\mathrm{bin}}(\mathbb{E}[P])$, which is exactly the step that produces the
lower (Fano) side of the bracket. The recurring mistake is to memorise Jensen in
the convex direction and forget that concave functions flip it; the mnemonic is
that a downward-bulging curve sits above the average of its sampled points, so
the function-of-the-average lands higher than the average-of-the-function.

## 3.2 Hoeffding's Inequality


<p align="center"><img src="illustrations/figures/p1_ch3_hoeffding_rate_v1.png" width="88%" alt="p1_ch3_hoeffding_rate_v1"></p>

<p align="center"><em>Hoeffding half-width $\varepsilon(n,K,\delta)$ as a function of $n$ for several alphabet sizes $K$ (log scale).</em></p>

In practice one estimates a population quantity — a classifier's error rate, the
fraction of a population above an income threshold, an average wait — from a
finite sample, and Hoeffding's inequality says how far the sample mean can
plausibly stray. For independent $X_1, \ldots, X_n$ with each $X_i \in [a,b]$,
sample mean $\bar X$, and true mean $\mu$, the two-sided bound is
$$
\Pr\bigl[|\bar X - \mu| \ge t\bigr] \le 2\exp\!\left(\frac{-2nt^2}{(b-a)^2}\right),
$$
with the one-sided version dropping the factor of two. The exponent rewards
more samples and a larger deviation target and penalises a wider range, and the
constant $2(b-a)^2$ in the denominator is the piece to commit to memory.

A worked case fixes the scale. A classifier tested on $n = 1000$ fresh examples
has each error indicator in $[0,1]$, so $b - a = 1$; asking whether the true error
lies within $\pm 0.03$ of the observed rate gives $2e^{-2(1000)(0.03)^2} =
2e^{-1.8} \approx 0.33$ — a one-in-three chance of being off by three points,
which is not yet reassuring. Demanding 95% confidence and solving $2e^{-2000t^2}
= 0.05$ yields $t \approx 0.043$, so at a thousand examples Hoeffding certifies
the estimate to within about four points. The bound is honest but conservative:
on a smaller sample it can even be vacuous. Estimating the income-above-50K
fraction from $n = 500$ at the tight precision $t = 0.02$ gives $2e^{-2(500)
(0.0004)} = 2e^{-0.4} \approx 1.34$, a "probability" exceeding one and therefore
useless; the same calculation read backward gives a sample-complexity rule, since
95% confidence at $\pm 0.05$ needs $n \ge \ln(40)/(2 \cdot 0.0025) \approx 738$
examples. The price of Hoeffding's distribution-freeness is that it uses only the
range $[a,b]$ and ignores the variance, where the sharper Bernstein bound would
exploit it; that gap is what makes Hoeffding noticeably wider than the bootstrap
interval of the next section.

## 3.3 The Bootstrap Percentile Interval


<p align="center"><img src="illustrations/figures/p1_ch3_hoeffding_vs_bootstrap_v1.png" width="88%" alt="p1_ch3_hoeffding_vs_bootstrap_v1"></p>

<p align="center"><em>Bootstrap percentile interval vs. Hoeffding on the income problem. Bootstrap is roughly $2.7\times$ narrower while achieving the same nominal coverage.</em></p>

Because Hoeffding ignores the shape of the distribution, it overpays for
quantities like proportions whose variance $p(1-p) \le 1/4$ is far below the
worst the range allows. The bootstrap adapts to the data's actual variability by
reusing the sample to simulate the sampling distribution of the estimator. Given
a sample and a statistic $\widehat\theta$, one draws $B \ge 1000$ resamples of the
same size *with replacement*, recomputes the statistic on each, sorts the
resulting values, and reports the interval running from the $(\alpha/2)$ to the
$(1-\alpha/2)$ empirical quantile; for 95% coverage that is the 2.5th to the
97.5th percentile. Estimating the income-above-50K fraction from $n = 500$ with
$\widehat p = 0.24$, a bootstrap run might place the 2.5th and 97.5th percentiles
near $0.204$ and $0.278$, a width of about $0.074$, against the Hoeffding interval
$[0.197, 0.283]$ of width $0.086$ — roughly 14% narrower here, and on the UCI
Adult subpopulations the paper reports the Hoeffding-to-bootstrap width ratio
averaging about $2.72$.

The two methods sit on opposite sides of a trade-off you must keep straight.
Hoeffding is *guaranteed* for any distribution at any sample size but can be far
too wide; the bootstrap is *asymptotically* valid — trustworthy as $n$ grows —
but can understate uncertainty when $n$ is small, when the statistic has heavy
tails, or when it depends on extreme quantiles like a sample maximum, which the
bootstrap notoriously mis-sizes. The paper's experiments run at large $n$, where
the bootstrap is well justified, while its finite-sample *theorem* falls back on
Hoeffding precisely because validity there must be unconditional. Conflating a
bootstrap percentile with a Hoeffding confidence interval — treating one as the
other — is a recipe for under-conservative claims, and the Companion Reader calls
it out as a common error.

## 3.4 The Bonferroni / Union Bound

When a partition has $K$ cells and you want a confidence interval for the error in
*every* cell to hold simultaneously, you must spend your error budget across all
of them. The **union bound** says $\Pr[\bigcup_k A_k] \le \sum_k \Pr[A_k]$, so if
each per-cell interval is allowed to fail with probability $\alpha/K$, the chance
that *any* of the $K$ fails is at most $\alpha$ — the **Bonferroni correction**.
The cost is a modest widening of each interval. Consider a tree with $K = 10$
leaves and a target of 95% simultaneous confidence, so $\alpha = 0.05$ and each
leaf is held to level $\alpha/K = 0.005$; inverting the two-sided Hoeffding bound
$2e^{-2n_k t^2} = \alpha/K$ gives a half-width $t = \sqrt{\ln(2K/\alpha)/(2n_k)} =
\sqrt{\ln(400)/(2n_k)}$, which for a leaf of $n_k = 200$ examples is about
$0.122$ and for $n_k = 2000$ about $0.039$. Against the single-leaf interval at
the same overall confidence, whose half-width is $\sqrt{\ln(2/\alpha)/(2n_k)} =
\sqrt{\ln(40)/(2n_k)}$, the simultaneous requirement inflates every interval by
the factor $\sqrt{\ln(400)/\ln(40)} = \sqrt{5.99/3.69} \approx \mathbf{1.27}$ —
about 27% wider. (An earlier draft quoted 33% here by mixing a one-sided
convention into a two-sided calculation; under the consistent two-sided
convention the factor is $1.27$.)

The same arithmetic on the income partition's three education groups is gentler.
At 95% simultaneous confidence each group is held to $1 - 0.05/3 \approx 98.3\%$,
and a group of $n_k = 1000$ at half-width $t = \sqrt{\ln(120)/2000} \approx
0.049$ widens only slightly from the single-group $0.043$, a 14% cost for $K = 3$.
Two limits frame the behaviour: at $K = 1$ the correction does nothing, $\alpha/1
= \alpha$; at the other extreme, $K = n$ with one cell per point demands each
interval hold at level $\alpha/n$, which with one observation per cell leaves
nothing to estimate, and the correction collapses. As a partition refines, $K$
grows and the Bonferroni penalty grows like $\sqrt{\log K}$, which is the precise
sense in which finer partitions are more expressive but demand more data per cell
to certify — the tension that resurfaces in the paper's finite-sample theorem.
Finally, the union bound is valid regardless of how the $K$ events depend on one
another, since it uses only their marginal probabilities; it is conservative when
they are negatively correlated and still valid, if loose, when they are
positively correlated, and sharper dependence-aware corrections exist at the cost
of extra computation. A last clarification worth internalising is that Bonferroni
controls *events*, not *values*: it guarantees that all intervals cover at once,
but two individually valid intervals can still leave a downstream comparison
between them unresolved.

---

# Part 1 Exit Tests

**Exit Test 1.1 (Random variables and statistics).** For the fair die with
$T(x) = x \bmod 2$, write the partition, the pmf of $T$, and the conditional
$p_{X\mid T}$, verify each conditional sums to one, and compute
$\mathbb{E}[X\mid T = 0]$ and $\mathbb{E}[X \mid T = 1]$. *(Answers: partition
$\{\{2,4,6\},\{1,3,5\}\}$; $p_T(0)=p_T(1)=1/2$; $p_{X\mid T}(\cdot\mid 0)=1/3$ on
$\{2,4,6\}$ and $0$ elsewhere, symmetrically for $t=1$; each sums to one;
$\mathbb{E}[X\mid T=0] = 4$ and $\mathbb{E}[X\mid T=1] = 3$.)*

**Exit Test 1.2 (Expectation and conditioning).** Using the income table,
compute the three group means $\mathbb{E}[Y\mid E]$, verify the law of total
expectation returns $\mathbb{E}[Y] = 0.26$, and explain in one sentence why
$\mathbb{E}[Y\mid E]$ is a coarsening of $\mathbb{E}[Y\mid X]$ for the full
feature vector $X$.

**Exit Test 1.3 (Concentration).** For $n = 500$ and range $[0,1]$, find the
half-width $t$ giving a two-sided Hoeffding bound of $0.05$. Then, splitting the
500 samples across $K = 5$ equal cells of $100$ each, find the per-cell
half-width needed for 95% *simultaneous* confidence by Bonferroni. Finally, state
whether $H_{\mathrm{bin}}(p)$ is convex or concave and write Jensen's inequality
for it in one line.

---

# Summary Table — Part 1 Formulae and Their Roles

| Object | Definition | Role in the paper |
|---|---|---|
| Conditional pmf | $p_{X\mid Y}(x\mid y) = p_{X,Y}(x,y)/p_Y(y)$ | Defines per-cell label distributions |
| Statistic / induced partition | $\Pi_T = \{T^{-1}(t): t \in T(\mathcal{X})\}$ | The model's expressivity bottleneck |
| Conditional expectation | $\mathbb{E}[Y\mid T(X)]$, constant on cells | Best cell-constant predictor = cell mean |
| Law of total expectation | $\mathbb{E}[X] = \mathbb{E}[\mathbb{E}[X\mid Y]]$ | Global error as a sum of per-cell errors |
| Tower property | $\mathbb{E}[\mathbb{E}[X\mid T(Y)]\mid Y] = \mathbb{E}[X\mid T(Y)]$ | Coarse statistics discard information |
| Jensen (concave $H_{\mathrm{bin}}$) | $\mathbb{E}[H_{\mathrm{bin}}(P)] \le H_{\mathrm{bin}}(\mathbb{E}[P])$ | Produces the Fano lower bound |
| Hoeffding | $\Pr[|\bar X-\mu|\ge t]\le 2e^{-2nt^2/(b-a)^2}$ | Unconditional finite-sample certificate |
| Bootstrap percentile | quantiles of the resampled $\widehat\theta$ | Tighter empirical intervals at large $n$ |
| Bonferroni | each cell at $\alpha/K$ ⟹ all $K$ at $\alpha$; width $\propto\sqrt{\log K}$ | Simultaneous per-cell coverage |


---

# Part 2 — Information Theory You Actually Use
## A Step-by-Step Textbook Treatment for the Companion Reader

> **What this document is.** This expands Macro-tasks 2.1–2.3 of the Companion
> Reader into a self-contained chapter, continuing the chapter numbering from
> Part 1 (which ended at Chapter 3). The same income-classification and
> traffic-queue examples from Part 1 reappear here so that the abstract
> information-theoretic quantities stay anchored to something concrete. The
> goal is threefold: that you can *recite* every definition cold, *mechanically
> compute* every quantity by hand on a small table, and *reproduce every proof*
> on a board with no gaps. The two central inequalities of the whole paper —
> Fano and Hellman–Raviv — are proved here in full, and the chapter closes by
> assembling them into the paper's Theorem 1.

---

# Chapter 4 — Entropies

## 4.0 The One Question Entropy Answers

Before any formula, fix the intuition. Entropy measures **uncertainty**, and
the cleanest operational reading is: *if I must guess the value of a random
variable, and I am scored by how surprised I am when the truth is revealed,
how much surprise should I expect on average?* A fair coin is more uncertain
than a coin that lands heads 99% of the time, and entropy is the number that
makes "more uncertain" precise. Everything in this chapter is a variation on
that single theme — average surprise (Shannon), worst-case surprise
(min-entropy), or surprise-on-a-second-guess (collision entropy) — and the
entire reason the paper uses entropy at all is that the uncertainty left in the
label $f$ *after* you know which partition cell a point falls in is exactly
what limits how well any cell-constant model can predict $f$.

Throughout, logarithms are base 2 unless stated otherwise, so entropy is
measured in **bits**. One bit is the uncertainty of a single fair coin flip.

## 4.1 Shannon Entropy

**Definition 4.1 (Shannon entropy).** Let $X$ be a discrete random variable
with pmf $p_X$ on a finite alphabet $\mathcal{X}$. Its **Shannon entropy** is
$$
H(X) \;=\; -\sum_{x \in \mathcal{X}} p_X(x)\,\log_2 p_X(x).
$$
By convention $0 \log_2 0 = 0$, justified by the limit
$\lim_{t \to 0^+} t \log_2 t = 0$. This convention matters: it is what makes a
deterministic variable have entropy exactly zero rather than an undefined
expression.

The quantity $-\log_2 p_X(x)$ is called the **surprise** or **self-information**
of the outcome $x$. A rare outcome (small $p$) carries large surprise; a certain
outcome ($p=1$) carries zero surprise. Shannon entropy is then nothing more than
the *expected surprise*, $H(X) = \mathbb{E}[-\log_2 p_X(X)]$. Reading entropy as
"expected surprise" is the single most useful mental model, because it
immediately explains the convention $0 \log 0 = 0$ (an impossible outcome never
occurs, so its infinite surprise is never felt) and it explains why entropy is
always nonnegative (surprise is never negative).

**Worked computation (the die).** For a fair die, $p_X(x) = 1/6$ for each of the
six faces, so every outcome carries the same surprise $-\log_2(1/6) = \log_2 6$,
and the average is
$$
H(X) = -\sum_{x=1}^{6} \tfrac{1}{6}\log_2 \tfrac{1}{6} = \log_2 6 \approx 2.585 \text{ bits}.
$$
You would need on average about 2.585 yes/no questions to pin down the face.

**Worked computation (the income label).** Recall from Part 1 that the income
label $Y \in \{0,1\}$ has $\Pr[Y=1] = 0.26$. Then
$$
H(Y) = -0.26\log_2 0.26 - 0.74\log_2 0.74 \approx 0.505 + 0.322 = 0.827 \text{ bits}.
$$
A single income label carries about 0.83 bits of uncertainty — less than one
full coin flip, because the label is skewed toward 0.

**Two structural facts you must internalise.** First, entropy is bounded below
by zero, with $H(X) = 0$ if and only if $X$ is deterministic (some outcome has
probability 1). Second, entropy is bounded above by $\log_2|\mathcal{X}|$, with
equality if and only if $X$ is uniform. Uncertainty is largest when no outcome
is favoured and smallest when one outcome is certain. Both bounds are instances
of Jensen's inequality applied to the concave $\log$, which is exactly the tool
Part 1 prepared.

**Edge case (a near-deterministic variable).** If $\Pr[Y=1] = 0.001$, then
$H(Y) = -0.001\log_2 0.001 - 0.999\log_2 0.999 \approx 0.0099 + 0.0014 \approx
0.011$ bits. Almost all the (tiny) entropy comes from the *rare* event, because
the rare event's enormous surprise $-\log_2 0.001 \approx 9.97$ bits is weighted
by its small probability. This is a recurring theme: the contribution of an
outcome to entropy is a product of its probability and its surprise, and these
two factors pull in opposite directions.

## 4.2 Binary Entropy and Its Inverse


<p align="center"><img src="illustrations/figures/p2_ch4_entropy_main_v1.png" width="88%" alt="p2_ch4_entropy_main_v1"></p>

<p align="center"><em>$H_{\rm bin}(p)$ on $[0,1]$: concave, symmetric, peak 1 bit at $p=\tfrac12$, zero at the deterministic endpoints.  Also shown: the Jensen chord illustrating $H_{\rm bin}(\lambda p + (1-\lambda)q) \ge \lambda H_{\rm bin}(p) + (1-\lambda)H_{\rm bin}(q)$.</em></p>

The paper's labels are binary, so one special case of Shannon entropy does all
the work and deserves its own name.

**Definition 4.2 (Binary entropy function).** For $p \in [0,1]$,
$$
H_{\mathrm{bin}}(p) \;=\; -p\log_2 p - (1-p)\log_2(1-p).
$$
This is just $H(Y)$ for a binary variable with $\Pr[Y=1] = p$.

Four properties of $H_{\mathrm{bin}}$ control nearly every argument in the paper,
and you should be able to draw its graph from memory. It is **strictly concave**
on $[0,1]$ (its second derivative is negative throughout the open interval). It
is **symmetric about $1/2$**, meaning $H_{\mathrm{bin}}(p) = H_{\mathrm{bin}}(1-p)$,
because a coin biased $p$-to-heads is exactly as uncertain as one biased
$p$-to-tails. It attains its **maximum value of 1 at $p = 1/2$** (the fair coin,
maximal uncertainty) and its **minimum value of 0 at the two endpoints**
$p \in \{0,1\}$ (a certain outcome). And it is **strictly increasing on
$[0, 1/2]$** and strictly decreasing on $[1/2, 1]$.

The symmetry is not a cosmetic remark; it is load-bearing. In the paper, each
cell $C$ has a positive fraction $P_C$ and a Bayes error $e_C = \min(P_C, 1-P_C)
\in [0,1/2]$. Because $H_{\mathrm{bin}}(P_C) = H_{\mathrm{bin}}(1 - P_C) =
H_{\mathrm{bin}}(e_C)$, the partition-conditional entropy can be written
interchangeably in terms of the raw fraction $P_C$ or the error $e_C$. The
ability to swap $P_C$ for $e_C$ inside $H_{\mathrm{bin}}$ is what lets the lower
bound of the bracket be phrased directly in terms of error.

**Worked values you will reuse.** Three evaluations appear repeatedly:
$H_{\mathrm{bin}}(1/4) \approx 0.8113$, $H_{\mathrm{bin}}(0.26) \approx 0.827$,
and the special value $H_{\mathrm{bin}}(1/5) \approx 0.7219$ that turns out to
govern the width of the entire bracket (Chapter 5).

**The inverse, and why we restrict to one branch.** Because
$H_{\mathrm{bin}}$ is not one-to-one on all of $[0,1]$ — it takes each value in
$(0,1)$ twice, once on each side of $1/2$ — it has no inverse there. But on the
**increasing branch** $[0,1/2]$ it is a continuous strictly increasing
bijection onto $[0,1]$, and therefore has a well-defined inverse
$$
H_{\mathrm{bin}}^{-1} : [0,1] \to [0,1/2].
$$
This is the inverse the paper means whenever it writes $H_{\mathrm{bin}}^{-1}$.
Geometrically, $H_{\mathrm{bin}}^{-1}$ is the reflection of the left half of the
binary-entropy curve across the diagonal. A fact we will need in Chapter 5:
the inverse of a concave increasing function is **convex** and increasing, so
$H_{\mathrm{bin}}^{-1}$ is convex, with $H_{\mathrm{bin}}^{-1}(0) = 0$ and
$H_{\mathrm{bin}}^{-1}(1) = 1/2$.

**Mental exercise.** Without computing, decide which is larger,
$H_{\mathrm{bin}}(0.1)$ or $H_{\mathrm{bin}}(0.4)$. Since both arguments are on
the increasing branch and $0.4 > 0.1$, the answer is $H_{\mathrm{bin}}(0.4)$ —
the coin closer to fair is more uncertain. Confirm numerically: $0.469$ versus
$0.971$.

## 4.3 Conditional Entropy — The Quantity the Paper Actually Bounds

Everything so far concerned a single variable. The paper is about uncertainty
*after partial information is revealed*, which is conditional entropy.

**Definition 4.3 (Conditional entropy).** First, conditioning on a specific
value: the entropy of $X$ within the stratum $\{Y = y\}$ is
$$
H(X \mid Y = y) = -\sum_x p_{X \mid Y}(x \mid y)\,\log_2 p_{X \mid Y}(x \mid y),
$$
which is just the Shannon entropy of the conditional distribution from Part 1.
The **conditional entropy** $H(X \mid Y)$ averages these stratum-entropies
according to how likely each stratum is:
$$
H(X \mid Y) = \sum_{y} p_Y(y)\, H(X \mid Y = y).
$$

The structure to notice — and the reason Part 1 spent so long on conditional
expectation — is that $H(X \mid Y)$ is exactly an *expectation over cells of a
within-cell uncertainty*. This is the same shape as the law of total
expectation, with "uncertainty in this cell" playing the role of the
cell-conditional quantity.

**The identity that connects this chapter to the paper.** Take $X = f$ (the
binary label) and let the conditioning variable be the cell index $C(v)$
produced by the partition $\Pi$. Then within cell $C$ the label is a binary
variable with positive fraction $P_C$, so $H(f \mid C(v) = C) =
H_{\mathrm{bin}}(P_C)$, and the cell $C$ has probability $q_C$. Substituting,
$$
H(f \mid \Pi) \;:=\; H(f \mid C(v)) \;=\; \sum_{C} q_C\, H_{\mathrm{bin}}(P_C)
\;=\; \sum_C q_C\, H_{\mathrm{bin}}(e_C).
$$
This is **the** partition-conditional entropy of the paper. It is not a new or
exotic object; it is ordinary conditional entropy of the label given the cell,
and it equals the average within-cell binary entropy. It is zero exactly when
every cell is monochromatic (each cell is pure, $P_C \in \{0,1\}$, no
within-cell label uncertainty) and equals 1 exactly when every cell is a fair
coin ($P_C = 1/2$, maximal within-cell mixing).

**Worked computation (income, education partition).** Using the Part 1 income
table with education as the partitioning statistic, the within-group positive
fractions are $P_{\mathrm{HS}} = 0.04/0.36 \approx 0.111$,
$P_{\mathrm{SC}} = 0.07/0.35 = 0.200$, and $P_{\mathrm{C+}} = 0.15/0.29 \approx
0.517$, with group masses $0.36$, $0.35$, $0.29$. Then
$$
H(f \mid \Pi) = 0.36\,H_{\mathrm{bin}}(0.111) + 0.35\,H_{\mathrm{bin}}(0.200) + 0.29\,H_{\mathrm{bin}}(0.517).
$$
Evaluating each term, $H_{\mathrm{bin}}(0.111) \approx 0.503$,
$H_{\mathrm{bin}}(0.200) \approx 0.722$, and $H_{\mathrm{bin}}(0.517) \approx
0.999$, so
$$
H(f \mid \Pi) \approx 0.36(0.503) + 0.35(0.722) + 0.29(0.999) \approx 0.181 + 0.253 + 0.290 = 0.724 \text{ bits}.
$$
Keep this number $0.724$; we will run it through

<p align="center"><img src="illustrations/figures/p2_ch4_cond_entropy_decomp_v1.png" width="72%" alt="p2_ch4_cond_entropy_decomp_v1"></p>

<p align="center"><em>Conditional entropy decomposition $H(f\mid\Pi)=\sum_C q_C H_{\rm bin}(P_C)$ on the income partition.  Dashed line: prior $H(Y)=0.827$; gap is mutual information $I(Y;E)\approx 0.103$ bits.</em></p>
 the bracket in Chapter 5 and
recover the actual Bayes error of the income problem.

**Conditioning reduces entropy on average — but not always pointwise.** A
theorem you will use constantly is that $H(X \mid Y) \le H(X)$: on average,
learning $Y$ never increases your uncertainty about $X$. This is again Jensen
applied to the concave $H_{\mathrm{bin}}$ (it is precisely the lower-bound
computation in the proof of Theorem 1). But there is a subtlety that trips up
almost everyone the first time, and it is worth stating sharply.

**Confusing case (a single stratum can be more uncertain).** The inequality
$H(X \mid Y) \le H(X)$ is about the *average* over $Y$. For a *particular* value
$y$, it is entirely possible that $H(X \mid Y = y) > H(X)$. Learning a specific
piece of news can leave you more confused than you started, as long as *other*
news leaves you correspondingly clearer, so that the weighted average still
falls. Concretely in the income example, the overall label entropy is $H(Y)
\approx 0.827$, but conditioning on $E = \mathrm{C+}$ gives $H(Y \mid E =
\mathrm{C+}) \approx 0.999$ — knowing someone has a college degree makes their
income label *harder* to predict, because it pushes the positive fraction toward
the maximally-uncertain $1/2$. Yet the *average* conditional entropy $0.724$ is
below $0.827$, because the high-school and some-college strata are much purer.
The moral: never confuse "conditioning reduces entropy" (true on average) with
"every observation reduces entropy" (false).

**Edge cases.** Two boundary behaviours are worth committing to memory.
$H(X \mid X) = 0$, since once you know $X$ there is nothing left to be uncertain
about. And $H(X \mid Y) = H(X)$ holds if and only if $X$ and $Y$ are
independent, since then $Y$ carries no information about $X$ and every stratum
looks like the unconditional distribution.

## 4.4 Mutual Information

Conditional entropy measures uncertainty *remaining*; its complement measures
uncertainty *removed*.

**Definition 4.4 (Mutual information).**
$$
I(X;Y) = H(X) - H(X \mid Y).
$$
This is the average number of bits that observing $Y$ removes from your
uncertainty about $X$. A foundational symmetry, provable from the chain rule of
the next section, is that information is mutual: $I(X;Y) = I(Y;X) = H(Y) -
H(Y \mid X)$. Mutual information is always nonnegative, $I(X;Y) \ge 0$, with
equality if and only if $X$ and $Y$ are independent — which is just a restatement
of "conditioning reduces entropy on average."

**Worked computation (income).** With $H(Y) \approx 0.827$ and
$H(Y \mid E) \approx 0.724$ from above,
$$
I(Y; E) = 0.827 - 0.724 \approx 0.103 \text{ bits}.
$$
Knowing a person's education level removes about 0.10 bits of uncertainty about
their income label — a modest but real amount.

**Why this matters for the paper.** The paper notes that a decision tree's
information-gain splitting criterion is exactly the *reduction in
$H(f \mid \Pi)$ when a cell is refined by a candidate split*, which is to say
the mutual information between the label and the proposed split. CART is, in
this language, greedily maximising mutual information one split at a time. The
bracket converts that internal, training-time quantity into an external error
guarantee: the same $H(f \mid \Pi)$ the tree learner is already minimising is
the quantity that two-sidedly controls the Bayes error.

## 4.5 The Chain Rule

**Theorem 4.1 (Chain rule for entropy).**
$$
H(X, Y) = H(X) + H(Y \mid X).
$$
The joint uncertainty in the pair equals the uncertainty in $X$ plus the
uncertainty that remains in $Y$ once $X$ is known.

**Proof.** Write the joint entropy and factor the joint pmf as
$p_{X,Y}(x,y) = p_X(x)\,p_{Y \mid X}(y \mid x)$:
$$
H(X,Y) = -\sum_{x,y} p_{X,Y}(x,y) \log_2 \big(p_X(x)\,p_{Y\mid X}(y\mid x)\big).
$$
Split the logarithm of the product into a sum of logarithms:
$$
= -\sum_{x,y} p_{X,Y}(x,y)\log_2 p_X(x) \;-\; \sum_{x,y} p_{X,Y}(x,y)\log_2 p_{Y\mid X}(y\mid x).
$$
In the first sum, $\log_2 p_X(x)$ does not depend on $y$, so summing
$p_{X,Y}(x,y)$ over $y$ collapses it to $p_X(x)$, and the first term becomes
$-\sum_x p_X(x)\log_2 p_X(x) = H(X)$. The second term is, by the definition of
conditional entropy, exactly $H(Y \mid X)$. Adding gives the claim. $\square$

Iterating the chain rule decomposes the entropy of many variables one at a time,
$H(X_1, \ldots, X_n) = \sum_{i=1}^n H(X_i \mid X_1, \ldots, X_{i-1})$, which is
the engine behind the data-processing inequality we need for Fano.

## 4.6 Rényi Entropies and the Min-Entropy


<p align="center"><img src="illustrations/figures/p2_ch4_renyi_family_v1.png" width="88%" alt="p2_ch4_renyi_family_v1"></p>

<p align="center"><em>Rényi family on the distribution $(0.55,0.25,0.15,0.05)$: $R_0 \ge H \ge R_2 \ge R_\infty$.  Shannon entropy is the continuous bridge between the extremes.</em></p>

Shannon entropy is one member of a family, and the paper's *target* quantity —
Bayes error — is governed by a different member of that family. Understanding
which is which is the crux of Macro-task 2.1, so we build the family explicitly.

**Definition 4.5 (Rényi entropy of order $\alpha$).** For $\alpha \in (0,\infty)$
with $\alpha \ne 1$,
$$
R_\alpha(X) = \frac{1}{1 - \alpha}\,\log_2\!\Big(\sum_x p_X(x)^\alpha\Big).
$$
The parameter $\alpha$ controls how strongly the definition weights high-
versus low-probability outcomes. The family is a single dial, and three settings
of that dial have names and operational meanings.

**The limit $\alpha \to 1$ is Shannon entropy.** A short application of
l'Hôpital's rule shows $\lim_{\alpha \to 1} R_\alpha(X) = H(X)$, which is why the
definition excludes $\alpha = 1$ — that point is filled in by continuity, and the
value there is ordinary Shannon entropy.

**The endpoint $\alpha \to 0$ is the Hartley (max-) entropy.** As $\alpha \to
0^+$, every nonzero probability is raised to the zeroth power and contributes 1,
so the sum counts the size of the support, and
$$
R_0(X) = \log_2 \big|\mathrm{supp}(X)\big|.
$$
This measures only *how many* outcomes are possible, ignoring their
probabilities entirely.

**The endpoint $\alpha \to \infty$ is the min-entropy.** As $\alpha \to \infty$,
the sum $\sum_x p(x)^\alpha$ is dominated by the single largest probability, and
$$
R_\infty(X) = -\log_2 \max_x p_X(x).
$$
The min-entropy is governed entirely by the *most likely* outcome; it is the
worst-case, adversarial notion of uncertainty.

**The order $\alpha = 2$ is the collision entropy.** Setting $\alpha = 2$,
$$
R_2(X) = -\log_2 \sum_x p_X(x)^2,
$$
where $\sum_x p(x)^2$ is the **collision probability**: the chance that two
independent draws of $X$ come out equal. Collision entropy is the relevant
notion when you are allowed a *second guess*.

A structural fact ties the family together: $R_\alpha(X)$ is **non-increasing in
$\alpha$**. Therefore for any distribution,
$$
R_0(X) \;\ge\; H(X) \;\ge\; R_2(X) \;\ge\; R_\infty(X),
$$
i.e. the Hartley entropy is the most generous measure of uncertainty and the
min-entropy is the most stringent, with Shannon and collision entropy in
between.

**Worked computation (a skewed three-outcome variable).** Take $p = (0.7, 0.2,
0.1)$. The four entropies above evaluate to
$$
R_0 = \log_2 3 \approx 1.585, \quad
H = 1.157, \quad
R_2 = -\log_2(0.49 + 0.04 + 0.01) = -\log_2 0.54 \approx 0.889, \quad
R_\infty = -\log_2 0.7 \approx 0.515,
$$
which you can check obey the decreasing order above. The numbers spread widely
even though they describe the *same* distribution — a vivid reminder that
"uncertainty" is not a single scalar but a family indexed by what you intend to
do with the guess.

## 4.7 The Distinguish: Shannon vs Min-Entropy vs Collision, and Why the Paper Uses Both

This is the conceptual hinge of Part 2, so we state it slowly.

**Three readings of one distribution.** Shannon entropy $H$ is the *average
surprise* and is the right currency when outcomes will be encoded or compressed,
because the optimal code length for outcome $x$ is about $-\log_2 p(x)$ bits and
$H$ is the expected code length. Min-entropy $R_\infty$ is the *worst-case
surprise against a single best guess* and is the right currency for security and
for Bayes-optimal prediction, because it is governed by the single most probable
outcome — the one an adversary, or an optimal classifier, would bet on.
Collision entropy $R_2$ is the *surprise on a second try*, governing how often
two independent samples coincide and how a guess-and-check procedure with a
second chance performs.

**The Bayes-error identity.** Suppose you must predict $X$ with no side
information and you are scored on the probability of being wrong. Your best
strategy is to always guess the most probable value, which is wrong with
probability $1 - \max_x p_X(x)$. This *prior Bayes error* is exactly a
min-entropy quantity:
$$
\varepsilon_X \;=\; 1 - \max_x p_X(x) \;=\; 1 - 2^{-R_\infty(X)}.
$$
For the skewed example above, $\varepsilon_X = 1 - 0.7 = 0.3 = 1 - 2^{-0.515}$.
Bayes error and min-entropy are two encodings of the same fact: how much
probability mass sits *outside* the single best guess.

**The apparent puzzle, and its resolution — the most important paragraph in
Part 2.** Here is the tension you must resolve to understand the paper at all.
The object the paper wants to control, the Bayes error $\varepsilon^*_\Pi$, is a
*min-entropy*-flavoured quantity — it is built from per-cell minima
$e_C = \min(P_C, 1-P_C)$, which are exactly the per-cell prior Bayes errors and
hence per-cell min-entropy quantities. And yet the functional the paper actually
*computes and brackets with* is the *Shannon* conditional entropy
$H(f \mid \Pi)$. Why mix the two? Why not bound the Bayes error with a
min-entropy functional and avoid Shannon entirely?

The answer has three parts, and together they justify the entire architecture of
the paper. First, **Shannon conditional entropy is the quantity practitioners
already compute**: a decision tree's information gain is a change in
$H(f \mid \Pi)$, so bracketing $\varepsilon^*_\Pi$ by $H(f \mid \Pi)$ repurposes a
number the tree learner has in hand for free. Second, **Shannon conditional
entropy behaves well under refinement**: because $H_{\mathrm{bin}}$ is concave,
subdividing a cell can only lower $H(f \mid \Pi)$ (this is the refinement
monotonicity of the paper's Proposition 4), so the Shannon functional is a clean,
monotone progress meter as a model class grows — a property the raw min-entropy
sum does not share as transparently. Third, and decisively, **Shannon conditional
entropy is the only elementary scalar functional of $(\Pi, f)$ that admits a
matching bound from *both* sides in closed form**: Fano (1961) lower-bounds the
error by a function of $H$, and Hellman–Raviv (1970) upper-bounds it by a
function of $H$, and the two functions are close (their gap is the $\approx
0.161$ slack of Chapter 5). No min-entropy functional comes with such a clean
two-sided pair.

So the right way to see Theorem 1 is as a **bridge between two members of the
Rényi family**: it relates the *computable, well-behaved, refinement-monotone
Shannon* functional $H(f \mid \Pi)$ to the *operationally meaningful min-entropy*
functional $\varepsilon^*_\Pi$. The bracket is precisely the statement that these
two live a bounded distance apart, and the next chapter is devoted to proving it.

---

# Chapter 5 — The Three Classical Inequalities

## 5.0 The Sandwich, in One Picture


<p align="center"><img src="illustrations/figures/p2_ch5_achievable_lens_v1.png" width="88%" alt="p2_ch5_achievable_lens_v1"></p>

<p align="center"><em>The achievable region in $(H(f\mid\Pi),\,\varepsilon^*_\Pi)$ space. Fano lower boundary (convex curve) and Hellman–Raviv upper boundary (line $\varepsilon=H/2$) bound the lens exactly.  Income income is the witness point at $(0.724,0.250)$; the width-maximising point sits at $H^*=H_{\rm bin}(1/5)\approx 0.722$.</em></p>

Fix a partition and a label, and read off two numbers: the Bayes error
$\varepsilon^*_\Pi$ and the conditional entropy $H = H(f \mid \Pi)$. The entire
theoretical content of the paper is that the pair $(\varepsilon^*_\Pi, H)$ cannot
land anywhere it likes in the plane; it is trapped in a thin lens-shaped region
between two curves. The lower curve is **Fano's inequality**, which says the
error cannot be *too small* given the entropy — no predictor, however clever, can
beat it. The upper line is **Hellman–Raviv**, which says the error cannot be *too
large* given the entropy — the trivial plug-in predictor already achieves it.
**Feder–Merhav** is the statement that these two boundaries are not merely valid
bounds but are *exactly the edges of the achievable region*: every point between
them is realised by some honest partition-and-label, and no point outside them
ever is. We treat the two boundaries in the order the paper proves them — upper
first, because its scalar lemma is the simplest object in the whole development.

## 5.1 Hellman–Raviv: The Upper Boundary

**Theorem 5.1 (Hellman–Raviv, conditional form).** For any $X$ and $Y$ with $X$
binary, the Bayes error of predicting $X$ from $Y$ satisfies
$$
\varepsilon \;\le\; \tfrac{1}{2}\,H(X \mid Y).
$$
In the partition language this is $\varepsilon^*_\Pi \le \tfrac12 H(f \mid \Pi)$,
the upper half of the bracket.

Everything reduces to a one-variable inequality, which is the paper's Lemma 3.

**Lemma 5.2 (Scalar Hellman–Raviv).** For every $p \in [0,1]$,
$$
\min(p,\,1-p) \;\le\; \tfrac{1}{2}\,H_{\mathrm{bin}}(p),
$$
with equality if and only if $p \in \{0,\, 1/2,\, 1\}$.

**Proof of the scalar lemma (in full).** The function $\min(p,1-p)$ is symmetric
about $1/2$, and so is $H_{\mathrm{bin}}$, so it suffices to prove the inequality
on the left half $p \in [0,1/2]$, where $\min(p,1-p) = p$. Define
$$
g(p) \;=\; \tfrac{1}{2}H_{\mathrm{bin}}(p) - p, \qquad p \in [0,1/2],
$$
so the claim is $g(p) \ge 0$. Observe that $g$ is a sum of the concave function
$\tfrac12 H_{\mathrm{bin}}$ and the linear (hence concave) function $-p$, and a
sum of concave functions is concave; thus $g$ is concave on $[0,1/2]$. A concave
function on an interval attains its minimum at an endpoint. At the endpoints,
$g(0) = \tfrac12 H_{\mathrm{bin}}(0) - 0 = 0$ and $g(1/2) = \tfrac12
H_{\mathrm{bin}}(1/2) - 1/2 = \tfrac12 \cdot 1 - 1/2 = 0$. Since both endpoint
values are zero and $g$ is concave, $g$ lies *above* the chord joining them — the
chord being the zero function — so $g(p) \ge 0$ throughout, which is the
inequality. For the equality clause: if $g(p_0) = 0$ at some interior $p_0 \in
(0,1/2)$, then $g$ would equal zero at three points (the two endpoints and
$p_0$), forcing the concave $g$ to be identically zero on $[0,1/2]$, contradicting
the *strict* concavity of $H_{\mathrm{bin}}$ on the open interval. Hence equality
holds only at $p \in \{0, 1/2\}$ on this half, and by symmetry only at
$p \in \{0, 1/2, 1\}$ overall. $\square$

**Proof of the conditional theorem (the promised ten lines).** Apply the scalar
lemma inside each cell, with $p = P_C$, recalling that $e_C = \min(P_C, 1-P_C)$:
$$
e_C \;\le\; \tfrac12 H_{\mathrm{bin}}(P_C).
$$
Multiply both sides by the nonnegative weight $q_C$ and sum over all cells $C$
of the partition:
$$
\sum_C q_C e_C \;\le\; \tfrac12 \sum_C q_C H_{\mathrm{bin}}(P_C).
$$
The left side is the Bayes error $\varepsilon^*_\Pi = \sum_C q_C e_C$ by
definition, and the right side is $\tfrac12 H(f \mid \Pi)$ by definition, so
$\varepsilon^*_\Pi \le \tfrac12 H(f \mid \Pi)$. $\square$

**How to read the tightness condition.** Equality in the conditional bound
requires equality in *every* cell, hence $P_C \in \{0, 1/2, 1\}$ for each cell:
every cell is either monochromatic ($P_C \in \{0,1\}$, contributing nothing to
either side) or a perfect fair coin ($P_C = 1/2$, contributing maximally to
both). This is precisely the configuration of the paper's upper-boundary witness
$\Pi^{\mathrm{HR}}_\alpha$, which we revisit in 5.4. Any cell with an intermediate
fraction such as $P_C = 0.3$ leaves slack between the error and $\tfrac12 H$.

**Worked check (the income partition).** With $H(f \mid \Pi) \approx 0.724$ from
Chapter 4, Hellman–Raviv promises $\varepsilon^*_\Pi \le \tfrac12(0.724) = 0.362$.
We will see in 5.6 that the true error is $0.250$, comfortably under the ceiling
— the slack is real because the income cells are not in the extremal
$\{0,1/2,1\}$ configuration.

## 5.2 Fano: The Lower Boundary

**Theorem 5.3 (Fano, classical form).** Let $X$ take values in an alphabet of
size $M$, let $X \to Y \to \hat{X}$ be any predictor (formally, a Markov chain
with $\hat X$ a function of $Y$), and let $P_e = \Pr[\hat X \ne X]$ be its error
probability. Then
$$
H(X \mid Y) \;\le\; H_{\mathrm{bin}}(P_e) + P_e \log_2(M - 1).
$$

The term $\log_2(M-1)$ accounts for the fact that, *given* an error has occurred,
the true value is one of the $M-1$ values other than the guess, carrying at most
$\log_2(M-1)$ further bits. For the **binary** case $M = 2$ this term vanishes
entirely, because $\log_2(2-1) = \log_2 1 = 0$, and Fano collapses to the clean
statement
$$
H(X \mid Y) \;\le\; H_{\mathrm{bin}}(P_e).
$$
Applying the increasing inverse $H_{\mathrm{bin}}^{-1}$ to both sides — valid
because both sides lie in $[0,1]$ and $H_{\mathrm{bin}}^{-1}$ is increasing —
turns this into a *lower bound on the error*,
$$
P_e \;\ge\; H_{\mathrm{bin}}^{-1}\big(H(X \mid Y)\big),
$$
which, with $\hat X$ the Bayes-optimal predictor so that $P_e =
\varepsilon^*_\Pi$, is exactly the lower half of the paper's bracket.

We give two proofs. The first is the self-contained Jensen argument the paper
itself uses for the binary case; the second is the data-processing argument the
Companion Reader explicitly asks you to reproduce, which also yields the general
$M$-ary statement.

**Proof one — the binary lower bound by Jensen (the paper's argument).** Recall
$H(f \mid \Pi) = \sum_C q_C H_{\mathrm{bin}}(e_C)$, using the symmetry of
$H_{\mathrm{bin}}$ to write the entropy in terms of the errors $e_C \in [0,1/2]$.
The binary entropy $H_{\mathrm{bin}}$ is concave, and the weights $q_C$ are
nonnegative and sum to 1, so Jensen's inequality (concave direction, from Part 1)
applies to the average of the $e_C$:
$$
H(f \mid \Pi) = \sum_C q_C\, H_{\mathrm{bin}}(e_C) \;\le\; H_{\mathrm{bin}}\!\Big(\sum_C q_C e_C\Big) = H_{\mathrm{bin}}(\varepsilon^*_\Pi).
$$
Both $H(f \mid \Pi)$ and $\varepsilon^*_\Pi$ lie in the domain where the
increasing inverse acts ($H(f\mid\Pi) \in [0,1]$ and $\varepsilon^*_\Pi \in
[0,1/2]$), so applying $H_{\mathrm{bin}}^{-1}$ to both ends preserves the
inequality and gives $H_{\mathrm{bin}}^{-1}(H(f \mid \Pi)) \le \varepsilon^*_\Pi$.
$\square$

Notice that this proof is the *mirror image* of the Hellman–Raviv proof: both
apply a one-line scalar fact ($\min \le \tfrac12 H_{\mathrm{bin}}$ for the upper
bound; Jensen for the concave $H_{\mathrm{bin}}$ for the lower bound) cell by
cell, then sum. The two inequalities are, in the Companion Reader's phrase,
*opposite directions of the same sandwich*. Equality on this lower side requires
equality in Jensen, which for a strictly concave function forces all the $e_C$ to
be **equal** — every cell carries the same error. That is exactly the
configuration of the paper's lower-boundary witness $\Pi^{\mathrm{F}}_\varepsilon$
in 5.4.

**Proof two — general Fano by data processing on the error indicator.** This is
the argument the Companion Reader asks you to be able to reproduce. It needs one
prior tool, which we state and prove first.

**Lemma 5.4 (Data-processing inequality).** If $X \to Y \to Z$ is a Markov chain
(meaning $X$ and $Z$ are conditionally independent given $Y$), then
$I(X;Z) \le I(X;Y)$; equivalently $H(X \mid Z) \ge H(X \mid Y)$. Processing $Y$
into $Z$ cannot create information about $X$.

*Proof.* Expand the mutual information $I(X; Y, Z)$ by the chain rule in two
orders. One order gives $I(X; Y, Z) = I(X; Y) + I(X; Z \mid Y)$; the other gives
$I(X; Y, Z) = I(X; Z) + I(X; Y \mid Z)$. The Markov property $X \perp Z \mid Y$
makes $I(X; Z \mid Y) = 0$. Equating the two expansions, $I(X;Y) = I(X;Z) +
I(X; Y \mid Z)$. Conditional mutual information is nonnegative, so $I(X; Y \mid
Z) \ge 0$, whence $I(X;Y) \ge I(X;Z)$. Subtracting from $H(X)$ converts this to
$H(X \mid Y) \le H(X \mid Z)$. $\square$

*Proof of Fano.* Introduce the **error indicator** $E = \mathbf{1}\{\hat X \ne
X\}$, a binary variable that is a deterministic function of the pair
$(X, \hat X)$, with $\Pr[E = 1] = P_e$. Consider the joint entropy $H(E, X \mid
\hat X)$ and expand it by the chain rule in two orders:
$$
H(E, X \mid \hat X) \;=\; \underbrace{H(X \mid \hat X) + H(E \mid X, \hat X)}_{\text{expand $X$ first}} \;=\; \underbrace{H(E \mid \hat X) + H(X \mid E, \hat X)}_{\text{expand $E$ first}}.
$$
The term $H(E \mid X, \hat X)$ is zero, because $E$ is determined once $X$ and
$\hat X$ are known. Equating the two expansions and rearranging,
$$
H(X \mid \hat X) \;=\; H(E \mid \hat X) + H(X \mid E, \hat X).
$$
Bound the two right-hand terms. For the first, conditioning reduces entropy, so
$H(E \mid \hat X) \le H(E) = H_{\mathrm{bin}}(P_e)$. For the second, split on the
value of $E$:
$$
H(X \mid E, \hat X) = \Pr[E=0]\,H(X \mid E=0, \hat X) + \Pr[E=1]\,H(X \mid E=1, \hat X).
$$
When $E = 0$ we have $X = \hat X$, so $X$ is determined and $H(X \mid E=0, \hat
X) = 0$. When $E = 1$ we know only that $X$ differs from the guess $\hat X$, so
$X$ ranges over the remaining $M - 1$ values and its entropy is at most
$\log_2(M-1)$. Therefore $H(X \mid E, \hat X) \le P_e \log_2(M-1)$. Combining,
$$
H(X \mid \hat X) \;\le\; H_{\mathrm{bin}}(P_e) + P_e\log_2(M-1).
$$
Finally, since $X \to Y \to \hat X$ is Markov, the data-processing inequality
gives $H(X \mid Y) \le H(X \mid \hat X)$, and chaining the two displays yields
Fano. $\square$

**The divergence (Han–Verdú) form, and where the paper places it.** The
indicator proof above is, at heart, a statement about a binary "processed"
variable $E$, and recasting it in terms of a Kullback–Leibler divergence between
the true joint law and a product reference yields the sharper, *prior-aware*
version due to Han–Verdú (1994): the crude additive term $P_e \log_2(M-1)$ can be
replaced by a relative-entropy expression that exploits how far the label
marginal sits from uniform. The paper deliberately does **not** pursue this
sharpening in its main bracket — it keeps the prior-free binary form
$H(f \mid \Pi) \le H_{\mathrm{bin}}(\varepsilon^*_\Pi)$ — and explicitly defers the
prior-aware Han–Verdú tightening (which can help when the label marginal is
bounded away from $1/2$) to a companion paper. For your purposes the take-away is
that the binary Fano bound used in Theorem 1 is the *loosest, most universal*
member of a family, chosen precisely because it needs no knowledge of the prior.

## 5.3 Feder–Merhav: The Region Is Exactly the Lens


<p align="center"><img src="illustrations/figures/p2_ch5_bracket_slice_v1.png" width="88%" alt="p2_ch5_bracket_slice_v1"></p>

<p align="center"><em>A vertical slice through the lens at $H=0.724$: the bracket $[H_{\rm bin}^{-1}(0.724),\,0.724/2]=[0.201,0.362]$.</em></p>

Fano and Hellman–Raviv are each one-sided bounds. The **Feder–Merhav** result
(1994) upgrades them from "valid bounds" to "tight description of everything that
can happen." In its general form it characterises, for a given prior Bayes error
$\pi$, the *exact range of achievable entropies*, and exhibits the extremal
distribution attaining each end of that range — the **piecewise-extremal
distribution** $p_{\min}(\pi)$, which places the non-modal probability mass in the
most spread-out (or most concentrated) admissible way.

For the binary case the picture becomes completely explicit, and this is what the
paper records as its Proposition 1.5. Define the **achievable region**
$$
\widetilde A_2 = \big\{ (\varepsilon, H) \in [0,\tfrac12]\times[0,1] \;:\; H_{\mathrm{bin}}^{-1}(H) \le \varepsilon \le \tfrac{H}{2} \big\}.
$$
The two inequalities defining $\widetilde A_2$ are, read one way, the bracket of
Theorem 1, and read the other way, bounds on the entropy given the error: the
condition $\varepsilon \le H/2$ rearranges to $H \ge 2\varepsilon$ (a *lower*
envelope on entropy given error, the Hellman–Raviv side), and the condition
$H_{\mathrm{bin}}^{-1}(H) \le \varepsilon$ rearranges to $H \le
H_{\mathrm{bin}}(\varepsilon)$ (an *upper* envelope on entropy given error, the
Fano side). Feder–Merhav's contribution is the converse to Theorem 1: every point
of $\widetilde A_2$ is actually realised. The lower-error edge $H =
H_{\mathrm{bin}}(\varepsilon)$ is achieved by the *uniform-error* configuration
(all cells share the same error), the upper-error edge $H = 2\varepsilon$ is
achieved by the *two-value* configuration (each cell is either pure or a fair
coin), and the entire interior is realised by mixing these two extremes. These
extremal configurations are precisely the $p_{\min}(\pi)$ distributions, and they
reappear in the paper as the named witnessing families of the next subsection.

## 5.4 The Witnesses, Explicitly (and the Width Constant)


<p align="center"><img src="illustrations/figures/p2_ch6_width_function_v1.png" width="88%" alt="p2_ch6_width_function_v1"></p>

<p align="center"><em>Bracket width $w(H) = H/2 - H_{\rm bin}^{-1}(H)$ as a function of $H$. Single-peaked with maximum $0.1610$ at $H^*\approx 0.722$.  Refinements that carry $H$ above $H^*$ will widen the bracket even as entropy falls.</em></p>

The paper makes Feder–Merhav's converse fully constructive with two small
families, and you should be able to write each on demand.

**The Fano (lower) boundary witness $\Pi^{\mathrm{F}}_\varepsilon$.** Take the
*trivial* partition consisting of a single cell, $\Pi = \{V\}$, and let the label
have exactly an $\varepsilon$ fraction of ones (choose $n$ so that $\varepsilon n$
is an integer). Then there is one cell with $P_C = \varepsilon$ and hence
$e_C = \varepsilon$, so the Bayes error is $\varepsilon^*_\Pi = \varepsilon$ and
the entropy is $H(f \mid \Pi) = H_{\mathrm{bin}}(\varepsilon)$. The pair
$(\varepsilon, H_{\mathrm{bin}}(\varepsilon))$ sits exactly on the Fano curve;
this is the uniform-error extremal, and it saturates the lower bound because with
a single cell Jensen is trivially tight.

**The Hellman–Raviv (upper) boundary witness $\Pi^{\mathrm{HR}}_\alpha$.** Split
$V$ into two cells, $C_0$ and $C_1$, with $C_1$ carrying an $\alpha$ fraction of
the mass. Label $C_0$ entirely zero, so $e_{C_0} = 0$, and split $C_1$ exactly
half-zero and half-one, so $e_{C_1} = 1/2$. Then the entropy is
$H(f \mid \Pi) = \alpha \cdot H_{\mathrm{bin}}(1/2) = \alpha$ and the Bayes error
is $\varepsilon^*_\Pi = \alpha \cdot \tfrac12 = \alpha/2$. The pair $(\alpha/2,
\alpha)$ sits exactly on the Hellman–Raviv line $\varepsilon = H/2$; this is the
two-value extremal, and it saturates the upper bound because every cell is in the
equality set $\{0, 1/2\}$ of the scalar lemma.

**The width of the lens, and the magic number $1/5$.** The vertical gap between
the two boundaries at a given entropy $H$ is
$$
w(H) = \tfrac{H}{2} - H_{\mathrm{bin}}^{-1}(H),
$$
which is zero at $H = 0$ and $H = 1$ (the lens pinches shut at both ends) and is
concave in between (it is a linear function minus the convex $H_{\mathrm{bin}}^{-1}$).
To find its maximum, differentiate. Using $\tfrac{d}{dp} H_{\mathrm{bin}}(p) =
\log_2\frac{1-p}{p}$ and the chain rule for the inverse, the stationarity
condition $w'(H) = 0$ becomes $H_{\mathrm{bin}}'(\varepsilon) = 2$ at
$\varepsilon = H_{\mathrm{bin}}^{-1}(H)$, that is,
$$
\log_2\frac{1-\varepsilon}{\varepsilon} = 2 \;\Longrightarrow\; \frac{1-\varepsilon}{\varepsilon} = 4 \;\Longrightarrow\; \varepsilon = \tfrac{1}{5}.
$$
Substituting $\varepsilon = 1/5$ back gives the maximal width
$$
w^* = \tfrac12 H_{\mathrm{bin}}(\tfrac15) - \tfrac15 \approx \tfrac12(0.7219) - 0.2 = 0.1610,
$$
attained at entropy $H^* = H_{\mathrm{bin}}(1/5) \approx 0.7219$. This is the
paper's Corollary 2: *no matter the partition or the label*, the upper and lower
estimates of the Bayes error never differ by more than about $0.161$, and that
worst case occurs precisely when the true error is one fifth. The slack-maximising
instance is the Fano witness $\Pi^{\mathrm{F}}_{1/5}$.

## 5.5 The Distinguish: Fano versus Hellman–Raviv

You should be able to articulate, without notes, how the two inequalities differ
and how they cooperate. **Hellman–Raviv is an upper bound on the error**: it says
that a specific, trivial predictor — the per-cell majority vote — already drives
the error down to at most $\tfrac12 H(f \mid \Pi)$, so it is a *constructive,
achievability* statement, and you prove it by a pointwise scalar inequality
summed over cells. **Fano is a lower bound on the error**: it says that *no*
predictor in the class, however much data or compute it consumes, can push the
error below $H_{\mathrm{bin}}^{-1}(H(f \mid \Pi))$, so it is an *impossibility,
converse* statement, and you prove it by Jensen (binary case) or by data
processing on the error indicator (general case). They face in opposite
directions — one caps the error from above, the other floors it from below — and
together they pin the error into the band of width at most $w^* \approx 0.161$.
The paper's single contribution beyond the classical inequalities is to evaluate
*both* of them on the *same* architecture-induced partition $\Pi$, so that a
practitioner reads off a floor and a ceiling on the achievable error of an entire
model family from one cheap computation, before training anything.

**An instructive wrong turn — why the upper bound needs a different tool.** It is
tempting, having proved Fano by data processing on the error indicator, to try to
get Hellman–Raviv the same way — start from the indicator, apply the
data-processing inequality, but take the *upper* bound this time. The attempt
does produce a valid upper bound, namely $\varepsilon \le 1 - 2^{-H(X\mid Y)}$,
which is the conditional echo of the prior identity $\varepsilon_X = 1 -
2^{-R_\infty}$ from Section 4.7, now with Shannon entropy standing in for
min-entropy. But it is the *wrong* upper bound: it is strictly weaker than
Hellman–Raviv on the whole range $H \in (0,1)$. To see this, set $\phi(H) = (1 -
2^{-H}) - \tfrac{H}{2}$ and note $\phi(0) = \phi(1) = 0$ while $\phi'(H) = \ln 2
\cdot 2^{-H} - \tfrac12$ runs from $\ln 2 - \tfrac12 \approx 0.19 > 0$ at $H=0$ to
$\tfrac{\ln 2}{2} - \tfrac12 \approx -0.15 < 0$ at $H=1$, so $\phi$ rises then
falls between two zeros and is therefore nonnegative throughout: $1 - 2^{-H} \ge
\tfrac{H}{2}$, with the data-processing bound sitting *above* the Hellman–Raviv
line and hence further from the true error. The lesson is the one the Companion
Reader draws explicitly: opposite-direction bounds demand opposite-direction
tools. The lower bound comes from data processing (an impossibility argument),
while the matching upper bound comes from Jensen applied to a *concave* scalar
majorant of $\min(p,1-p)$ — the scalar Lemma 5.2 — and no amount of clever data
processing substitutes for it.

## 5.6 Assembling Theorem 1, and the Income Problem End-to-End

We can now state and re-derive the paper's central result with every step
justified by the chapter.

**Theorem 1 (Two-sided bracket).** For every finite partition $\Pi$ of a finite
set and every binary label $f$,
$$
H_{\mathrm{bin}}^{-1}\big(H(f \mid \Pi)\big) \;\le\; \varepsilon^*_\Pi \;\le\; \tfrac12 H(f \mid \Pi).
$$
The **upper** inequality is Hellman–Raviv (Theorem 5.1), proved by applying the
scalar Lemma 5.2 in each cell and summing with weights $q_C$. The **lower**
inequality is binary Fano (Theorem 5.3, proof one), proved by applying Jensen to
the concave $H_{\mathrm{bin}}$ across cells and then inverting on the increasing
branch. The two bounds are simultaneously tight only in degenerate cases, and the
gap between them is at most the universal constant $w^* \approx 0.161$ of
Corollary 2.

**The income problem, all the way through.** We finish by running the Part 1
income example through the finished machinery, which is the most satisfying way
to see the whole apparatus cohere. From Chapter 4 the education partition gives
$H(f \mid \Pi) \approx 0.724$. The bracket therefore predicts
$$
H_{\mathrm{bin}}^{-1}(0.724) \;\le\; \varepsilon^*_\Pi \;\le\; \tfrac12(0.724),
$$
and since $H_{\mathrm{bin}}(0.201) \approx 0.724$, the left endpoint is about
$0.201$ and the right endpoint is $0.362$, giving the band $[0.201,\, 0.362]$.
Now compute the true Bayes error directly from the per-cell minima:
$$
\varepsilon^*_\Pi = \sum_C q_C e_C = 0.36\,(0.111) + 0.35\,(0.200) + 0.29\,(0.483) \approx 0.040 + 0.070 + 0.140 = 0.250.
$$
The true error $0.250$ lands inside the predicted band $[0.201, 0.362]$, exactly
as Theorem 1 guarantees. A pedagogically lucky accident is worth flagging: this
partition's entropy $0.724$ is essentially the worst-case entropy $H^* \approx
0.7219$, so the band width here, $0.362 - 0.201 = 0.161$, is essentially the
maximal slack $w^*$ — the income example happens to sit almost exactly at the
widest point of the lens. This is why, in this particular case, knowing the
entropy alone leaves an unusually large $\pm 8$-point ambiguity about the error;
on partitions whose entropy is nearer $0$ or $1$ the bracket would pin the error
far more tightly.

---

# Chapter 6 — Reading List to Cement Part 2

Three readings consolidate this chapter, and each plays a distinct role. Cover
and Thomas, *Elements of Information Theory*, Chapter 2, is the canonical
treatment of entropy, conditional entropy, mutual information, the chain rule,
and Jensen's inequality, and its Chapter 17 develops the inequalities among
information measures that put the Rényi family in context — read it to make the
definitions of Chapter 4 reflexive. The repository's `fano-inequality.md`
contains the full Han–Verdú development of Fano in its divergence form; read it
once you can reproduce the indicator proof of Section 5.2 unaided, so that you
see what the prior-aware sharpening buys and why the paper sets it aside. The
repository's `feder.md` contains the Feder–Merhav characterisation of the
achievable entropy–error region; read it to understand Section 5.3 from the
source, and in particular to see the piecewise-extremal distribution
$p_{\min}(\pi)$ constructed in full generality rather than only in the binary
specialisation the paper uses.

---

# Part 2 Exit Tests

Complete these before proceeding to Part 3. Each mirrors a Macro-task.

**Exit Test 2.1 (Entropies).** Take the three-outcome distribution
$p = (0.5, 0.3, 0.2)$. Compute its Shannon entropy $H$, its collision entropy
$R_2$, its min-entropy $R_\infty$, and its Hartley entropy $R_0$, and verify they
fall in the decreasing order $R_0 \ge H \ge R_2 \ge R_\infty$. Then state the
prior Bayes error of guessing this variable and confirm it equals
$1 - 2^{-R_\infty}$.

**Exit Test 2.2 (Hellman–Raviv).** Reproduce the proof of the scalar lemma
$\min(p, 1-p) \le \tfrac12 H_{\mathrm{bin}}(p)$ from memory, identifying exactly
where strict concavity is used and listing the three values of $p$ at which
equality holds. Then, in at most ten lines, lift it to the conditional bound
$\varepsilon^*_\Pi \le \tfrac12 H(f \mid \Pi)$.

**Exit Test 2.3 (Fano).** State the data-processing inequality and prove it from
the chain rule. Then, using the error indicator $E = \mathbf{1}\{\hat X \ne X\}$,
prove the classical Fano inequality $H(X \mid Y) \le H_{\mathrm{bin}}(P_e) +
P_e\log_2(M-1)$, and specialise it to $M = 2$ to recover the lower half of the
bracket.

**Exit Test 2.4 (Synthesis).** A partition has three cells with masses
$q = (0.5, 0.3, 0.2)$ and positive fractions $P_C = (0.1, 0.5, 0.9)$. Compute
$H(f \mid \Pi)$ and $\varepsilon^*_\Pi$ directly, write down the Fano floor and
the Hellman–Raviv ceiling, confirm the floor is below the true error which is
below the ceiling, and state how far the realised pair sits from the
worst-case-slack entropy $H^* \approx 0.722$.

---

# Summary Table — Part 2 Formulae and Their Roles

| Object | Definition | Role in the paper |
|---|---|---|
| Shannon entropy | $H(X) = -\sum_x p(x)\log_2 p(x)$ | Average within-cell uncertainty (computable, monotone) |
| Binary entropy | $H_{\mathrm{bin}}(p) = -p\log_2 p - (1-p)\log_2(1-p)$ | Per-cell entropy term; concave, symmetric |
| Inverse binary entropy | $H_{\mathrm{bin}}^{-1}:[0,1]\to[0,\tfrac12]$ | Convex; defines the Fano floor |
| Conditional entropy | $H(f\mid\Pi) = \sum_C q_C H_{\mathrm{bin}}(P_C)$ | The single functional the bracket uses |
| Mutual information | $I(X;Y) = H(X) - H(X\mid Y)$ | CART information gain; refinement value |
| Min-entropy | $R_\infty = -\log_2\max_x p(x)$ | Encodes Bayes error: $\varepsilon = 1 - 2^{-R_\infty}$ |
| Hellman–Raviv | $\varepsilon^*_\Pi \le \tfrac12 H(f\mid\Pi)$ | Upper bound; achievability via plug-in |
| Fano (binary) | $\varepsilon^*_\Pi \ge H_{\mathrm{bin}}^{-1}(H(f\mid\Pi))$ | Lower bound; impossibility/converse |
| Uniform slack | $w^* = \tfrac12 H_{\mathrm{bin}}(\tfrac15) - \tfrac15 \approx 0.161$ | Worst-case width of the bracket, at $\varepsilon = 1/5$ |
| Achievable region | $\widetilde A_2 = \{H_{\mathrm{bin}}^{-1}(H)\le\varepsilon\le H/2\}$ | Feder–Merhav: the bracket is exactly tight |


---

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


<p align="center"><img src="illustrations/figures/p3_ch7_triple_networkx_v1.png" width="82%" alt="p3_ch7_triple_networkx_v1"></p>

<p align="center"><em>The triple $(V,\Pi,f)$ on a 12-vertex universe.  Three colour-coded cells of mass $q_C=4/12$ each carry posteriors $P_C\in\{0.25,0.50,0.75\}$.  Circles = $f(v)=0$; squares = $f(v)=1$.</em></p>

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


<p align="center"><img src="illustrations/figures/p3_ch10_refinement_lattice_v1.png" width="62%" alt="p3_ch10_refinement_lattice_v1"></p>

<p align="center"><em>Refinement lattice on a 4-element ground set (Hasse diagram). The trivial partition $\{V\}$ sits at the top, the discrete partition at the bottom. Proposition 4 says $H(f\mid\cdot)$ and $\varepsilon^*$ are weakly monotone walking downward.</em></p>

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


<p align="center"><img src="illustrations/figures/p2_ch10_refinement_widens_v1.png" width="88%" alt="p2_ch10_refinement_widens_v1"></p>

<p align="center"><em>The counterexample on the bracket-width curve $w(H)$.  Coarse partition $\Pi$ at $(H,w)=(0.881,0.1405)$; refined $\Pi'$ at $(0.846,0.1512)$.  Because both points lie above $H^*$, leftward motion increases $w$.</em></p>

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


<p align="center"><img src="illustrations/figures/p3_ch12_aggregator_sensitivity_v1.png" width="92%" alt="p3_ch12_aggregator_sensitivity_v1"></p>

<p align="center"><em>Sensitivity of sum / mean / symmetric-norm aggregators on an 8-leaf star ($\Delta_{\max}=8$).  Sum amplifies hub perturbations by $\Delta_{\max}$; mean and sym-norm cap amplification at 1.</em></p>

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


---

# Part 5 — The Empirical Experiments: Inference, Statistics, and the Discipline of Reproducible Claims
## A Step-by-Step Textbook Treatment for the Companion Reader

> **What this document is.** Parts 1–3 built the probability, the information
> theory, and the core construction; this part turns to the experiments of the
> paper's §8.5 (the suite the Companion Reader walks in its Part 6) and asks a
> different question of them. Not "what did they find?" but "*what inference
> machinery makes a finding legitimate, and which constraints are load-bearing
> rather than cosmetic?*" The aim is that you can not only reproduce E1–E7 and
> EK but design your *own* experiments — and future extensions — with the same
> rigour. Chapters continue from Part 3, so this is Chapters 13–19. One passage
> closes an audit thread left open in Part 3: the "$4\times$ Bonferroni
> multiplier" I could not verify there turns out to be confirmed by the E7 bound,
> and §14.2 records the reconciliation.

---

# Chapter 13 — The Epistemics of These Experiments

Before any statistics, you must know what each experiment is *for*, because the
experiments in this paper are not all the same kind of thing, and treating an
identity check as if it were evidence — or evidence as if it were a proof — is
the first way a reproduction goes wrong.

## 13.1 Three Kinds of Experiment

The suite contains three epistemically distinct categories, and the paper is
unusually careful to label them. The first is the **identity check**, whose
result is true by construction and whose only content is that the implementation
is correct. E1 is the cleanest example: a fitted CART tree votes per-cell
majority on its leaves, which is *exactly* the plug-in predictor that attains the
upper structure of Theorem 1 on the leaf partition, so the four-decimal agreement
between CART training error and $\varepsilon^*_{\Pi_d}$ is a tautology, not a
discovery. The paper says so in plain words — E1 is "a consistency check… an
identity, not an empirical finding." E2 is the same: logistic regression on
one-hot cell membership converges to the per-cell majority vote, so its match to
$\varepsilon^*_{\Pi_k}$ is "definitional rather than evidential." What E1 and E2
*do* contribute is confidence that the code computes what the theorem describes,
plus a demonstration that the bracket is an *a-priori* statement about a
classifier that is only trained later.

The second category is **genuine evidence**: a measurement whose outcome was not
guaranteed and which therefore discriminates a real claim. E7's concentration
rates, E6-NAS's rank correlation, and the aggregator-variance signature of
E3d-arch-full are of this kind — they could have come out otherwise, and their
coming out as predicted is informative. The third category, easy to overlook and
the most intellectually honest, is the **failure-mode demonstration**: an
experiment run specifically to exhibit *where the method breaks*, reported with
the same prominence as the successes. The digits-binary collapse of the NAS
pre-filter and the partition-cardinality collapse on ogbn-arxiv are not
embarrassments the paper hides; they are deliberate stress tests that locate the
boundary of the method's competence, and each is tied back to the same
finite-sample theorem that gives the method its power on large data.

## 13.2 The Prediction-First Discipline

The single rule that separates an experiment from a decoration is that the
prediction the theory makes must be stated *before* the experiment runs. The
Companion Reader is emphatic: "do not run experiments without first stating the
prediction the paper makes for that experiment." This is not bureaucratic
ceremony — it is what makes a result falsifiable. If you decide after seeing the
numbers what the theory "predicted," you have fitted the hypothesis to the data
and learned nothing. Every experiment in this suite has a pre-committed
prediction: E1 predicts CART error equals the lower structure and the width stays
below $w^*$; E7 predicts deviation shrinking as $\Theta(1/\sqrt n)$ with coverage
at least $1-\delta_{\mathrm{conf}}$; E6-NAS predicts positive rank correlation
with test error and a parameter-count control that does no better. Reproducing
the paper means reproducing this discipline, not just the numbers.

## 13.3 The Synthetic Verifier Versus the Real-Data Experiment

There is a clean division of labour between `verify.jl` and the E-suite, and
conflating them muddies what each establishes. The synthetic verifier samples a
thousand random partitions and checks the bracket by *exact* rational arithmetic
for $\varepsilon^*_\Pi$ and *certified interval* arithmetic for the entropy
terms; it answers "is the inequality of Theorem 1 ever violated?" with
mathematical rigour, and the answer is no, with the empirical maximum slack
reproducing the analytical $w^* = 0.1610$ to four decimals. This is verification,
not statistics — there is no sampling distribution, no confidence level, no
$p$-value. The real-data experiments, by contrast, are *inferential*: they
estimate population quantities from finite samples and must quantify the
uncertainty in doing so. The remainder of this part is about that inferential
machinery, which the verifier does not need and does not use.

---

# Chapter 14 — Concentration and the Bootstrap (E7 and Proposition 7)

E7 is the experiment that most directly exercises the probability of Part 1, so
we treat it first and in the most detail. Its job is to show that the bracket
computed on a finite sample concentrates on the bracket of the full population,
at the rate the finite-sample theorem promises.

## 14.1 What Is Being Estimated, and Why It Fluctuates

Recall the notational split from Part 3: the symbol $\varepsilon^*_\Pi$ used
throughout the theory is the *empirical* partition-restricted minimum risk on the
finite labelled set, while its population analogue $\varepsilon^*_{\Pi,\mu} =
\sum_C \mu(C)\min(\bar P_C, 1-\bar P_C)$ is built from the true cell means. When
you recompute the bracket on a subsample, two things fluctuate at once: the
*cell masses* $q_C$ (which fraction of the subsample lands in each cell) and the
*within-cell positive rates* $P_C$ (the empirical fraction of positives inside
each cell). Both are sample averages, and both therefore obey the concentration
inequalities of Part 1. E7 measures the resulting deviation directly: on UCI
Adult with a 16-leaf CART partition, it draws $K = 400$ bootstrap subsamples at
each of seven sizes $n \in \{200, \ldots, 20{,}000\}$, recomputes the bracket on
each, and records $\Delta_n = |\varepsilon^*_{\mathrm{sub}} -
\varepsilon^*_{\mathrm{full}}|$.

## 14.2 The Hoeffding Bound, and the $4m$ Budget Reconciled

Proposition 7 controls $\Delta_n$ with a Hoeffding-plus-union-bound argument of
exactly the shape built in Part 1 §3.2 and §3.4. The practically useful,
$\kappa$-free form of the bound is
$$
\Delta_n \;\le\; \sqrt{\frac{\log(4m/\delta_{\mathrm{conf}})}{2n}},
$$
where $m$ is the number of cells and $\delta_{\mathrm{conf}}$ the confidence
parameter. You should check this against the table to convince yourself the
formula is exactly what is plotted: with $m = 16$ and $\delta_{\mathrm{conf}} =
0.05$, the union argument gives $4m/\delta_{\mathrm{conf}} = 1280$, and at
$n = 200$ the bound is $\sqrt{\ln(1280)/(2\cdot200)} = \sqrt{7.155/400} = 0.1337$,
matching the table's analytic-bound column to four decimals; at $n = 20{,}000$ it
is $\sqrt{7.155/40{,}000} = 0.0134$, again exact.

This is the place to close a thread from Part 3. There I flagged the "$4\times$
Bonferroni multiplier" of Carpentry 4.3 as something I could not verify, because
its derivation lives in a section absent from this markdown twin, and I noted only
that a verifiable union budget over $m$ cells with a two-sided tail gives a factor
$2m$. The E7 bound settles it: the budget is $4m$, not $2m$, and the extra factor
of two is the natural consequence of controlling *two* sample averages per cell —
the within-cell positive rate $P_C$ *and* the cell mass $q_C$ — each with a
two-sided Hoeffding tail, so $2 \times 2 \times m = 4m$. The conjecture I offered
in Part 3 ("two endpoints, two-sided") was the right shape; the precise reading is
"two estimated quantities per cell, two-sided." I record this as the audit thread
resolved.

## 14.3 The Proved Constant, and the $\eta \to 0$ Degeneracy — A Constraint With Teeth

Here is the subtlety that the user should sit with, because it is the most honest
and most instructive feature of E7. The bound above drops a multiplier. The
*proved* Proposition 7 bound carries a constant
$$
\kappa(\delta, \eta) = \frac{1}{\sqrt\delta}\Big(1 + \log_2\frac{1-\eta}{\eta}\Big),
$$
where $\eta$ is the minimum cell *purity* — the smallest per-cell error across the
partition. On the realised Adult CART partition the minimum confidence and purity
are $(\delta_{\min}, \eta_{\min}) = (2.59\times10^{-3}, 2.10\times10^{-3})$, which
make $\kappa \approx 194$, and so the *proved* bound, $\kappa$ times the square-root
term, is **vacuous** — larger than one — at every sample size in the grid. The
mechanism is transparent once you look at the formula: as a cell becomes pure,
$\eta \to 0$, the term $\log_2\frac{1-\eta}{\eta} \to +\infty$, and the constant
blows up. A single near-deterministic CART leaf is enough to do it.

The necessity of a constraint reveals itself exactly here. The clean
$\Theta(1/\sqrt n)$ rate is a *population* statement that needs the cells to be
bounded away from purity; when a cell is nearly pure, the empirical within-cell
rate is a sample proportion near $0$ or $1$, whose relative fluctuations are large
even though absolute fluctuations are small, and the proved constant honestly
accounts for this by inflating. The paper does not paper over the gap: it reports
that the proved bound is vacuous on Adult, attributes it to the $\eta_{\min}\to 0$
degeneracy flagged in its Limitations, and points to Antos–Kontoyiannis (2001) for
the refined treatment of estimating entropy near the boundary. The practically
useful $\kappa$-free Hoeffding bound is what covers the data, and it does so
comfortably. For your own work the lesson is twofold: report the constant your
theorem actually proves *and* the practical bound you actually use, and disclose
when they diverge; and treat "no cell is too pure" as a real precondition, not a
technicality, whenever you invoke a concentration rate.

## 14.4 Coverage, and Why Over-Coverage Is Expected

E7 reports empirical **coverage** of $1.000$ at every sample size against a
nominal target of $0.95$. Coverage is the fraction of the $K = 400$ bootstrap
trials in which the realised deviation falls within the bound, and it is the
operational check that the bound is *valid* — that it really does contain the
truth at least as often as advertised. That the empirical coverage is $1.000$
rather than the nominal $0.95$ is not a flaw; it is the signature of Hoeffding's
*conservatism*, the same conservatism Part 1 §3.2 quantified. Hoeffding uses only
the range of the bounded quantity and ignores its variance, so its intervals are
wider than necessary, and a wider interval covers more often than its nominal
rate. The honest way to read "coverage $1.000$ at nominal $0.95$" is therefore
"the guarantee holds with room to spare, at the cost of intervals wider than a
variance-aware method would give" — which is precisely the Hoeffding-versus-
bootstrap trade-off of Part 1 §3.3, now visible in a real coverage number.

## 14.5 The Rate, and the Chebyshev Counterfactual

The headline of E7 is that the mean deviation $\overline{\Delta_n}$ shrinks as
$\Theta(1/\sqrt n)$ — halving the standard error requires quadrupling the sample,
the universal signature of an average of bounded independent terms. It is worth
holding in mind the counterfactual from the Companion Reader's Bonus 9.5, because
it shows the rate is a *consequence of the tail bound chosen*, not a given.
Replacing Hoeffding by Chebyshev — using the variance rather than the range —
yields only an $O(n^{-1/4})$ rate, which would have predicted the digits-binary
failure point at roughly $n \approx 2000$ rather than the observed $\approx 1437$.
Tail-bound sharpness propagates linearly into the experimental predictions, so the
choice between Hoeffding and Chebyshev is not cosmetic: it changes the number you
expect to see. This is also the cleanest illustration of why E7 is *evidence* and
not an identity — the rate could have been $n^{-1/4}$, and the data adjudicate.

---

# Chapter 15 — Rank Correlation and the NAS Pre-Filter (E6-NAS)

E6-NAS is the experiment that most resembles a classical applied-statistics study,
and it introduces the one inference technique not yet covered in this course:
rank correlation. The claim under test is that the bracket can *pre-filter*
neural-architecture candidates without training any of them — rank a menu of
architectures by their bracket lower endpoint, and the ranking should agree with
the ranking you would get from expensive held-out test error.

## 15.1 Kendall's $\tau$, From Scratch

The right tool for "do two rankings agree?" is **Kendall's $\tau$**, and you
should understand it well enough to compute it by hand. Given a menu of $A$
architectures, each with a bracket score $x_i$ and a test error $y_i$, look at
every one of the $\binom{A}{2}$ pairs of architectures. A pair $(i,j)$ is
**concordant** if the two measures order it the same way — if $x_i < x_j$ and
$y_i < y_j$, or both reversed — and **discordant** if they order it oppositely.
Writing $C$ for the count of concordant pairs and $D$ for discordant, Kendall's
$\tau$ is the normalised difference
$$
\tau = \frac{C - D}{\binom{A}{2}}.
$$
It ranges over $[-1, 1]$: $\tau = +1$ when the two rankings agree on every pair,
$\tau = -1$ when they disagree on every pair, and $\tau = 0$ when concordances and
discordances cancel. The interpretation that makes the numbers concrete uses the
identity that, ignoring ties, the fraction of concordant pairs is $(1+\tau)/2$. So
the Adult result $\tau = 0.48$ means the bracket and the test error agree on the
ordering of about $(1 + 0.48)/2 = 74\%$ of architecture pairs and disagree on the
remaining $26\%$ — a substantial, if imperfect, ranking agreement that needs no
training to obtain.

## 15.2 Why Rank Correlation Rather Than Pearson

A natural question is why the paper uses Kendall's $\tau$ rather than the more
familiar Pearson correlation, and the answer is a small lesson in choosing an
inference technique to match a claim. Pearson's correlation measures *linear*
association and is sensitive to the actual magnitudes and to outliers; it would
answer "is bracket score a linear predictor of test error?" But that is not the
practitioner's question. The practitioner wants to *rank* architectures and pick
the best few, so the only thing that matters is whether the bracket orders the
menu the way test error does — a *monotone-association* question, indifferent to
the nonlinear and unknown map from the bracket to realised error. Kendall's $\tau$
depends only on orderings, so it is invariant to any monotone reparametrisation of
either axis and robust to a single wildly mis-bracketed architecture. Matching the
statistic to the decision — ranking, not regression — is exactly the discipline
this part is trying to instil.

## 15.3 The $p$-Value and the Confidence Interval

A rank correlation of $0.48$ on a menu of $35$ architectures could in principle be
a fluke of a small sample, so E6-NAS reports both a $p$-value and a confidence
interval. The $p$-value answers "if the bracket and test error were truly
unrelated, how often would we see a $\tau$ this large by chance?" Under the null
hypothesis of independence, $\tau$ has a known, approximately normal sampling
distribution with variance $2(2A+5)/\big(9A(A-1)\big)$, which for $A = 35$
architectures yields a standard error around $0.11$; a $\tau$ of $0.48$ sits more
than four standard errors above zero, giving the reported $p = 5\times10^{-5}$ —
the chance of so strong an agreement under pure noise is about one in twenty
thousand. The $95\%$ confidence interval, $[+0.246, +0.689]$, is the complementary
statement: it brackets the plausible values of the true rank correlation and,
crucially, *excludes zero*, so the association is significant at the $5\%$ level
from the interval's own standpoint. The two summaries say the same thing in
different currencies — the effect is real, not sampling noise — and reporting both
is the norm you should imitate.

## 15.4 The Control That Does the Work: Parameter Count Anti-Ranks

The most rhetorically effective part of E6-NAS is not the bracket's $\tau = 0.48$
but the *control*. The standard prior in architecture search is "bigger models are
better," operationalised as ranking by parameter count, and E6-NAS measures the
rank correlation of parameter count with test error on the same menu. It is
$\tau = -0.38$ on Adult (with its own tiny $p = 1.5\times10^{-3}$), which by the
$(1+\tau)/2$ reading means parameter count correctly orders only $31\%$ of pairs —
*worse than a coin flip*. Parameter count does not merely fail to help; it
actively *anti-ranks* the menu. A control is what converts "the bracket has
positive correlation" into "the bracket beats the obvious alternative," and a
control that anti-ranks is the strongest possible version: the cheap,
training-free bracket dominates the standard expensive prior on the very task the
prior was meant for. When you design your own experiments, the control is not
optional garnish; it is what gives the headline number its meaning.

## 15.5 Pre-Registered Gates, and an Honestly Failed One

E6-NAS states **five gates** before reporting — pre-committed pass/fail criteria
that prevent post-hoc storytelling. They are worth listing as a model: G1, that
the $\tau$ confidence interval excludes zero on *both* datasets; G2, that the
bracket beats parameter count; G3, that the top-five-by-bracket beats uniform
random selection; G4, that the end-to-end speed-up clears $10\times$; and G5, that
the test-error spread is at least five percentage points, so the menu is worth
ranking at all. The discipline shows precisely because not all five pass. G1 and
G4 *fail* — G1 because the small digits-binary menu's interval crosses zero, G4
because at a $35$-architecture menu the speed-up is only $1.6\times$ rather than
the per-architecture $20$–$133\times$. The paper reports these failures with the
same prominence as the passes. That is the point of pre-registering gates: you
commit to the criteria, then you report the verdict whichever way it falls, and a
mixed scorecard is more credible than a clean sweep precisely because it shows the
criteria were fixed in advance.

## 15.6 The Small-$n$ Failure, Tied Back to the Theorem

The digits-binary collapse — $\tau = +0.11$ with a confidence interval crossing
zero — is the failure-mode demonstration of this chapter, and its value is that
the mechanism is *predicted* rather than mysterious. With only $n_{\mathrm{tr}} =
1437$ training rows, a deep CART or a large-$k$ partition reaches a bracket lower
endpoint of exactly zero by *fitting the training rows perfectly* — the empirical
$\varepsilon^*$ is zero because every cell is pure on the sample — while the true
test error is $0.126$. The empirical bracket is exact on its train-set quantity and
silently mis-bounds the population risk, which is exactly the $O(1/\sqrt n)$
finite-sample gap of Proposition 7 made visible. The same theorem that licenses the
bracket on large data (Adult, $n_{\mathrm{tr}} = 36{,}177$, where the gap is
negligible) predicts its failure on small data. The practitioner rule that falls
out is precise: on large data, rank by the bracket and ignore parameter count; on
small data with overfitting-prone partition families, either discard the
architectures whose lower endpoint is zero or pair the bracket with a held-out
split.

---

# Chapter 16 — The Falsification Protocol (EK)

EK applies a falsification–verification discipline of the kind Kochenderfer
advocates for decision-making systems, treating the bracket as a formal
certificate to be tested rather than a number to be admired. It is the most
explicitly hypothesis-testing-flavoured part of the suite, and it carries a
soundness property worth understanding precisely.

## 16.1 The Ternary Verdict

For a candidate target error threshold $\tau$ and a row with bracket $[L, U]$, the
claim under test is "$\varepsilon^* \le \tau$," and the protocol returns one of
three verdicts. The claim is **falsified** when $\tau < L$: the target sits below
the proven floor, so no predictor in the class can meet it. The claim is
**verified** when $\tau \ge U$: the target is at or above the achievable ceiling,
so the trivial plug-in predictor already meets it. And the claim is
**inconclusive** when $L \le \tau < U$: the target falls inside the bracket, where
the method cannot adjudicate. Applied across the E1, E2, E3, and E6 rows at four
thresholds $\tau \in \{0.10, 0.15, 0.20, 0.25\}$ — with *zero new training* — the
$408$ resulting verdicts split $121$ falsified, $89$ verified, and $198$
inconclusive. Notice that the verdict is a deterministic function of where $\tau$
falls relative to the two bracket endpoints; the protocol adds no new computation,
it merely *reads* the bracket as a decision rule.

## 16.2 One-Sided Soundness, and Why Tolerance Is Fixed First

The protocol has a soundness property that is easy to violate and is the heart of
its rigour: **a verified verdict must never be falsifiable by relaxing the
tolerance, and an inconclusive verdict must never be upgraded to verified by
widening it.** The Companion Reader's Bonus 9.7 names the temptation directly —
declaring an inconclusive row "verified at a wider tolerance" — and explains why it
is forbidden: widening the tolerance to rescue an inconclusive row would, applied
evenhandedly, also let genuinely *falsified* rows slip through as verified,
destroying the one-sided guarantee. The defence is procedural: the tolerance $\tau$
is fixed *before* the verdict is computed, never adjusted afterwards to obtain a
nicer scorecard. This is the same prediction-first discipline of Chapter 13,
sharpened into a soundness theorem — the verdict is trustworthy only because the
threshold was not chosen to produce it.

## 16.3 The Inconclusive Band Is the Slack, and Cannot Be Shrunk for Free

There is a direct line from EK back to the width constant $w^*$ of Part 2 and
Part 3, and it explains *why* there must always be an inconclusive band. The
inconclusive region for a row is exactly the open interval $(L, U)$ between the two
bracket endpoints, and its width is the bracket width $\tfrac12 H - H_{\mathrm{bin}}
^{-1}(H)$, which by Corollary 2 is at most $w^* \approx 0.161$ and is *zero* only at
the degenerate entropies $0$ and $1$. So for any partition whose entropy sits in
the fat middle of the lens, there is an irreducible band of thresholds — up to
$0.161$ wide — on which the bracket *must* return "inconclusive," no matter how
much data you have, because the gap is a closed-form feature of the entropy–error
geometry, not a finite-sample artefact. This reframes the $198$ inconclusive
verdicts: they are not a weakness of the experiment but the visible footprint of
the universal slack, and the only honest way to shrink the band for a given row is
to refine the partition (lower its entropy toward zero), with the caveat from
Part 3 §10 that refinement moves the band but does not monotonically shrink it
until the entropy drops below $H^* \approx 0.722$.

---

# Chapter 17 — The Risk Decomposition and Matched-Budget Discipline (Proposition ★ and E3d)

The graph experiments introduce one more conceptual instrument — an exact
decomposition of a trained network's risk — and with it a constraint, the
*matched cell budget*, whose necessity is the subtlest in the paper and the one a
careless reproducer is most likely to get wrong.

## 17.1 The Three-Term Identity


<p align="center"><img src="illustrations/figures/p3_ch12_gnn_orbit_ambiguity_v1.png" width="75%" alt="p3_ch12_gnn_orbit_ambiguity_v1"></p>

<p align="center"><em>Orbit ambiguity on a star graph: leaves $v_1,v_2,v_3$ share a single $\mathrm{Aut}(G)$ orbit, so any depth-$L$ MPNN gives them identical embeddings.  Links $(v_0,v_1)$ and $(v_0,v_2)$ are non-isomorphic but GNN-indistinguishable — the labeling trick exists to break this symmetry.</em></p>

Proposition ★ writes the empirical risk $\hat R$ of a trained message-passing
network as an exact sum of three signed terms,
$$
\hat R = \varepsilon^*_{\Pi^{\mathrm{WL}}_L}
\;+\; \underbrace{\big(\varepsilon^*_{\Pi^Z_k} - \varepsilon^*_{\Pi^{\mathrm{WL}}_L}\big)}_{\Delta_{\mathrm{feat}}}
\;+\; \underbrace{\big(\hat R - \varepsilon^*_{\Pi^Z_k}\big)}_{\Delta_{\mathrm{head}}},
$$
which is an algebraic tautology — add and subtract the two middle quantities and
everything cancels — but a useful one, because it separates three things the
standard "accuracy after training" comparison entangles. The **WL floor**
$\varepsilon^*_{\Pi^{\mathrm{WL}}_L}$ is the structural ceiling pinned by the graph,
the labels, and the depth, independent of architecture or optimiser. The **feature
refinement** $\Delta_{\mathrm{feat}}$ is the signed gap between what the trained
features achieve, partitioned at the same cell budget, and that WL floor; a negative
value means the learned features carry label structure that depth-$L$ 1-WL does not.
The **head slack** $\Delta_{\mathrm{head}}$ is the gap between the trained head's
risk and the per-cell-majority error of the partition the head implicitly induces;
a positive value means the head leaves bracket-detectable structure on the table.
Because the identity is exact, a one-line assertion that the three terms sum to
$\hat R$ is folded into `verify.jl` as an algebraic check needing no interval
arithmetic.

## 17.2 The Matched-Budget Constraint, and Why It Is Necessary

Here is the constraint that makes or breaks the interpretation. The middle term
$\Delta_{\mathrm{feat}}$ compares two partitions — the trained-feature $k$-means
partition $\Pi^Z_k$ and the WL partition $\Pi^{\mathrm{WL}}_L$ — and it is only
meaningful as an *expressivity* statement if the two partitions have the **same
number of cells**, $k = |\Pi^Z_k| = |\Pi^{\mathrm{WL}}_L|$. The reason is that
finer partitions trivially achieve lower per-cell-majority error (refinement
monotonicity, Part 3 §10), so comparing a fine feature partition against a coarse
WL partition would measure *cardinality*, not expressivity — the finer one wins by
construction. E3d-arch-full makes this vivid and reports it honestly: on PubMed,
Twitch-EN, and ogbn-arxiv the evaluation budget $k$ is far below $k_{\mathrm{WL}}$,
and on those rows $\Delta_{\mathrm{feat}}$ flips negative "by construction," because
$\varepsilon^*_{\Pi^Z_k}$ is evaluated on a strictly coarser partition. The
ogbn-arxiv block, with $k_{\mathrm{WL}} = 161{,}943$ against $k = 4096$, a
$39\times$ coarsening, is the clean anchor of this confound: the negative
$\Delta_{\mathrm{feat}}$ reproduces deterministically across all architectures and
seeds and says nothing about features versus WL.

## 17.3 The Resolution Condition, a Second Necessary Constraint

Matching the budget is necessary but not sufficient. There is a *second* condition,
which the paper calls the resolution condition: both partitions must be coarse
enough relative to the dataset that per-cell majority is not simply *memorisation*,
formalised as $k/|V| \le \kappa$ for a small constant ($\kappa \le 0.1$ in the
relevant sweep). The need for this is the partition-cardinality-collapse phenomenon
of Part 3 §10 and the paper's Proposition 4.5: when $k/|V|$ approaches one, nearly
every cell is a singleton, per-cell majority is per-vertex memorisation, and the
"expressivity" comparison is vacuous on both sides. This is why the paper is careful
to state that the matched-$k$ rows of E3d-arch-full, which have $k/n \in
\{0.61, 0.87\}$ on CiteSeer and Cora, test only a *fixed-cell-budget* claim and not
expressivity, and why the genuine expressivity finding is deferred to the separate
E3d-arch-kll-n experiment that re-runs at $k \in \{8,16,32,64\}$, giving
$k/n \in [0.003, 0.024]$ — two orders of magnitude below collapse. Only there, with
both constraints satisfied, does "trained features beat 1-WL at the same budget"
become a clean expressivity statement.

## 17.4 Reporting Variance: Mean ± Std Over Seeds, and the First-Seed Rule

The trained-network experiments report every quantity as a mean plus or minus a
standard deviation over several random seeds, and this is the appropriate
inferential summary for a stochastic training procedure: a single seed could be
lucky or unlucky, and the spread across seeds is itself a measured quantity. The
aggregator trichotomy of Part 3 §12 shows up precisely *in* this spread — on
ogbn-arxiv, sum-aggregating GIN exhibits a seed-to-seed standard deviation
$10.7\times$ that of the next-noisiest architecture, the empirical signature of the
$\Delta_{\max}$ Lipschitz amplification predicted by Lemma 6′. There is a companion
discipline the Companion Reader insists on, the **first-seed rule**: every
numerical claim must hold under the *first* seed, with subsequent seeds serving as
sanity checks rather than as a menu from which to pick the best number. Re-running
with a fresh seed and reporting the prettier result is cherry-picking; reporting the
mean and the spread over a pre-committed set of seeds is not. When the underlying
hardware is non-deterministic — as Apple MPS is, so per-seed numbers drift on re-run
— the honest move is to report that signs and trends are robust even though exact
digits are not, which is what the paper does.

---

# Chapter 18 — The Necessity of the Constraints, Consolidated

Scattered through the experiments are constraints that look like fine print but
are load-bearing, and it is worth gathering them in one place with the reason each
cannot be dropped, because reproducing the *constraints* is as much a part of
faithful replication as reproducing the *numbers*.

The **binary-label** restriction is what gives the bracket a closed form: the
inverse $H_{\mathrm{bin}}^{-1}$ exists on the increasing branch, and the per-cell
Hellman–Raviv coefficient is the clean constant $\tfrac12$. The Companion Reader's
Bonus 9.8 spells out why this is not cosmetic — extending to multi-class by
replacing $H_{\mathrm{bin}}$ with full Shannon entropy makes the per-cell
inequality change *shape*, the $\tfrac12$ becoming a piecewise function of the class
count, and the upper envelope ceasing to admit a closed form. Binarising is the
choice that makes the bracket closed-form, not a convenience.

The **finite $V$** restriction is what reduces probability to counting and lets the
verifier use exact rational arithmetic; the infinite-domain case needs the
measure-theoretic care the paper explicitly defers to Ho–Verdú. The
**positive-mass cells** assumption is what keeps every conditional well-defined, as
Part 1 §1.2 warned. The **$\eta$ bounded away from zero** condition of Chapter 14 is
what keeps the proved concentration constant finite; a near-pure cell makes
$\kappa(\delta,\eta)$ blow up, and the rate survives in its $\kappa$-free practical
form but not in the form the theorem proves. The **matched cell budget** and the
**resolution condition** of Chapter 17 are what make a feature-versus-WL comparison
an expressivity statement rather than a cardinality artefact. The **large-$n$**
regime of Chapter 15 is what makes the bracket's empirical lower endpoint a faithful
proxy for population risk; small $n$ lets overfitting-prone families reach a
spurious zero. And the **fixed-tolerance** rule of Chapter 16 is what gives the
falsification protocol its one-sided soundness. Each of these is a precondition you
must check before a claim transfers, and each has a named failure mode the paper
exhibits when it is violated — which is the most convincing demonstration that the
constraint is real.

---

# Chapter 19 — A Protocol for Your Own Experiments

The point of all this is to let you extend the work with the same rigour, so this
final chapter distils the suite's practice into a sequence you can follow for a new
experiment — on a new dataset, a new architecture family, or a new partition
construction.

Begin by **stating the prediction** the theory makes, in writing, before touching
data; if you cannot state what the bracket predicts for this experiment, the
experiment is decoration and you are not ready to run it. Next, **classify the
experiment** as an identity check, genuine evidence, or a failure-mode
demonstration, because the standard of proof differs: an identity check needs only
to confirm the implementation, evidence needs an inference procedure and a control,
and a failure demonstration needs the mechanism tied back to a theorem. Then
**choose the inference technique to match the claim** — a concentration rate calls
for Hoeffding with an honest accounting of the proved constant and a bootstrap to
show the practical interval; a ranking claim calls for Kendall's $\tau$ with a
$p$-value, a confidence interval, and a control that represents the obvious
alternative; a certificate claim calls for the ternary falsification verdict with a
tolerance fixed in advance.

Before running, **pre-register the gates**: the specific, falsifiable pass/fail
criteria, including a minimum effect size so you do not celebrate ranking a menu
that was not worth ranking. **Fix the seeds** in advance and commit to the
first-seed rule, reporting mean and spread over the committed set rather than the
prettiest draw, and disclosing when hardware non-determinism means only signs and
trends are stable. **Check every precondition** from Chapter 18 that your claim
relies on — binary labels, positive-mass cells, matched budgets, the resolution
condition, a large enough $n$, cells bounded away from purity — and *disclose the
regime*, because, as E3d-arch-full shows, the same number means opposite things
inside and outside the cardinality-collapse regime, and reporting a sign without
its budget pair is the single most common misreading. Finally, **report the failure
modes with the same prominence as the successes**, and design an adversarial
perturbation that would flip your result from verified to falsified; if no such
perturbation exists, you have not found the boundary of your claim and it is
over-stated. Reproducing this paper to the standard of a co-author means
internalising this protocol, not merely re-running the scripts — and it is the same
protocol that will keep your own extensions honest.

---

# Part 5 Exit Tests

**Exit Test 5.1 (Epistemics).** For each of E1, E6-NAS, and the ogbn-arxiv
cardinality collapse, state in one sentence whether it is an identity check,
genuine evidence, or a failure-mode demonstration, and what would have to happen
for the result to be "surprising."

**Exit Test 5.2 (Concentration).** Using the E7 bound $\sqrt{\log(4m/\delta_{\mathrm{conf}})/(2n)}$
with $m = 16$ and $\delta_{\mathrm{conf}} = 0.05$, compute the analytic bound at
$n = 5000$ and confirm it against the table value $0.0267$. Then explain in two
sentences why the empirical coverage is $1.000$ rather than $0.95$, and why the
*proved* constant $\kappa(\delta,\eta)$ is vacuous on the Adult partition.

**Exit Test 5.3 (Rank correlation).** A five-architecture menu has bracket scores
ranking the architectures $A < B < C < D < E$ and test errors ranking them
$A < C < B < D < E$. Count the concordant and discordant pairs, compute Kendall's
$\tau$, and state the fraction of pairs the bracket orders correctly via the
$(1+\tau)/2$ identity. Then explain in one sentence why $\tau$ rather than Pearson
is the right statistic for a pre-filter.

**Exit Test 5.4 (Falsification).** A row has bracket $[0.05, 0.18]$. Give the
verdict on the claim "$\varepsilon^* \le \tau$" for each of $\tau \in
\{0.03, 0.12, 0.25\}$, and explain why upgrading the $\tau = 0.12$ verdict to
"verified" by widening the tolerance would break one-sided soundness.

**Exit Test 5.5 (Matched budget).** On ogbn-arxiv, $k_{\mathrm{WL}} = 161{,}943$
and the evaluation budget is $k = 4096$. Explain in two sentences why the negative
$\Delta_{\mathrm{feat}}$ on this row is uninformative about expressivity, and what
experiment design (constraint and value) would make it informative.

---

# Summary Table — Part 5 Inference Techniques and the Constraints They Need

| Technique / object | Where used | What it establishes | Load-bearing constraint |
|---|---|---|---|
| Exact + interval arithmetic | `verify.jl` | bracket never violated; $w^* = 0.1610$ exact | finite $V$, binary $f$ |
| Identity check | E1, E2 | implementation correct; bracket is a-priori | CART/LR converge to per-cell majority |
| Hoeffding concentration | E7, Prop 7 | $\Delta_n \le \sqrt{\log(4m/\delta)/(2n)}$, $\Theta(1/\sqrt n)$ rate | $\eta$ bounded from $0$ (else $\kappa$ vacuous) |
| $4m$ union budget | Prop 7 / E7 | two two-sided controls per cell (rate and mass) | $m$ positive-mass cells |
| Bootstrap percentile | E7 | empirical coverage $1.000$ vs nominal $0.95$ | large $n$; conservatism expected |
| Kendall's $\tau$ | E6-NAS | $\tau = 0.48$, $74\%$ pairwise agreement | ranking (not regression) claim |
| $p$-value + CI | E6-NAS | association significant; CI excludes $0$ | menu large enough ($A = 35$) |
| Parameter-count control | E6-NAS | $\tau = -0.38$; the obvious prior anti-ranks | a control that anti-ranks is strongest |
| Pre-registered gates | E6-NAS | G1–G5 pass/fail fixed in advance | criteria committed before running |
| Ternary falsification | EK | $121/89/198$ over $408$ rows | tolerance fixed first (one-sided soundness) |
| Inconclusive band $= $ slack | EK | irreducible band $\le w^* \approx 0.161$ | entropy in the fat middle of the lens |
| Three-term decomposition | Prop ★, E3d | separates WL floor / features / head | matched budget $k = k_{\mathrm{WL}}$ |
| Mean ± std over seeds | E3d-arch | variance is the aggregator signature | first-seed rule; no cherry-picking |
| Resolution condition | E3d-kll-n | expressivity (not cardinality) reading | $k/|V| \le \kappa \approx 0.1$ |
