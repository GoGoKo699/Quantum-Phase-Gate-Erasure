# Finite verification

From the repository root, run the Python standard-library suite:

```sh
python3 -m unittest discover -s verification -v
```

The checks use integers, rational probabilities, and symbolic powers of the unknown phase. They cover:

- [Two lost qutrits](test_three_level_filter.py) out of eight. The check tests the Gram bound and left inverse on 196 blocks, all matrix units on two data qubits, and exact success 1/63 for every request. The [derivation](../science/three-level-filter.md) gives the large-register construction separately.
- Charge-window overlap and its translated-total-variation and concentration bounds, including a gapped profile where the concentration bound is strict.
- The lossless and full-loss endpoints and the range of batch sizes with positive exact success.
- Successful filter action on a joint data and reference superposition. Each branch gives the intended data phases together with one common phase for that branch, and the squared filter amplitudes obey the trace-nonincreasing condition.
- The hypergeometric mean-squared error of the erased-charge estimator and the posterior variance bound on an asymmetric probe profile.
- Every one-site erasure pattern for two five-probe blocks. The joint two-gate success probability is exactly `2/3`. The product-probe success ceiling is `84883/131072`, approximately `0.64760590`.
- Two-site erasures across a small block layout and selected product profiles for the Fourier bound.
- The [maximal-batch graph probe](../science/maximal-batch.md). The suite checks rational overlap bounds through 101 probes. It enumerates signed probe strings, verifies the two hidden branch responses, and checks selected data–reference coherences for every erased position with four through nine probes. With eight probes the graph filter succeeds on seven delayed data qubits with probability 15/383, against the exact product optimum 1/128.
- The [near-maximal graph probe](../science/near-maximal-batch.md) and its multi-shift filter. The suite verifies both uncut and truncated Gram inequalities for all flags in four finite layouts. It checks every data-charge matrix unit with exact Fourier coefficients, reproduces the eight-call six-gate witness $`30/383`$, and certifies the exact revealed-bit upper bound $`3/25`$ with rational primal and dual data. It checks the product-charge bound on fair and nonuniform product probes and the analytic separation in the eight-call case.

- The [fixed-loss maximal-batch verifier](test_fixed_loss.py) counts all signed survivor strings at every charge of the sixteen-probe, two-loss graph. It reconstructs the interior Gram matrices, checks their dual rows and both endpoint phases, and certifies the exact unconditional lower bound $`90200/78898617`$ against $`1/16384`$ for product probes. Rational Gram inequalities also cover 17 probes and two losses, 32 and 37 probes and three losses, and 131 probes and four losses.

- The [queried-label tests](test_growing_loss.py) expand computational strings and project all data weights for 63 budgets with four through twelve probes. Each contributing hidden string must have the same magnitude and the prescribed phase offset across weights. Separate counts check both endpoint events through ten probes and every fixed erased set's layout factor through nine probes. Rational tests check the two-loss harmonic formula through 149 probes, including the exact sixteen-call probability $`21021/1534073`$, and the normalization and endpoint inequalities at selected budgets through 512 survivors and 257 losses. The [growing-loss proof](../science/growing-loss.md) establishes the asymptotic statements.

- The [visible-layout suite](test_visible_layout.py) compares the preparation recurrence with direct string enumeration through nine sites, then checks 367,009 completions and phase powers through ten probes. At three sites it distinguishes endpoint alignment from the necessary interior response. At four sites it checks all erasures and all data-weight coherences of the twelve-string receiver, the exact optimum $`1/6`$ and the general prefix guarantee $`1/7`$. Separate rational tests enumerate endpoint costs for unequal odds and verify the finite bounds for sequences approaching half loss through 4,096 probes. The [proof](../science/visible-layout.md) gives the asymptotic ratio and the exact exponent.

See the [proof](../science/proof.md) for the arbitrary-probe converse, the uniform asymptotic bounds, and the Fourier inequality behind the product ceiling.

The [marked-set verifier](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/main/verification/check_flagged_erasure.py) checks the qutrit construction and finite converses for flagged marked-address search. See [flagged marked-address search](../science/flagged-search.md) for how its exact checks differ from the charge-profile checks above.

## Square-root window checks

The [exact tests](test_gaussian_window.py) verify the hypergeometric window minimum against both endpoints through 15 calls. They check the estimator-centered converse with flat, gapped and nonuniform priors. For the [paired-sign example](../learning/WORKED_EXAMPLE.md#separating-two-hidden-strings) they enumerate all eight erasures, calculate both dual-row responses, verify every relative data phase and obtain 1/5 exact success. Separate rational comparisons at 100, 400 and 900 calls check the central overlap and fair-product benchmarks near loss fraction one quarter. The normal limit and existence of simultaneous filters are analytic results in [the proof](../science/gaussian-window.md).
