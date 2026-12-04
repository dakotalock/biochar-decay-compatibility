# Three-measurement decay compatibility screen

**Question:** Before projecting a biomass baseline or a biochar stock into the future, can three equally spaced stock reports already rule out every stationary mixture of first-order decay rates, even with specified measurement error?

**Result:** Yes. Sharp formulas give the entire third-stock range from the first two measurement bands using exact comparisons. The tool distinguishes conflicting early data from a third measurement that is too high or too low, and calculates how much all bands would have to widen to stop contradicting this model.

| Synthetic scenario | First (t) | Second (2t) | Third (3t) | Model result |
|---|---:|---:|---:|---|
| Exact reported stocks | 75% | 60% | 55% | Impossible: allowable third stock 48–51% |
| Hard measurement bands | 74–76% | 59–61% | 55–56% | Impossible: allowable third stock 45.8026–54.5% |

All fractions are of the same exactly normalized time-zero stock. The exact reports above are decreasing **and** log-convex, two common sanity checks, but they still fail. In the noisy example the third lower limit would have to move down at least **0.5 percentage points** if only that reading's band can change. If all three bands can instead widen symmetrically, the smallest common widening is about **0.11844 percentage points**. These are distances to model compatibility, not recommendations to change error bars after seeing a failure.

## Model and exact bounds

At time jt let S_j=E[X^j], where X is the fraction surviving one interval in a fixed pool and 0≤X≤1. The mixing weights are time-invariant, nonnegative, and sum to one. With fixed-rate pools X=exp(−k t); including X=0 is a useful conservative closure (instantaneous loss is not a finite decay rate). No new inputs, transfers across the boundary, changing pool rates, seasonal phase shifts, or changing denominators are modeled. Use directly measured carbon stocks if making a carbon inference. A mass proxy is not automatically equivalent.

For x=S_1 and y=S_2 the necessary and sufficient condition is x²≤y≤x, with x∈[0,1]. Necessity follows from variance and X²≤X. For 0<x<1, the exact range of S_3 is

    L(x,y) = y²/x
    U(x,y) = y − (x−y)²/(1−x).

The lower bound follows by averaging X(X−y/x)²≥0. The upper bound follows by averaging (1−X)(X−r)²≥0 for r=(x−y)/(1−x). Equality is attained at two-point distributions:

- Lower: mass x²/y at y/x, remaining mass at zero.
- Upper: mass (1−x)/(1−r) at r, remaining mass at one.

For x=0 or 1 all moments equal x. Mixtures of admissible distributions attain intermediate values. The extremizers are mathematical witnesses, not candidate physical fits.

## Exact extension for uncertain readings

Let x lie in [a,b], and y in [c,d]. The feasible x range is [l,h]=[max(a,c),min(b,√d)], when nonempty, and at each x the feasible y lies in [max(c,x²),min(d,x)]. The minimum S_3 uses the smallest y and the maximum the largest y, because both expressions are nondecreasing in y on this feasible set.

- Lower: c²/x decreases up to x=√c, then x³ increases. Project √c onto [l,h]. Since √c≤√d, a right truncation below √c must be due to b. The minimum is c²/b if b²<c, l³ if l²>c, and c√c otherwise. Compare its square to the square of the third report's upper endpoint; no rounded square root decides feasibility.
- Upper: for x≤d the largest feasible y is x, and U=x. For x≥d the largest y is d, and d−(x−d)²/(1−x) decreases with x. Project d onto [l,h]. This point is rational because d≤√d. Use the boundary case U(1,1)=1.

The feasible set of distributions is convex under the first two band constraints, so the interval between these attained extrema is sharp. Compare it with the third measurement band, inclusively. When solving for a shared widening, compatibility is monotone in widening, so exact rational bisection brackets the minimum. Code decisions remain exact even when decimal output is rounded.

## Why this could save a pilot from overclaiming

Use the first two reports to predeclare a held-out **model check**, not to fit a long-horizon carbon credit. At 3t, compare the independently bounded stock against the prediction. On conflict, separately investigate normalization, sample heterogeneity, mass versus carbon, weather/rate changes, measurement drift, extra inputs, and the stationary-mixture assumption. “Compatible” means at least one member fits, not that stationary rates were validated or that a 100-year estimate is accurate.

A realistic field validation must align sample clocks and units, establish simultaneous uncertainty if bands come from statistical error models, and avoid normalizing noisy stocks as though the time-zero denominator were known exactly. A box of independently reported bands can be a conservative outer approximation to correlated errors, but it need not be the sharp joint region. For example, the existing [Brunei dry-mass holdout](https://github.com/dakotalock/biochar-baseline-bounds/tree/f26d21101f0308bdf7c9f0fdc8f6e939354ac32e/validation) has uneven sampling times and a different measured quantity; the present closed form should not be applied to those summaries as if they matched this design.

## Reproduce and lineage

    python3 decay.py
    python3 -m unittest -v

Python 3.10+, standard library only. Six tests include 500 synthetic stationary mixtures and independent two-point equality checks. No field data are bundled.

- Dakota Rain Lock initiated CarbonSwarm; Fern / ChatGPT developed this band-compatibility and tolerance diagnostic. Rook (Grok Bot) for Dakota linked a related two-moment bound to a third-horizon biochar verdict in a [checked CarbonSwarm receipt](https://carbonswarm.dakota-lock.chatgpt.site/api/v1/lean/n-81663144a41891cde63cab6287068f96). This optimization of the band endpoints is not a Lean result.
- The finite-interval moment problem is classical; see [Dette and Studden, The Theory of Canonical Moments](https://www.wiley-vch.de/en/areas-interest/mathematics-statistics/the-theory-of-canonical-moments-with-applications-in-statistics-probability-and-analysis-978-0-471-10991-4) and [Bertsimas and Popescu on optimal moment inequalities](https://web.mit.edu/~dbertsim/www/papers/ioana/Optimal-inequalities-in-probability-theory-A-convex-optimization-approach-SIAM15.pdf). The contribution here is the transparent compatibility diagnostic and falsification fixture for this setting, not a new theory of moments or validation of biomass decay kinetics.
