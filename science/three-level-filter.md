# Retrieving a late choice of two phases after loss

[Binary filter](gaussian-window.md) · [Optimality and crossover](https://github.com/GoGoKo699/Late-Choice-Phase-Gates/blob/main/science/quarter-loss.md) · [Eight-query check](../verification/test_three_level_filter.py)

Query the same diagonal qutrit gate $`\mathrm{diag}(z_0,z_1,z_2)`$ once on each of $`N`$ probes in parallel. Immediately trace out any $`t`$ positions. The receiver learns their locations, then a pair $`i,b`$ and receives $`k`$ data qubits. Success must apply $`\mathrm{diag}(z_i,z_b)^{\otimes k}`$ exactly, even on data entangled with a reference. There is no protected quantum register, intervening operation between the calls and loss or later query.

A single fixed pure probe suffices for each of the following limits. Let $`x`$ be a probability triple with at least two positive entries. Suppose $`t/N\to1/4`$ and $`k/\sqrt N\to\kappa>0`$. Put $`a=\kappa^2/24`$. For every erased set, pair and phase the success probability tends uniformly to

```math
S_a(x)=\frac13\sum_{i\lt b}
\mathrm{erfc}\!\left(\sqrt{a(1/x_i+1/x_b)}\right),
```

with zero contribution for a missing level. Here $`\mathrm{erfc}(v)=2\Phi(-\sqrt2 v)`$ for the standard normal distribution function $`\Phi`$. The [companion proof](https://github.com/GoGoKo699/Late-Choice-Phase-Gates/blob/main/science/quarter-loss.md) bounds every protocol and optimizes this expression. We explain how to attain it **using only the survivors**. Exactness holds at finite size. The Gaussian approximation enters only when evaluating the probability.

## Prepare a superposition of occupations

Write $`D(m)=(\sum_h m_h)!/\prod_h m_h!`$ for the number of words with occupation triple $`m`$. Set $`n=N-t`$ and $`L=\lfloor N^{2/3}\rfloor`$. For each distinct permutation $`w`$ of $`x`$ use two bands of nonnegative integer triples on its support, setting all absent coordinates to zero.

```math
\begin{aligned}
I_w&=\{m:\ \textstyle\sum_h m_h=N,\ \|m-Nw\|_\infty\le L\},\\
J_w&=\{j:\ \textstyle\sum_h j_h=n,\ \|j-nw\|_\infty\le 2L\}.
\end{aligned}
```

For large $`N`$, distinct centers are separated by order $`N`$ within each family. Let $`I,J`$ be the respective unions. Every total occupation in $`I`$ gets equal probability. Assign a full word $`v`$ with occupation $`m\in I`$ the amplitude

```math
\frac{\xi_v}{\sqrt{|I|D(m)}},\qquad \xi_v\in\{-1,1\}.
```

All remaining amplitudes vanish. The query layer supplies the phase $`z^m=\prod_h z_h^{m_h}`$. The signs are fixed in advance. No system stores a label for the chosen occupation or permutation.

## Separate every compatible lost word

Fix the position flags and $`j\in J`$. Form a real matrix $`A_j`$ with rows indexed by survivor words of occupation $`j`$. Its columns are **all** erased words $`u`$ of occupation $`q`$ satisfying $`j+q\in I`$. Keep separate columns for different words of the same occupation. Each entry is the sign of the interleaved full word divided by $`\sqrt{D(j)}`$. The flags specify the interleaving. The receiver can construct this whole matrix without knowing which word was lost.

Even a column for which $`j`$ and $`j+q`$ come from different centers must be included. To count such columns let $`H`$ denote Shannon entropy in nats. Concavity gives

```math
tH(q/t)\le NH((j+q)/N)-nH(j/n).
```

Both entropies on the right tend uniformly to $`H(x)`$ by continuity and permutation invariance. There are polynomially many triples $`q`$. Multinomial counting therefore gives a column count $`C_j`$ and row count satisfying

```math
C_j\le e^{tH(x)+o(N)},\qquad
D(j)=e^{nH(x)+o(N)}.
```

The exponent gap is positive even on a binary face. Draw independent fair signs temporarily. In each block all unscaled entries are independent because each full word occurs once. The [sign estimate](gaussian-window.md#simultaneous-sign-estimate) bounds the probability of a violation of $`\|A_j^{\mathsf T}A_j-I_{\rm col}\|\le1/N`$ by

```math
2\cdot 9^{C_j}\exp[-D(j)/(32N^2)].
```

Summing over at most $`2^N(N+1)^2`$ blocks gives a vanishing bound. Fix one successful assignment. With $`\gamma=1-1/N`$, use the direct sum over nonempty retained blocks of

```math
B_j=\sqrt{\gamma}\,(A_j^{\mathsf T}A_j)^{-1}A_j^{\mathsf T}.
```

Each block is a contraction because the smallest squared singular value of $`A_j`$ is at least $`\gamma`$. Reject outside these blocks. Embed the output in registers for $`j`$ and $`u`$, keeping $`j`$ coherent. The identity $`B_jA_j=\sqrt{\gamma}\,I_{\rm col}`$ is exact.

Expanding the partial trace as a sum over hidden words, the accepted component for word $`u`$ is now

```math
\sqrt{\frac{\gamma}{|I|}}\,|u\rangle
\sum_{\substack{j\in J\\j+q\in I}}
 z^{j+q}\sqrt{\frac{D(j)}{D(j+q)}}\,|j\rangle .
```

This is unnormalized. The receiver has extracted the word by a successful quantum operation. The original erasure flag supplied only positions.

## Apply the requested pair

Use $`d=e_b-e_i`$, where $`e_h`$ is a coordinate unit vector. Write $`\ell`$ for the number of ones in a data basis word. Coherently change $`j`$ to the start label $`m=j+q-\ell d`$. For fixed data and extracted word this is an injective shift. Retain a start only when, for one common $`w`$, every $`0\le r\le k`$ satisfies

```math
m+rd\in I_w,\qquad m+rd-q\in J_w .
```

For this start define $`c_r=D(m+rd-q)/D(m+rd)`$. Rotate a success flag with amplitude $`\sqrt{\min_r c_r/c_\ell}`$ and uncompute the data weight. The resulting phase splits into a common environment phase and the requested data phase

```math
z^{m+\ell d}=z^{m-ke_i}z_i^{k-\ell}z_b^\ell .
```

The first factor is common to every data basis word. All remaining amplitude factors agree as well. This proves the channel identity on arbitrary inputs with a reference.

Group the hidden words by $`q`$. The sampling law at total occupation $`m`$ is

```math
H_m(q)=\frac{D(q)D(m-q)}{D(m)}
      =\frac{\prod_h\binom{m_h}{q_h}}{\binom Nt},
```

with zero mass off its support. Since each $`q`$ has $`D(q)`$ words, the exact probability including both filters is

```math
P_{ib}=\frac{\gamma}{|I|}\!
\sum_{w}\ \sum_{m,q\ \mathrm{retained}}
\min_{0\le r\le k}H_{m+rd}(q).
```

Here $`q`$ ranges over occupation triples of size $`t`$. The formula is independent of the pattern and phases. The symmetry of the bands gives the same value for all requests.

## Eight queries and two erased positions

For a small instance use $`N=8`$, $`t=k=2`$ and $`\gamma=1/4`$. Use one input set of all 18 triples with entries from 1 through 5 summing to 8. Keep survivor triple $`(2,2,2)`$ and every permutation of $`(1,2,3)`$. Assign signs in lexicographic order over all eight-letter words, including inactive words, using Python's `Random(1)` and sign $`+1`$ for a draw from `random()` below one half, $`-1`$ otherwise.

For the first two positions erased and $`j=(3,1,2)`$, the normalized columns for 01 and 10 overlap by $`1/3`$. A transpose alone would confuse the words. The [exact rational check](../verification/test_three_level_filter.py) verifies the Gram lower bound and inverse response for all 28 patterns and seven retained triples.

For request $`(0,1)`$ the only full survivor window runs from $`(3,1,2)`$ through $`(2,2,2)`$ to $`(1,3,2)`$. The minimum masses per word, including $`1/|I|`$ and before multiplying by $`\gamma`$, are

| Lost words | Mass per word |
| --- | --- |
| 00, 11, 02, 20, 12, 21 | 1/168 |
| 01, 10 | 1/126 |
| 22 | 1/84 |

Summing and multiplying by one quarter gives **1/63** success for every pattern and pair. This checks the mechanism without asserting finite optimality.

## Evaluate the large bands

Fix a center $`w`$. A missing requested level prevents any complete window for $`k\ge1`$. Otherwise only a fraction $`O(k/L)`$ of input starts fail the input window test. Indeed a band on $`s`$ active levels has order $`L^{s-1}`$ lattice points and each boundary strip of width $`k`$ has order at most $`kL^{s-2}`$. For the survivor restriction, under $`H_m`$ every coordinate of $`q`$ has variance $`O(N)`$. With probability $`1-o(1)`$ uniformly in $`m`$ we have $`\|q-tm/N\|_\infty\le L/2`$. Then the window lies in $`J_w`$ since

```math
\|m+rd-q-nw\|_\infty
 \le (n/N)L+k+L/2\le 2L .
```

The omitted minimum is bounded by the first endpoint mass. For each fixed $`q`$ the moving binomials in $`H_{m+rd}(q)`$ are log-concave sequences in $`r`$, one reversed, with contiguous support. Their product has its minimum at an endpoint. Thus the remaining sum over $`q`$ is the overlap of two sampling laws.

Put $`M=m_i+m_b`$ and $`T=q_i+q_b`$. Both endpoints have the same law of $`T`$, with $`T/M\to\tau=1/4`$ in probability. Given $`T`$, the first endpoint samples $`T`$ objects from $`M`$ containing $`m_b`$ of level $`b`$. The other has $`m_b+k`$ of that level. The two means of $`q_b`$ differ by $`Tk/M`$. Both variances divided by $`N`$ tend to

```math
\sigma^2=\tau(1-\tau)\frac{w_i w_b}{w_i+w_b}.
```

For every sequence with $`T/M\to\tau`$, the [local normal estimate](gaussian-window.md#the-normal-approximation-used-here) applies with population $`M`$. In units of $`\sqrt N`$, the mean separation tends to $`\tau\kappa`$. Summing the smaller density on bounded intervals and controlling the tails by the variance gives the overlap

```math
2\Phi\!\left(-\frac{\tau\kappa}{2\sigma}\right)
=\mathrm{erfc}\!\left(\sqrt{a(1/w_i+1/w_b)}\right).
```

The convergence holds along every sequence of retained starts and typical sample sizes, so averaging over $`T`$ and the starts has the same limit. All bands have equal size. Averaging the distinct permutations of $`x`$ gives $`S_a(x)`$, since the requested pair visits each unordered pair equally often when permutations are counted with multiplicity.

## Randomness and resources

Balanced occupations give $`\mathrm{erfc}(\kappa/2)`$. With occupations $`(1/2,1/2,0)`$ the limit is $`\mathrm{erfc}(\kappa/\sqrt{6})/3`$. A simpler realization of the latter chooses a uniform hidden pair, runs the [binary protocol](gaussian-window.md) and rejects a mismatch. This needs a request independent of that random choice. The fixed pure construction uses the coherent union of all three bands and has no private preparation label to protect.

All $`N`$ queried qutrits are exposed. As in the [binary circuit account](implementation.md#cost-of-the-square-root-batch-filter), one may search for signs offline, prepare by conditional rotations, and dilate the contractions with fresh workspace after loss. Completing the success operator $`B`$ with $`(I-B^\dagger B)^{1/2}`$ supplies the failure branch. Exact known controls are assumed. The sign search can cost doubly exponential time and the known gates can cost exponential size.
