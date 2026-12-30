# What changes when the surviving program must fit in one qubit?

Keep the [parallel query and flagged-loss model](model.md) with one erasure and one late data qubit. Immediately after loss, compress the survivors into one qubit and unlimited classical data. No quantum system bypasses loss. The accepted channel must be exact for every phase, position and reference-entangled input. Write $`p_N`$ for optimal worst-case success.

The [one-qubit stability proof](https://github.com/GoGoKo699/One-Qubit-Phase-Program/blob/381ee651ddf7b21883d6646f3cf75dbe501642b6/science/erased-program.md) gives

```math
\pi\left[1+\frac49(1/4-1/\pi^2)^2\right]
\le\liminf N(1-p_N)
\le\limsup N(1-p_N)\le 2\pi .
```

The left endpoint is about 3.17246. Revealing the lost bit in the converse still leaves a strict gap above the lossless constant $`\pi`$.

## A test for incompatible survivor profiles

Let $`w_m`$ be the original charge law. Averaging over erased positions gives masses $`(N-l)w_l/N`$ at survivor charge l with erased bit zero, and $`(l+1)w_{l+1}/N`$ with erased bit one. This step of the [maximal-batch calculation](maximal-batch.md) needs no permutation symmetry. For original fraction $`x=(l+b)/N`$ and lost bit b, the mean of $`(b-x)\,\mathrm{sgn}(x-1/2)`$ vanishes identically, since the average bit at fixed original weight is x.

In contrast, on either branch a normalized first-sine profile $`2\sin^2(\pi(l+1)/N)/N`$ has limiting test mean $`-(1/4-1/\pi^2)`$. The one-qubit proof quantifies the cost of reconciling these statements. For each refined successful record the coherent amplitude f must cover both unshifted and shifted outputs. Its absolute-value overlap with the first sine defines a squared deficit h² equal to one minus squared overlap. Moving mass away from the sine increases the required failure per success by at least $`(\sin(2\pi/N)-\sin(\pi/N))h^2`$. Total variation from the sine law is at most h. The test has range length at most $`3/2`$ at fixed b. Thus a positive average deficit is necessary even as failure tends to zero.

For achievability split the queries into two independent lossless programs of length $`\lfloor N/2\rfloor`$, padding any extra site with zero. Select an intact program using the position alone, compress that block after erasure and use its exact decoder. This gives the upper endpoint as a bound. A sharp constant and its possible dependence on access to the erased bit remain open.

[Overview](../README.md)

[Companion analysis in One-Qubit-Phase-Program](https://github.com/GoGoKo699/One-Qubit-Phase-Program/blob/381ee651ddf7b21883d6646f3cf75dbe501642b6/science/erased-program.md). Use the second path eigenvalue to bound the distortion of a nearly optimal program.
