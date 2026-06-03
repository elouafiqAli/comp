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
Keep this number $0.724$; we will run it through the bracket in Chapter 5 and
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
