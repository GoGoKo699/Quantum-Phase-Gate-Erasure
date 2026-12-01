# Exact retrieval at the maximal batch size

One flagged erasure leaves $`n=N-1`$ probes. Consider the largest feasible request of $`n`$ exact phase gates on data supplied after the erasure. In the [operational model](model.md), write $`p_N^\star=1-f^\star_{N,1,N-1}`$. Then

```math
\lim_{N\to\infty} (N\ln N)p_N^\star=1.
```

With product probes, even a collective decoder with shared classical randomness has optimal success $`2^{-n}`$. The protocol below uses a weighted Dicke superposition and controlled-Z gates. It works for every erased position and needs only the position flag, with no protected quantum register. Exactness covers the entire batch and its correlations with a reference. The [near-maximal theorem](near-maximal-batch.md) gives the optimal success when the batch leaves $`s=o(N)`$ survivors in excess of the requested gates.

## What an exact decoder must preserve

Fix the erased position and a pure probe. Write $`v_{b,\ell}`$ for the unnormalized surviving vector at weight $`\ell`$, indexed by the erased bit $`b=0,1`$. The partial trace gives a sum over the two surviving phase orbits $`\sum_{\ell=0}^n e^{i\ell\phi}v_{b,\ell}`$. The lost phase $`e^{ib\phi}`$ is global in its summand and drops out. Define $`V_\ell=(v_{0,\ell},v_{1,\ell})`$ and $`G_\ell=V_\ell^\dagger V_\ell`$.

Let $`A_{a,b}(\phi)`$ denote the data operator induced by success Kraus operator $`K_a`$ and hidden branch $`b`$. Positivity and the rank-one accepted Choi operator imply $`A_{a,b}(\phi)=h_{a,b}(\phi)U_\phi^{\otimes n}`$. The matrix element on the all-zero data string puts the Fourier support of $`h_{a,b}`$ in $`[0,n]`$. The all-ones string puts it in $`[-n,0]`$. Thus each scalar $`h_{a,b}`$ is constant. For any data basis string of weight $`\ell`$, matching its coefficient at order $`\ell`$ gives the same success amplitudes $`B=(h_{a,b})_{a,b}`$ from the two hidden branch labels to the Kraus labels. Applying trace nonincrease to arbitrary linear combinations of $`v_{b,\ell}`$, with this data string fixed, gives $`B^\dagger B\preceq G_\ell`$.

Conversely take $`M=B^\dagger B`$ with $`0\preceq M\preceq G_\ell`$ for every $`\ell`$. For each charge the rule $`F_\ell V_\ell=B`$ gives a well-defined contraction on the span of the two surviving vectors, since $`\|Bz\|^2\le\|V_\ell z\|^2`$ for every $`z`$. Extend $`F_\ell`$ by zero. With $`P_\ell`$ the data weight projector, $`\sum_\ell F_\ell\otimes P_\ell`$ is a contraction because the data weights are orthogonal. Its output consists of the data and one success environment. Discarding that environment gives the exact channel times $`\mathrm{tr} M`$, since the environment amplitude for each hidden branch is the same at every data weight. This proves the fixed-probe, fixed-erasure formula

```math
p^\star(\text{probe},\text{erasure})=
\max\{\mathrm{tr}M:0\preceq M\preceq G_\ell,\ 0\le\ell\le n\}.
```

The extreme survivor weights have one-dimensional spaces. If either extreme $`G_0,G_n`$ is zero or their support rays differ, success is zero. Otherwise let $`\mu`$ be a unit vector on their common ray. If every $`G_\ell`$ supports $`\mu`$, the optimum is $`\min_\ell(\mu^\dagger G_\ell^+\mu)^{-1}`$, where $`G_\ell^+`$ is its pseudoinverse. If any $`G_\ell`$ lacks that ray, the optimum is zero. This follows by restricting $`M`$ to $`p|\mu\rangle\langle\mu|`$ and conjugating the inequality by the inverse square root on each Gram matrix's support.

## Upper bound from the hidden branches

For a pure probe the formula bounds success at a site by $`\sum_b\min_\ell\|v_{b,\ell}\|^2`$. It would be the bound even if a receiver were given the erased bit. Averaging over sites bounds worst-site success. The resulting function of the computational-basis probabilities is concave, as each minimum is over linear functions. It is invariant under permutations and simultaneous bit complementation. Averaging the probabilities over these operations can only increase this bound.

After the average, let $`w_m=w_{N-m}`$ be the mass of total weight $`m`$, shared uniformly by strings of that weight. The two branch weights at survivor charge $`\ell`$ are $`(N-\ell)w_\ell/N`$ and $`(\ell+1)w_{\ell+1}/N`$. By symmetry their minima are equal, say $`q`$. Every admissible profile then has $`w_0=w_N\ge q`$ and $`w_m\ge qN/\min(m,N-m)`$ for $`1\le m\lt N`$. Normalization gives

```math
p_N^\star \le \frac{2}{Z_N},
\qquad
Z_N=2+N\sum_{m=1}^{N-1}\frac{1}{\min(m,N-m)}
    =2N\ln N+O(N).
```

For a mixed probe the accepted Choi map is a positive mixture of the maps for its pure components. Each component must satisfy exactness on the same ray. The bound holds for the site-average success of each component, so it also holds for the worst-site success of their mixture. The same argument allows a known, phase-independent classical preparation label.

## A probe that attains the leading constant

For $`N\ge4`$, use a circulant graph on the probes. Connect each vertex to its $`D/2`$ closest cyclic neighbors in each direction, with $`D=2\lfloor N/4\rfloor`$. Prepare $`\sum_m\sqrt{w_m}|D_m^N\rangle`$, where $`|D_m^N\rangle`$ is the uniform normalized superposition of strings of weight $`m`$, and

```math
w_m=\frac{u_m}{Z'_N},\qquad
u_m=\frac{N^2}{m(N-m)}\quad(1\le m\lt N),\qquad
u_0=u_N=\frac{N}{N-1}.
```

The normalizing sum uses the harmonic number $`H_j=\sum_{r=1}^j1/r`$.

```math
Z'_N=2NH_{N-1}+\frac{2N}{N-1}.
```

Apply one controlled-Z per edge, then query each probe once in parallel. The flag identifies all edges whose endpoints both survive. Undo those controlled-Z gates. Within survivor charge $`\ell`$, the normalized conditional vectors are the survivor Dicke state and that same state with a Z on each neighbor of the erased vertex. The relative sign at the top charge is $`+1`$ because $`D`$ is even. Also $`u_0=u_1/N=u_{N-1}/N=u_N`$, so the two branch vectors agree at each extreme. In particular $`G_0=G_n=(u_0/Z'_N)J_2`$, where $`J_2`$ is the two-by-two all-ones matrix.

For $`1\le\ell\lt n`$, the diagonal entries of $`G_\ell`$ are

```math
\alpha_\ell=\frac{N}{Z'_N\ell},
\qquad
\beta_\ell=\frac{N}{Z'_N(n-\ell)}.
```

The normalized overlap is the mean sign $`(-1)^j`$ for $`j`$ occupied neighbors among a uniform survivor string of weight $`\ell`$. Its formula is

```math
c_\ell=\frac{[z^\ell](1-z)^D(1+z)^{n-D}}{\binom n\ell}.
```

Set $`\rho_N=\max_{1\le\ell\lt n}|c_\ell|`$. To bound it, put $`a=\lfloor N/2\rfloor`$.

- For $`N=2a`$ the numerator polynomial is $`(1-z^2)^{a-1}(1\pm z)`$. At degrees $`2r,2r+1`$ the numerator magnitude is $`\binom{a-1}r`$. One term of Vandermonde's sum bounds the denominator below by this numerator times $`\binom ar`$ or $`\binom a{r+1}`$, respectively. The additional factor is at least $`a`$ in the interior.
- For $`N=2a+1`$ the polynomial is $`(1-z^2)^a`$ or $`(1-z^2)^{a-1}(1+z)^2`$. The even coefficient magnitude at $`2r`$ is at most $`\binom ar`$, while the denominator is at least $`\binom ar^2`$. Odd coefficients vanish in the first case. In the second case they have magnitude $`2\binom{a-1}r`$ at $`2r+1`$, while one term of the denominator is $`\binom{a-1}r\binom{a+1}{r+1}`$.

It follows that $`\rho_N=O(N^{-1})`$ and is strictly less than one. Put $`b_N=(1-\rho_N)/Z'_N`$. Then $`M=b_NJ_2`$ is feasible. At the extremes this follows from $`u_0\ge1`$. In the interior $`G_\ell\succeq (1-\rho_N)\mathrm{diag}(\alpha_\ell,\beta_\ell)`$. The diagonal matrix dominates $`b_NJ_2`$ because $`\alpha_\ell^{-1}+\beta_\ell^{-1}=Z'_Nn/N`$. A single contraction row giving both hidden vectors amplitude $`\sqrt{b_N}`$ therefore realizes one success operation. It has success $`2b_N`$ for every flag and phase. Together the two bounds give

```math
\frac{2(1-\rho_N)}{Z'_N}\le p_N^\star\le\frac{2}{Z_N}.
```

Since $`Z'_N=2N\ln N+O(N)`$, this proves the stated leading constant. The [circuit and resource account](implementation.md#retrieve-the-maximal-batch-after-one-erasure) shows how to use the row without reading the erased bit or the data weight.

## Product probes

For any pure product probe, the survivor charge law sums independent Bernoulli variables with parameters $`p_j`$. The maximal batch has just one full [charge window](proof.md#exact-retrieval-from-a-pure-program). Its minimum mass is at most the geometric mean of its extreme masses, $`\prod_j\sqrt{p_j(1-p_j)}\le2^{-n}`$. Fair product probes attain the bound at every flag, since their binomial weights are all at least $`2^{-n}`$. Mixing product probes cannot increase the bound, even when the receiver knows the mixture component. For $`N=2,3`$, fair product probes also attain the unrestricted bound $`2/Z_N`$.
