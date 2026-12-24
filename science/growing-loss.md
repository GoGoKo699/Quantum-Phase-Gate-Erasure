# How much success remains when the loss count grows?

After $`t`$ flagged losses among $`N`$ parallel phase queries, request $`n=N-t\ge1`$ exact gates on a register supplied after loss. Write $`p^\star`$ for the best worst-pattern, worst-phase success in the [operational model](model.md). A failure bound of order one allows both polynomially and exponentially rare success. The difference matters for a full batch.

The useful event is that the lost probes contain about as many ones as zeros. A few queried qubits label the terms of a superposition so the receiver can select that event **without seeing the lost bits**. These labels can themselves be erased. Every such erasure counts as a failed attempt.

## Results

Put $`h=\lfloor t/2\rfloor`$, $`u=\lceil t/2\rceil`$ and define the endpoint ratios for $`0\le q\le t`$ by

```math
r_q=\frac{\binom tq}{\binom Nq}
    =\frac{\binom{N-q}n}{\binom Nn}.
```

- **Two losses.** $`p^\star\sim 1/(N\ln N)`$. A second loss leaves even the [one-loss leading constant](maximal-batch.md) unchanged.
- **Three or more losses.** Put $`a=\lceil\log_2(n+1)\rceil`$ and $`L=\binom na/\binom{N-u}a`$. The finite bounds are

```math
L r_u/32\le p^\star\le 2 r_u .
```

- **Nearly all probes lost.** For any $`t`$, fair product probes give the lower bound in

```math
1\le 2^n p^\star\le e^{n(n+1)/N}.
```

For $`t\ge3`$ the middle estimate gives a constant-factor answer throughout $`t=O(N/\ln N)`$. At any fixed positive loss fraction below one it gives the exact exponential rate. With $`n=o(\sqrt N)`$ survivors the product strategy is optimal up to a factor tending to one. [Consequences and limits](#consequences-and-limits) gives the details. The [circuit](implementation.md#use-queried-qubits-as-labels) uses $`O(N^2)`$ known gates uniformly in $`t\ge2`$, using fair probes for a single survivor.

## A converse from the two extreme data weights

Expand the erased probes in the computational basis. For each hidden string the accepted Choi operator has to lie on the target ray. After dropping the phase of the erased string, the scalar multiplying the target Kraus operator is constant in the unknown angle. The data weights zero and $`n`$ force its Fourier support into the intersection of $`[0,n]`$ and $`[-n,0]`$. Thus the success for that string cannot exceed either extreme survivor population. See the [hidden-string argument](fixed-loss.md#the-information-in-the-lost-string).

Average over ordered loss positions to bound the worst pattern. Moving the minimum of the two masses outside the average only increases the bound. For any input with total weight probabilities $`w_m`$, the event of zero survivor ones and $`q`$ erased ones has average mass $`w_q r_q`$. All $`q`$ ones must be in the erased set. Counting zeros at the opposite endpoint gives

```math
p\le\sum_{q=0}^t
\min\{w_q r_q,w_{n+q}r_{t-q}\}.
```

This counts all strings of weight $`q`$. The same inequality holds for mixtures with their classical preparation labels, by averaging before the minimum. For $`q\ge u`$ use the first term and for $`q\lt u`$ the second. Since $`r_q`$ decreases, each partial sum is at most $`r_u`$.

Alternatively bound each minimum by the geometric mean. The successive ratios $`r_{q+1}/r_q=(t-q)/(N-q)`$ decrease, so $`r_qr_{t-q}\le r_h r_u`$. Cauchy–Schwarz bounds the sum of $`\sqrt{w_q w_{n+q}}`$ by one. Hence

```math
p^\star\le\sqrt{r_h r_u}\le r_h
\le \left(\frac{N-h}{N}\right)^n .
```

The last inequality follows by sampling $`n`$ survivors without replacement, avoiding $`h`$ specified sites. Since $`2(N-h)\le N+n+1`$, this proves the claimed product comparison with the [fair-probe lower bound](fixed-loss.md#compare-a-finite-register-with-product-probes).

## A label carried by the queried probes

Choose a uniformly random subset of $`a`$ sites to carry binary labels. The remaining $`B=N-a`$ sites hold Dicke states. For a fixed erased set the probability that every label site survives is

```math
P_A=\frac{\binom na}{\binom Na}.
```

Reject otherwise. On a usable layout $`b=n-a`$ Dicke sites survive. For every data weight $`\ell=0,\ldots,n`$ choose an $`a`$-bit label $`x_\ell`$ and put $`k_\ell=\ell-|x_\ell|`$, where the bars denote Hamming weight. Require $`0\le k_\ell\le b`$. Distinct labels always suffice. A repeated label is also valid if any two indices carrying it differ by more than $`u`$.

Let $`|D_j^B\rangle`$ be the normalized uniform superposition of weight-$`j`$ strings on $`B`$ sites. Set

```math
R_k=\frac{\binom B{h+k}}{\binom bk},
\qquad Z=\sum_{\ell=0}^n R_{k_\ell}.
```

Prepare this joint state before the unknown calls.

```math
\sum_{\ell=0}^n
\sqrt{R_{k_\ell}/Z}\,
|x_\ell\rangle |D_{h+k_\ell}^B\rangle
```

The terms are orthogonal because their total charges are $`h+\ell`$. On a usable layout, coherently controlled by the data weight $`\ell`$, contract the surviving probes with

```math
\langle x_\ell|\,\langle D_{k_\ell}^b|.
```

The data subspaces are orthogonal and each row has norm one, so their controlled sum is a contraction. It leaves a common success flag and no record of $`\ell`$.

To see why the label matters, fix a hidden string of weight $`q`$. An initial term indexed by $`s`$ can contribute only when $`x_s=x_\ell`$ and its surviving weight is $`\ell`$, forcing $`q=h+s-\ell`$. Feasible $`q`$ requires $`-h\le s-\ell\le u`$. The label condition therefore forces $`s=\ell`$ and $`q=h`$. For any one of those lost strings the Dicke amplitude cancels the preparation weight exactly.

```math
\sqrt{R_k/Z}\,
\left[\frac{\binom bk}{\binom B{h+k}}\right]^{1/2}
=\frac1{\sqrt Z}.
```

At every data weight the phase is $`e^{i(h+\ell)\phi}`$. The remaining factor $`e^{ih\phi}`$ is global, so each accepted hidden string implements the correct joint gate even with a reference. Summing the probabilities of all such strings and including unusable layouts gives

```math
p_{\mathrm{label}}=P_A\,\frac{\binom th}{Z}.
```

## Two losses with two label qubits

For $`t=2`$ and $`n\ge2`$ take $`a=2`$. Use $`00`$ at weight zero and $`11`$ at weight $`n`$. Alternate $`01`$ and $`10`$ on the interior. Equal labels are separated by at least two, as required for $`h=u=1`$. The $`k_\ell`$ list contains $`0,\ldots,b`$ once each, plus one extra copy of each endpoint, counting both extras when $`b=0`$.

Here $`B=N-2`$ and $`b=B-2`$. Partial fractions give

```math
R_k=\frac{B(B-1)}{(k+1)(B-k-1)}.
```

```math
Z=2(B-1)H_{B-1}+2B ,
```

where $`H_j=\sum_{i=1}^j1/i`$. The success is $`2P_A/Z`$, with $`P_A\to1`$. The [two-loss converse](fixed-loss.md#the-information-in-the-lost-string) gives

```math
p^\star\le\frac{2}{\binom N2}
+\frac{1}{(N-1)H_{N-1}} .
```

The bounds have the same leading constant. At sixteen calls this circuit succeeds with probability $`21021/1534073`$, including failures from the layout. See the [worked calculation](../learning/WORKED_EXAMPLE.md#two-label-qubits).

## A uniform normalization bound

For $`t\ge3`$ choose $`a=\lceil\log_2(n+1)\rceil`$. Take $`n+1`$ different labels including every weight from zero to $`a`$ and sort by increasing weight, breaking ties arbitrarily. For $`n\ge32`$ include **all** labels of weights one and $`a-1`$. This needs at most $`3a-1`$ specified labels, which fit since $`a\ge6`$ and $`n+1\ge2^{a-1}+1`$. Fill remaining slots with any unused labels. The sequence $`k_\ell`$ runs from zero to $`b`$ in steps of zero or one. There are exactly $`a`$ repeats, one at each rise in label weight.

The largest summand is $`R_b=\binom Bu`$. In fact for $`0\le k\le b/2`$, reflection gives $`R_k\le R_{b-k}`$ because $`\binom B{u+k}\ge\binom B{h+k}`$ in that range. Also

```math
\frac{R_{b-k}}{R_b}
=\prod_{i=1}^k
\frac{i}{u+i}\frac{b+h-i+1}{b-i+1}.
```

Replacing $`h`$ by $`u`$ increases or preserves this product. Then each factor decreases or stays fixed as $`u`$ grows, since $`i\le b-i+1`$. Setting $`u=2`$ gives

```math
\frac{R_{b-k}}{R_b}\le
\frac{2C_k}{(k+1)(k+2)} .
```

Here $`C_k=\binom{b+2}2/\binom{b-k+2}2\le4`$ because each factor in the ratio is at most two. Consequently one copy of each $`k`$ costs at most $`16R_b`$ by summing both halves. When $`n\ge32`$ two repeats are at the endpoints. All others are at least $`a-1`$ steps from both endpoints because the complete weight-one and weight-$`a-1`$ groups each contain $`a`$ labels. Their combined cost is at most $`8(a-2)R_b/[a(a+1)]`$. For smaller $`n`$, simply use $`Z\le(n+1)R_b`$. Thus $`Z\le32R_b`$ for every size.

Since $`\binom th=\binom tu`$, the resulting probability is at least $`Lr_u/32`$. The cancellation uses

```math
P_A\frac{\binom Nu}{\binom{N-a}u}
=\frac{\binom na}{\binom{N-u}a}=L.
```

## Consequences and limits

Write $`D=\ln(1/r_u)`$, with natural logarithms. For $`t\ge3`$ the exact finite bounds imply

```math
D-\ln2\le-\ln p^\star
\le D+\ln(32/L).
```

- **Sparse loss.** For $`n\ge a`$, $`\ln(1/L)\le ah/(n-a+1)`$ by bounding each log factor by its argument minus one. Thus $`p^\star=\Theta(r_u)`$ if $`t=O(N/\ln N)`$, with constants depending only on the cap in this condition. For any $`3\le t=o(N)`$, the bounds $`\binom Nu\ge(N/u)^u`$, $`\binom Nu\le(eN/u)^u`$ and $`\binom tu\le2^t`$ give $`-\ln p^\star=u\ln(N/t)+O(t)`$.
- **Fixed fraction.** More generally $`\ln(1/L)\le a\ln N`$. For $`t/N\to\tau\in(0,1)`$, Stirling's formula gives the following rate in nats per query, where $`H(x)=-x\ln x-(1-x)\ln(1-x)`$.

```math
\lim\frac{-\ln p^\star}{N}
=H(\tau/2)-\tau\ln2.
```

This is strictly below the product exponent $`(1-\tau)\ln2`$ since $`H(\tau/2)\lt\ln2`$. The gain is exponential even though both probabilities vanish.

- **Few survivors.** The geometric-mean converse gives $`-\ln p^\star=n\ln2+O(n(n+1)/N)`$. For $`n=o(N)`$ fair probes attain the leading exponent. For $`n=o(\sqrt N)`$ even the success ratio tends to one.

The optimum prefactor for fixed $`t\ge3`$ and the subexponential correction at a fixed positive loss fraction remain unresolved. The layout guarantee applies to each fixed erased set independent of the random label placement. A selector that sees this layout first could erase a label with certainty. The [visible-layout theorem](visible-layout.md) optimizes over **all** probes under that timing and gives a fixed construction for every pattern.
