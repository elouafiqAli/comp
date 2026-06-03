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

## 2.5 Why Coarsening Costs You: Conditioning on $Y$ versus on $T(Y)$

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
