# The success curve for square-root batches

[Model](model.md) · [Charge-window lemma](proof.md#exact-retrieval-from-a-pure-program) · [Worked filter](../learning/WORKED_EXAMPLE.md#separating-two-hidden-strings)

At a fixed positive loss fraction the number of output gates can grow like the square root of the query count while retaining a nonzero probability of exact success. The uniform [failure-order theorem](proof.md) leaves the value of that probability undetermined. The missing quantity is the overlap between two sampling laws whose means differ by a fixed number of standard deviations.

## Theorem

Keep the original model with $`N`$ parallel calls, $`t`$ erased sites and $`k`$ delayed output gates. Suppose

```math
\frac{t}{N}\longrightarrow\tau\in(0,1/2),
\qquad
\frac{k}{\sqrt N}\longrightarrow\kappa\in(0,\infty).
```

Write $`\Phi`$ for the standard normal distribution function. The optimal worst-pattern, worst-phase success obeys

```math
\boxed{\displaystyle
\lim_{N\to\infty}(1-f^*_{N,t,k})
=2\Phi\!\left(-\kappa\sqrt{\frac{\tau}{1-\tau}}\right).}
```

For each sufficiently large size a **single fixed pure probe** attains this limit uniformly over the erased sets. The accepted channel is exact at each finite size, including on inputs entangled with a reference. Only its success probability has a limiting formula. All preparation signs may be public. The construction uses arbitrary known controls and may require exponential resources beyond the charged queries and exposed sites.

For example, at loss fraction one quarter and $`k/\sqrt N\to1`$, the limiting probability is about 0.564. The [full-batch exponent](growing-loss.md) concerns a different regime, with as many data gates as survivors.

## 1. A converse from the erased sample

Let $`M`$ be the total charge in a computational-basis draw from the original probe and $`Q`$ the charge on a uniformly sampled set of $`t`$ lost sites. Conditional on $`M=m`$, the probability of $`Q=q`$ is

```math
H_m(q)=\frac{\binom{m}{q}\binom{N-m}{t-q}}{\binom Nt}
=\frac{\binom tq\binom{N-t}{m-q}}{\binom Nm}.
```

Use zero outside the support. The mean and variance are

```math
\mu_m=\frac{tm}{N},
\qquad
v_m=t\frac{m}{N}\left(1-\frac mN\right)\frac{N-t}{N-1}.
```

Condition on a pure preparation component, the pattern and the full erased string. The [rank-one Choi argument](proof.md#what-the-erasures-reveal) applies to these hidden components because each contributes positively to the same exact accepted channel. For a continuous preparation label impose this first on a countable dense set of phases and then use continuity. The conditioning is for an upper bound on success. The decoder receives only the pattern and its allowed preparation information.

Conditional survivor charge is $`M-q`$. By [the translated-window bound](proof.md#failure-and-charge-concentration) the phase-averaged failure is at least the conditional mass of any $`k`$ successive integers in $`M`$. Choose a window containing all integers strictly within $`k/2`$ of $`Nq/t`$. There are at most $`k`$ such integers. Averaging over hidden components and patterns, and bounding the worst failure by the average, gives

```math
1-f^*_{N,t,k}
\le \max_{0\le m\le N}
\Pr_{H_m}\!\left(
 |Q-\mu_m|\ge\frac{tk}{2N}\right).
```

This bound is for $`t>0`$. Crucially it uses the whole central window, rather than an estimate based only on its variance.

### The normal approximation used here

If $`m/N\to x\in(0,1)`$ and $`t/N\to\tau\in(0,1)`$, put $`s_x^2=\tau(1-\tau)x(1-x)`$. Then $`(Q-\mu_m)/\sqrt N`$ tends to the centered normal law of variance $`s_x^2`$. We also need its local form. For each fixed $`R`$, uniformly on $`|q-\mu_m|\le R\sqrt N`$,

```math
\sqrt N H_m(q)=
g_{s_x}\!\left(\frac{q-\mu_m}{\sqrt N}\right)+o(1),
\qquad
g_s(y)=\frac{e^{-y^2/(2s^2)}}{s\sqrt{2\pi}}.
```

To see this, write $`a=t/N`$, $`u=q-am`$ and $`h(z)=-z\log z-(1-z)\log(1-z)`$. Apply Stirling's formula to the first binomial ratio. Its entropy exponent is

```math
\begin{aligned}
 &m h(a+u/m)+(N-m)h(a-u/(N-m))\\
 &\quad -N h(a)\\
 &=-\frac{u^2 N}{2a(1-a)m(N-m)}
     +O_R(N^{-1/2}).
\end{aligned}
```

The linear terms cancel and the third derivative stays bounded in the central interval. The prefactor is asymptotic to $`[2\pi a(1-a)m(N-m)/N]^{-1/2}`$. These estimates are uniform in compact interior ranges if one retains the current variance parameter before taking limits. Summation on compact intervals and the variance tail bound give the distributional statement.

Take a subsequence of maximizing charges with $`m/N\to x`$. If $`x=0`$ or $`1`$, the variance is $`o(N)`$, so the displayed tail probability tends to zero by Chebyshev. Otherwise the limit of the tail is

```math
2\Phi\!\left(-\frac{\tau\kappa}{2s_x}\right).
```

This is largest at $`x=1/2`$. Compactness now gives the required upper bound for every probe. This part of the proof also works at larger fixed loss fractions below one. The restriction below one half enters the construction.

## 2. A fixed probe that separates the lost strings

Write $`n=N-t`$ and $`L=\lfloor N^{2/3}\rfloor`$. Take equal total-charge probabilities $`w_m=1/|I|`$ on the integer band $`I=\{m:|m-N/2|\le L\}`$ and zero elsewhere. Assign every string $`z`$ of charge $`m`$ the real amplitude

```math
\xi_z\sqrt{w_m/\binom Nm},
\qquad \xi_z\in\{-1,+1\}.
```

Independent fair signs will prove existence. Once chosen, the same signs are used on every run. The normalization is exact for every choice.

Fix a loss pattern and survivor charge $`j`$ in the band $`J=\{j:|j-n/2|\le2L\}`$. For each erased string $`x`$ of weight $`q`$ with $`j+q\in I`$, form the vector of signs over all survivor strings of weight $`j`$, divided by $`\sqrt{d_j}`$, where $`d_j=\binom nj`$. Stack **all** these unit vectors as columns of $`A_j`$. The column ordering uses the actual erased strings, including distinct strings of the same weight. Only zero-amplitude columns are omitted.

For a given pattern and charge these are independent sign entries because every full string occurs in only one position. There are at most $`2^t`$ columns, whereas uniformly in the retained band Stirling gives $`d_j=2^{n-o(N)}`$. Since $`\tau\lt1/2`$, there is a fixed choice satisfying, for every pattern and retained charge with nonempty matrix,

```math
\|A_j^{\mathsf T}A_j-I_{\rm col}\|\le 1/N .
```

Here $`I_{\rm col}`$ is the identity in the column space of coordinates. The estimate is relative to the norm of **each** column. A small trace-norm error for an averaged state would not suffice.

### Simultaneous sign estimate

For a fixed real unit vector $`v`$, let $`X`$ be its inner product with one row of unscaled independent signs. Then $`\mathbb E X^2=1`$, $`\mathbb E X^4\le3`$ by expansion, and $`\mathbb E e^{s X}\le e^{s^2/2}`$ by the product of hyperbolic cosines. For $`0\le\lambda\le1/4`$, averaging over an independent standard normal $`G`$ gives

```math
\mathbb E e^{\lambda X^2}
 =\mathbb E e^{\sqrt{2\lambda}GX}
 \le (1-2\lambda)^{-1/2}.
```

For the negative exponential, Taylor's bound gives $`\mathbb E e^{-\lambda X^2}\le1-\lambda+3\lambda^2/2`$. After centering, both moment bounds are at most $`e^{2\lambda^2}`$, using the logarithmic power series for the positive sign. Apply the exponential bound to independent rows with $`\lambda=u/4`$. For $`0\lt u\le1`$ this gives

```math
\Pr\!\left(\big|\|A_j v\|^2-1\big|>u\right)
 \le 2 e^{-d_j u^2/8}.
```

A real sphere in $`D`$ coordinates has a one-quarter net of size at most $`9^D`$ by packing disjoint radius-one-eighth balls. The operator norm of a real symmetric matrix is at most twice the maximum absolute quadratic form on this net, by approximating an extremal unit eigenvector. The same norm applies over the complex numbers. Use $`u=1/(2N)`$ and sum the failure probabilities over at most $`(N+1)2^N`$ pattern-charge pairs. The bound is

```math
2(N+1)2^N\,
 9^{2^t}\exp\!\left[-\frac{\min_{j\in J}d_j}{32N^2}\right]
 \longrightarrow0 .
```

No independence across patterns is needed. This step uses the same relative Gram principle as [covariant recovery from adjacent sectors](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/8e461009759ff478ee8a844199c857bb4a66d876/science/random_construction.md). The charge band and simultaneous hidden-string flags serve a delayed batch here.

## 3. Convert almost orthogonal columns into an exact filter

Let $`\gamma=1-1/N`$. On survivor charge $`j`$ use the contraction

```math
B_j=\sqrt\gamma\,
 (A_j^{\mathsf T}A_j)^{-1}A_j^{\mathsf T}.
```

Its norm is at most one by the singular-value bound. Embed its output in a register indexed by the full erased strings, and keep the survivor charge **coherently** in a second register. The direct sum over retained charges is one success operator. Set it to zero outside the band and on empty blocks. Its exact identity $`B_j A_j=\sqrt\gamma I_{\rm col}`$ eliminates cross terms between strings. Using the transpose alone would generally leave residual terms.

On hidden string $`x`$ of weight $`q`$, the accepted unnormalized program becomes the flag $`x`$ times

```math
\sqrt\gamma\sum_{j\in J}
 e^{i(j+q)\phi}
 \sqrt{\frac{w_{j+q}\binom nj}{\binom N{j+q}}}
 \,|j\rangle .
```

Terms outside the input band are understood to vanish. This flag was extracted by filtering the survivors. No lost bit was supplied. The flag can select a [pure charge-window decoder](proof.md#exact-retrieval-from-a-pure-program). Summing its unnormalized successes over all strings of a given weight absorbs $`\binom tq`$ into $`H_m(q)`$. The resulting exact success, the same for each pattern and phase, is

```math
\frac{\gamma}{|I|}
\sum_{m:\,[m,m+k]\subset I}
\ \sum_{q:\,[m-q,m-q+k]\subset J}
\min_{0\le l\le k} H_{m+l}(q).
```

Every displayed interval denotes consecutive integers. This includes the probability of the first filter succeeding and both band rejections. For each flag and accepted shift the amplitude on data charge $`l`$ has a common scalar times $`e^{il\phi}`$. The scalar can depend on the flag and shift. Therefore the entire conditional gate is correct, including on a reference.

## 4. Evaluate the overlap

For fixed $`q`$ the sequence $`H_m(q)`$ is log-concave in $`m`$ with contiguous support. Indeed both binomial factors in its first expression are log-concave by their successive ratios, including reversal for the second factor. The minimum in the success formula is exactly the smaller of the endpoint values.

For every allowed start $`m`$ restrict first to $`|q-\mu_m|\le R\sqrt N`$ with fixed $`R`$. The entire survivor window lies in $`J`$ for all sufficiently large $`N`$ because

```math
|m-q-n/2|+k
 \le (n/N)L+R\sqrt N+k\le2L .
```

The discarded contribution at each start is at most $`v_m/(R^2 N)`$, by using just the first endpoint. The number of input starts is $`|I|-k`$, whose ratio to $`|I|`$ tends to one. Throughout those starts $`m/N\to1/2`$ uniformly. The endpoint means differ by $`tk/N`$. Applying the local normal estimate, summing on the compact interval, and then sending $`R`$ to infinity gives the limiting overlap with $`s=\sqrt{\tau(1-\tau)}/2`$,

```math
\begin{aligned}
 &\int_{\mathbb R}\min\{g_s(y),g_s(y-\tau\kappa)\}\,dy\\
 &\qquad =2\Phi\!\left(-\frac{\tau\kappa}{2s}\right).
\end{aligned}
```

The two densities cross at the midpoint. Since $`\gamma\to1`$, this is the upper bound from the erased sample. A fixed probe reaches it without revealing a random layout.

## What changes relative to product probes?

For a product preparation, condition on any classical label to get a product of pure probes. After any fixed pattern the survivor charge is a sum of independent Bernoulli variables with variance at most $`n/4`$. Center a failure window at its mean. Along any sequence with variance $`o(N)`$, Chebyshev forces success to zero. Otherwise pass to a subsequence with variance divided by $`N`$ tending to a positive limit. The bounded summands satisfy the Lindeberg condition, and the normal tail is largest at variance $`n/4`$. The same subsequence argument bounds the supremum over components, hence also mixtures. Fair independent probes attain the bound by symmetric unimodality and the binomial central limit theorem. Their limiting success is

```math
2\Phi\!\left(-\frac{\kappa}{\sqrt{1-\tau}}\right).
```

This is strictly lower for every stated pair of positive parameters. Both designs had the same order of failure in this regime. The curve resolves a finite advantage in exact success. The [resource account](implementation.md#cost-of-the-square-root-batch-filter) explains the extra control cost of the fixed sign probe. The case of loss fraction at least one half remains outside the achievability argument.
