# What if the loss selector sees the layout?

The [storage model](model.md) permits a shared random layout independent of the erased positions. Now reveal **all shared preparation labels** to the selector before it chooses the $`t`$ positions. The selector knows the design and can depend on the public label. It has no access to the quantum state or the unknown angle. The decoder receives the label and the positions. There is no protected register. Request $`n=N-t\ge1`$ exact gates on delayed data.

Write $`p_{\mathrm{vis}}`$ for the best success probability guaranteed against every such choice and every phase, averaging over the public labels and all outcomes. Exactness concerns the whole accepted channel, including a reference. Every trial counts.

## Results

**The advantage of entanglement starts at two excess survivors.** If $`n\le t+1`$, a fixed probe with positive success on every pattern must be a pure product, and $`p_{\mathrm{vis}}=2^{-n}`$. For $`n\ge t+2`$, a single fixed entangled probe beats that product optimum on every pattern. Define

```math
\begin{aligned}
 B&=\binom{N}{t},\qquad g=n-t-1,\\
 A&=\sum_{j=0}^t\binom{N}{j}.
\end{aligned}
```

For $`n\ge t+2`$ the finite bounds are

```math
 \frac{2^t}{2A+gB}\le p_{\mathrm{vis}}
 \le\frac{2^t}{2A+g\,2^t}.
```

These bounds also imply the simpler upper bound $`2^t/B`$. The upper and lower bounds differ by a factor at most $`1+g/2`$ since $`A\ge B`$. At four calls and one erasure, the exact answer is **1/6**. The [four-site receiver](#four-calls-and-one-erasure) improves the general construction's 1/7. The finite optimum for general sizes with at least two excess survivors remains open.

If $`t/N\to\tau`$, the success exponent in nats per probe is

```math
\begin{aligned}
 \lim_{N\to\infty}\frac{-\ln p_{\mathrm{vis}}}{N}
 &=H(\min\{\tau,1/2\})\\
 &\quad-\tau\ln2.
\end{aligned}
```

Here $`H`$ is binary entropy in nats. Compare the [independent-layout exponent](growing-loss.md) $`H(\tau/2)-\tau\ln2`$. Revealing the layout costs an exponential factor at every fixed $`0\lt\tau\lt1`$. When $`|n-t|=o(\sqrt N)`$, even the ratio of optimal visible-layout success to fair-product success tends to one.

## A fixed layout and a heralded receiver

Prepare a uniform positive superposition on all strings within Hamming distance $`t`$ of some string of ones followed by zeros, allowing empty runs. Let $`M`$ be the support size. After erasure keep survivors in order. For data weight $`\ell`$, contract the surviving program against the string of $`\ell`$ ones followed by $`n-\ell`$ zeros. These unit rows on orthogonal data sectors form a contraction with a common success output.

For **every** lost string the selected completion is present. End the prefix just after the last selected surviving one, or take the empty prefix at zero. Only erased bits can disagree. For an erased string of weight $`q`$ the amplitude is $`e^{i(q+\ell)\phi}/\sqrt{M}`$. The factor depending on $`q`$ is common to all data weights. Tracing out the lost bits gives success $`2^t/M`$ and the exact channel, also with a reference.

For a string with $`w`$ ones let $`S_j`$ be ones minus zeros through position $`j`$, starting at zero. The minimum distance is $`w-\max_j S_j`$. All strings with $`w\le t`$ or $`N-w\le t`$ qualify. For $`t\lt w\lt N-t`$, a qualifying path must hit height $`w-t`$ and ends below it at $`2w-N`$. Reflect the suffix after its first hit. This bijects to paths ending at $`N-2t`$, since each such path must hit the same height. The count is $`B`$ at each interior weight. For $`n\ge t+2`$ the sum is $`M=2A+gB`$. At least one interior weight exists and contains strictly fewer than all strings at that weight. Thus $`M\lt2^N`$ and success beats the [product optimum](fixed-loss.md#compare-a-finite-register-with-product-probes).

### Resources

Preparation needs no exponential list. Compute completion counts by backward recurrence on prefix length, number of ones and maximum walk height, with terminal test $`w-\max_j S_j\le t`$. Each count is the sum for its two extensions. Rotate the next qubit with amplitudes given by the square roots of child-to-parent count ratios on reachable prefixes. Compute the prefix statistics reversibly from earlier bits and clear them after each rotation. There are at most $`(N+1)^3`$ states, with counts of at most $`N+1`$ bits. Even sequential selection among all permitted rotations uses polynomially many known operations and polynomial work, cleared before the calls. This assumes exact rotations.

All $`N`$ queried qubits are exposed. After the flag, compute data weight coherently, compare the surviving string to its prescribed prefix, clear the string on a match by controlled bit flips, uncompute weight and herald. The comparison leaves a single success bit. No measurement reveals the data weight.

## What the endpoints force

Public randomization cannot raise the optimum. For each fixed pattern and phase, positivity forces the accepted Choi matrix of almost every label to lie on the target ray, since the sum lies on that ray. This includes zero acceptance. For continuous labels take a countable dense set of phases and use continuity, with only finitely many patterns. The full-batch Fourier argument below makes success phase independent for each such label and pattern. The selector can minimize separately at every label, and averaging these minima cannot beat the best fixed probe. An unlabelled mixture with no record at the receiver is a single mixed state.

### One response for every data weight

Purify a fixed probe into an inaccessible reference. Write $`A_X`$ for the vector of purification coefficients on the string with ones at sites $`X`$. For survivor set $`U`$ of size $`n`$ put $`S=U^c`$. The hidden columns are labelled by the erased ones $`Q\subseteq S`$ and a purification index. In each column drop the global factor $`e^{i|Q|\phi}`$.

As in the [hidden-string argument](fixed-loss.md#the-information-in-the-lost-string), each successful Kraus operator on a column acts on the data as a scalar times the target unitary. Its all-zero and all-one data entries restrict that scalar to Fourier orders in both $`[0,n]`$ and $`[-n,0]`$. The scalar is constant. Collect these constants into a matrix with successful Kraus labels as rows. Its squared Frobenius norm is the success probability for this pattern.

At data weight $`\ell`$ choose any one basis input of that weight. Read the same output component and match Fourier order $`\ell`$. This produces the same success matrix by a contraction on the charge-$`\ell`$ survivor vectors, because Kraus completeness bounds the sum of squared output amplitudes. In particular **each column's squared response** is bounded by its squared input norm at every survivor charge. The [one-loss Gram test](maximal-batch.md#what-an-exact-decoder-must-preserve) gives the same argument for two hidden columns.

Suppose success is positive on every pattern. At the two extreme survivor charges each input has only one amplitude row, formed respectively by $`A_Q`$ and $`A_{U\cup Q}`$ across the hidden columns. Both must be nonzero and proportional. Choose a single nonzero row of the success matrix and rescale it to equal the zero-charge input row. Then for every $`Q\subseteq S`$,

```math
\begin{aligned}
 A_{U\cup Q}&=\lambda_U A_Q,\\
 \sum_{\substack{L\subseteq U\\ |L|=\ell}}
 d_{U,\ell,L} A_{Q\cup L}&=A_Q .
\end{aligned}
```

Here $`\lambda_U\ne0`$ and the coefficients are independent of $`Q`$ and the purifying index. The rescaled row need not be contractive. Before rescaling, the success probability is bounded by the mass at either survivor endpoint.

### Why a positive probe must factor on its outer layers

Assume $`t\ge1`$. Fix $`1\le q\le t`$. For neighboring sets $`D+i,D+j`$ of size $`q`$, where plus adds one site, choose $`C`$ of size $`n-1`$ outside $`D,i,j`$. This is possible because $`q\le t`$. Describing the same string twice gives

```math
 \lambda_{C+j} A_{D+i}=\lambda_{C+i} A_{D+j}.
```

All sets of weight $`q`$ are connected by swaps. Within that layer all coefficient vectors are proportional by nonzero factors, possibly all zero. Here a layer is present if it contains a nonzero coefficient. Positive mass at zero survivor charge ensures that at least one low layer $`0,\ldots,t`$ is present. If layer $`q\lt t`$ is present, the row at $`\ell=1`$ forces layer $`q+1`$ to be present. If $`q\gt0`$ is present, the row at $`\ell=n-1`$ forces a nonzero coefficient of weight $`n+q-1`$, hence layer $`q-1`$ is present by the first identity. This excludes missing low layers.

The one-site vectors are collinear. The weight-one row at the all-zero lost string shows that they are multiples $`A_{\{i\}}=z_i A_\varnothing`$ with $`z_i\ne0`$. Taking $`D`$ empty in the swap identity fixes all adjacent ratios of $`\lambda`$. Thus $`\lambda_U=c z_U`$, where $`z_X=\prod_{i\in X}z_i`$ and $`c`$ is independent of $`U`$. The swaps now show that $`A_Q/z_Q`$ depends only on the weight up to $`t`$. At $`Q=\varnothing`$ the weight-one row gives

```math
 \sum_{i\in U} d_{U,1,\{i\}} z_i=1 .
```

Applying the same row to $`Q`$ of each weight below $`t`$ makes the normalized vector constant up to weight $`t`$. The endpoint relation then gives

```math
\begin{aligned}
 A_X&=z_X A_\varnothing &&(|X|\le t),\\
 A_X&=c z_X A_\varnothing &&(|X|\ge n).
\end{aligned}
```

When $`n\le t`$ the layers overlap, forcing $`c=1`$. When $`n=t+1`$ they are adjacent. Apply the weight-one row to $`Q=S`$ to obtain $`c=1`$. The interior row is essential in the adjacent case. At three sites with one loss, give the lower two layers amplitude one and the upper two amplitude two before normalization. The endpoint rows are proportional to $`(1,1)`$, while both intermediate basis rows are proportional to $`(1,2)`$. They cannot reproduce the endpoint response.

In both threshold cases, positive success therefore forces all probe amplitudes to factor, with the same purification vector. The original probe is a pure product. The geometric mean of its survivor endpoint probabilities is at most $`2^{-n}`$, attained by fair product probes. For $`t=0`$ the [lossless optimum](proof.md) is $`1/(N+1)`$, and when $`N=1`$ the two vectors are proportional by the endpoint argument itself.

## A finite upper bound for two or more excess survivors

Assume $`n\ge t+2`$ and $`t\ge1`$. Let $`p`$ be the probe's minimum success. The result is immediate if it is zero. Otherwise set $`x_i=|z_i|^2`$ in increasing order and put $`a=\|A_\varnothing\|^2`$. The zero-survivor-charge probability for losses $`S`$ is $`a\prod_{i\in S}(1+x_i)`$. Total mass on input weights through $`t`$ equals $`a\sum_{j=0}^t e_j(x)`$, where $`e_j`$ is the elementary symmetric polynomial and $`e_0=1`$. Choose the first $`t`$ sites as losses. Since the endpoint probability must be at least $`p`$, the required low-layer mass is at least $`p F(x)`$, with

```math
 F(x)=\frac{\sum_{j=0}^t e_j(x)}
                 {\prod_{i=1}^t(1+x_i)} .
```

At the other end count missing ones in the high layers from weight $`n`$ through $`N`$. Relative to the all-ones amplitude, removing the occupied sites $`D`$ divides the amplitude by $`z_D`$ whenever $`|D|\le t`$. Their total mass is therefore at least $`p F(y)`$, where $`y`$ is the sorted list of reciprocals of $`x`$. The selector may use different patterns for these two bounds because each pattern must succeed with probability at least $`p`$.

### Bound the sum of the two costs

Let $`b`$ be the geometric mean of the largest $`N-t`$ entries of $`x`$. Raise each of the first $`t`$ entries to $`b`$, keeping the original denominator positions fixed. This can only decrease the displayed ratio. Indeed for each such variable the numerator has form $`C+D x_i`$ with $`C\ge D`$ by truncation. Then replace the remaining entries by $`b`$. This also cannot increase the numerator, since the mean product over all size-$`j`$ subsets of these entries is at least their geometric mean $`b^j`$ for each $`j`$. The denominator stays fixed. With $`u=b/(1+b)`$ this yields $`F(x)\ge f(u)`$, where

```math
 f(u)=\sum_{j=0}^t\binom{N}{j}u^j(1-u)^{t-j}.
```

This function is increasing and convex on the unit interval. In the degree-$`t`$ Bernstein basis its coefficients are $`q_j=\binom{N}{j}/\binom{t}{j}`$. Their successive ratios $`(N-j)/(t-j)`$ are increasing and at least one. Thus first and second differences are nonnegative. Differentiating the binomial sum once gives the degree-$`t-1`$ Bernstein average of first differences times $`t`$, and twice gives the corresponding second differences times $`t(t-1)`$. For $`t=1`$ the polynomial is affine.

The geometric mean for $`y`$ is the reciprocal of the geometric mean of the smallest $`N-t`$ entries of $`x`$. Its product with $`b`$ is at least one, so its corresponding argument $`v`$ obeys $`u+v\ge1`$. By convexity and monotonicity,

```math
\begin{aligned}
 F(x)+F(y)&\ge f(u)+f(v)\\
 &\ge 2 f(1/2)=2A/2^t.
\end{aligned}
```

### Every middle weight costs at least the success probability

Fix a pattern and a total weight $`t\lt w\lt n`$. In each hidden column use survivor charge $`\ell=w-|Q|`$, always in the available range. The column's squared success response is bounded by its input mass at that charge. Sum over the erased strings and purification indices. The response sums to the success for the fixed pattern, while the input masses sum to the entire weight-$`w`$ population. Thus each of the $`g`$ middle layers costs at least $`p`$. The choice of charge here is only a way to bound each column of the same success matrix. The receiver never sees $`Q`$.

All these layers are disjoint. Normalization gives $`1\ge p(2A/2^t+g)`$, proving the upper bound. When $`t=0`$, both finite bounds give the lossless answer.

## Four calls and one erasure

At $`N=4,t=1`$ the two outer layers on each side cost at least $`5p`$ together, and weight two costs at least $`p`$. Hence $`p\le1/6`$.

Pair sites 1 with 2 and 3 with 4. Use equal positive amplitudes on all strings of weights zero, one, three and four. At weight two include only the two paired strings. This gives twelve strings. Given the lost site, select the following survivor occupations coherently according to data weight.

| Data weight | Occupied survivors selected |
| --- | --- |
| 0 | None |
| 1 | The lost site's partner |
| 2 | Both sites of the intact pair |
| 3 | All three survivors |

Both values of the lost bit complete every choice into one of the twelve strings. Each value contributes a common amplitude of modulus $`1/\sqrt{12}`$ at all data weights with the required phases. Success is $`2/12=1/6`$ for every erasure. The [worked example](../learning/WORKED_EXAMPLE.md#four-calls-with-a-visible-layout) follows an explicit coherence through the filter.

## Exponents and the transition near half loss

For $`n\ge t+2`$, the support size lies between $`B`$ and $`(N+1)B`$, since each layer has at most $`B`$ strings. The two finite bounds are within a polynomial factor. Stirling's formula therefore gives the stated exponent for loss fractions at most one half on this side. For $`n\le t+1`$ use the exact product result. The expressions agree at half loss. The exponential penalty relative to an independent layout follows from strict increase of binary entropy up to one half.

If $`|n-t|=o(\sqrt N)`$, it suffices to consider the side $`n\ge t+2`$. The sum $`2A`$ counts all strings except at most $`g`$ central layers. Each missing layer contains at most $`O(2^N/\sqrt N)`$ strings by the central binomial estimate. Hence $`2A/2^N\to1`$. Dividing the upper bound by $`2^{-n}`$ gives at most $`2^N/(2A)`$, which tends to one. Fair product probes already give the matching lower bound. A strict finite advantage can therefore coexist with a vanishing relative gain.

[Finite checks](../verification/test_visible_layout.py) · [Science index](README.md) · [Related work](../references/RELATED_WORK.md)
