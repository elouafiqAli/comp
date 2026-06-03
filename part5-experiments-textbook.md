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
