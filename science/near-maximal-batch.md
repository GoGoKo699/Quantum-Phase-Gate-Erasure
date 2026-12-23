# Exact retrieval close to the maximal batch

One flagged erasure leaves $`n=N-1`$ probes. Let $`s=n-k`$ be the number of surviving probes in excess of the requested $`k`$ delayed gate uses. Write $`p^*_{N,1,k}=1-f^*_{N,1,k}`$ for the best worst-case success probability in the [operational model](model.md). Along every sequence of nonnegative integers $`s=o(N)`$,

```math
p^*_{N,1,N-1-s}
 \sim \frac{s+1}{N\ln[N/(s+1)]}.
```

Product probes, even with a joint decoder and a known classical preparation label, have $`\ln p^*_{\mathrm{prod}}/N\to-\ln 2`$ in the same regime. Both comparisons charge all $`N`$ calls. The graph construction needs only the erased position and no protected program register. It applies the exact channel to the whole batch on success, including data entangled with a reference.

At $`s=0`$ the formula reduces to the [full-width law](maximal-batch.md). The [general failure bound](proof.md#main-result) is of order one in this regime and gives no matched success scale. For example, with $`s=\lfloor N/\ln N\rfloor`$, the optimal success is asymptotic to $`1/(\ln N\,\ln\ln N)`$. Applying the full-width probe and filter at all $`s+1`$ shifts gives a guaranteed success of order $`1/(\ln N)^2`$. Truncating the probe's charge profile and giving up a small fraction of those shifts improves that guarantee.

## An exact matrix optimization for a fixed probe

For a fixed pure probe and erasure position, let $`v_{b,\ell}`$ be the unnormalized surviving vector at charge $`\ell`$ from erased bit $`b=0,1`$. Let $`V_\ell=(v_{0,\ell},v_{1,\ell})`$ and $`G_\ell=V_\ell^\dagger V_\ell`$. The smallest and largest data charges constrain the program shift $`j`$ to $`0,\ldots,s`$. Define

```math
P_j=\max\left\{\mathrm{tr}\,M_j:
  M_j\succeq0,\quad M_j\preceq G_\ell
  \text{ for every }\ell=j,\ldots,j+k\right\}.
```

The exact worst-phase success for that probe and position is $`\sum_{j=0}^s P_j`$.

**Upper bound.** A success Kraus operator $`K_a`$ together with erased bit $`b`$ induces a data operator $`A_{a,b}(\phi)`$. The accepted Choi matrix is a positive sum of their outer products and has support on the target unitary line. Each operator therefore has the form $`h_{a,b}(\phi)U_\phi^{\otimes k}`$. For a data basis string of weight $`r`$, the diagonal matrix element has phase $`e^{ir\phi}h_{a,b}(\phi)`$ and Fourier support within $`[0,n]`$. Taking $`r=0`$ and $`r=k`$ shows that all $`h_{a,b}`$ have Fourier support in $`[0,s]`$.

Collect the coefficients of $`e^{ij\phi}`$ in a matrix $`B_j`$ with row $`a`$ and column $`b`$. Fix a data basis string $`d`$ of weight $`r=\ell-j`$. For any $`z\in\mathbf C^2`$, the squared diagonal-output amplitudes of the Kraus operators on $`V_\ell z\otimes|d\rangle`$ sum to $`\|B_j z\|^2`$. Trace nonincrease gives $`\|B_j z\|^2\le\|V_\ell z\|^2`$. Hence $`M_j=B_j^\dagger B_j\preceq G_\ell`$ on the entire window. Parseval bounds the average over phase by $`\sum_j P_j`$, and the worst phase cannot give a larger value.

**Attainment.** For each feasible $`M_j=B_j^\dagger B_j`$, choose a contraction $`F_{\ell,j}`$ with $`F_{\ell,j}V_\ell=B_j`$. One choice is $`B_jG_\ell^+V_\ell^\dagger`$, where $`G_\ell^+`$ is the pseudoinverse. The Gram inequality shows that the map from $`V_\ell z`$ to $`B_j z`$ is well defined and contractive on its span, and the formula extends it by zero.

On data of charge $`r`$, use $`F_{j+r,j}`$ in program charge $`j+r`$ and put $`j`$ in an orthogonal output label. At fixed data charge, distinct shifts have orthogonal input charge sectors and orthogonal output labels. Different data charges also remain orthogonal because the instrument leaves them in their original data subspaces. The accepted operator is thus a contraction, so a failure branch completes the instrument. For each shift the environment amplitude from hidden bit $`b`$ is $`e^{ij\phi}B_j|b\rangle`$ at every data charge, apart from the intended data phase $`e^{ir\phi}`$. Tracing the success environment gives a phase-independent probability $`\sum_j\mathrm{tr}\, M_j`$ multiplying the entire target channel.

Rank-one Choi exactness also passes to any phase-independent mixture of pure preparations. A converse that bounds the average over sites and phases for each pure component therefore also bounds the worst-case success of a mixed probe, including one with an available classical preparation label.

## Upper bound from the charges shared by every shift

Give the receiver the erased bit for a converse. Each branch becomes a pure phase program and its worst-phase bound is the sum of the window minima of its unnormalized charge probabilities. Equivalently, the same sum bounds its average over phase by the [Fourier argument](proof.md#exact-retrieval-from-a-pure-program). Averaging over erased positions bounds the worst position. The resulting bound is a concave function of the original computational-basis probabilities, because a minimum of linear functions is concave. It is unchanged by permutations or simultaneous bit complementation. Averaging the probabilities over those symmetries can only increase the bound.

Let $`w_m=w_{N-m}`$ denote the resulting mass at total charge $`m`$, shared uniformly among strings of that charge. The two unnormalized branches at survivor charge $`\ell`$ now have masses

```math
\alpha_\ell=\frac{N-\ell}{N}w_\ell,\qquad
\beta_\ell=\frac{\ell+1}{N}w_{\ell+1}.
```

For all sufficiently large $`N`$ along $`s=o(N)`$, every window $`[j,j+k]`$ contains $`[s,k]`$. The minima of $`\alpha_\ell`$ and $`\beta_\ell`$ over that common interval coincide at a value $`q`$, since $`\alpha_\ell=\beta_{n-\ell}`$. Each shift contributes at most $`2q`$. For $`s+1\le m\le N-s-1`$, the constraints $`\alpha_m\ge q`$ and $`\beta_{m-1}\ge q`$ give $`w_m\ge Nq/\min(m,N-m)`$. Thus normalization implies

```math
p^*_{N,1,k}
 \le \frac{2(s+1)}
 {N\displaystyle\sum_{m=s+1}^{N-s-1}\frac{1}{\min(m,N-m)}}.
```

If $`A=\ln[N/(s+1)]`$, the denominator is $`2N[A+O(1)]`$ by the harmonic sum.

## A graph probe with truncated charge weights

Use the [even circulant controlled-Z graph](maximal-batch.md#a-probe-that-attains-the-leading-constant) of degree $`D=2\lfloor N/4\rfloor`$. Prepare a coherent weighted Dicke superposition and apply those gates before querying the phase. After the erasure, undo every controlled-Z between surviving probes. At interior survivor charge $`\ell`$, the two normalized branch directions are the survivor Dicke vector and its image under a $`Z`$ on each neighbor of the erased probe. Their overlap is

```math
c_\ell=
\frac{[z^\ell](1-z)^D(1+z)^{n-D}}{\binom n\ell},
\qquad
\rho_N=\max_{1\le\ell\lt n}|c_\ell|=O(1/N).
```

The overlap bound is proved for this graph in the [full-width construction](maximal-batch.md#a-probe-that-attains-the-leading-constant). It depends on the normalized directions, so changing the charge weights leaves it intact wherever both branch masses are positive.

Set $`L=\lfloor s/[2(1+A)]\rfloor`$. If $`L\ge1`$, use charge weights

```math
w_m=
\begin{cases}
\displaystyle\frac{N^2}{Z_L m(N-m)}, & L\le m\le N-L,\\
0, & \text{otherwise},
\end{cases}
\qquad
Z_L=2N(H_{N-L}-H_{L-1}),\qquad
H_u=\sum_{a=1}^u \frac{1}{a}.
```

Retain the shifts $`L\le j\le s-L`$. All charges in their windows lie in $`[L,n-L]`$. Their Gram diagonals are $`\alpha_\ell=N/(Z_L\ell)`$ and $`\beta_\ell=N/[Z_L(n-\ell)]`$. The normalized Gram matrix has diagonals one and off-diagonal $`c_\ell`$, so its smallest eigenvalue is at least $`1-\rho_N`$. Both unnormalized diagonals are at least $`1/Z_L`$. Consequently each retained shift admits $`M_j=(1-\rho_N)I_2/Z_L`$, with zero chosen at the other shifts.

When $`L=0`$, use the full-width probe, whose normalization is $`Z'_N=2NH_{N-1}+2N/(N-1)`$. Its feasible matrix $`(1-\rho_N)J_2/Z'_N`$, where $`J_2`$ has all entries equal to one, fits every charge, and therefore every shift. In either case the position flag identifies the graph correction, and every site has the same overlap and weights. The construction gives

```math
p^*_{N,1,k}\ge
\frac{2(s-2L+1)(1-\rho_N)}{Z},
\qquad
Z=\begin{cases}Z_L,&L\ge1,\\ Z'_N,&L=0.\end{cases}
```

When $`L\ge1`$, the retained fraction is $`(s-2L+1)/(s+1)=1-O(1/A)`$. Also $`(s+1)/L=O(1+A)`$, including when the floor sets $`L=1`$, so $`Z_L=2N[A+O(\ln A)]`$. When $`L=0`$, $`s\lt 2(1+A)`$ gives $`\ln N=A+O(\ln A)`$ and the same normalization estimate for $`Z'_N`$. Combining the graph probability and the converse gives the leading constant, with relative error $`O(\ln A/A)`$ as $`A\to\infty`$. The [circuit account](implementation.md#retrieve-a-near-maximal-batch) describes how to retain the shift without recording the data charge.

## Product probes retain an exponential penalty

For a pure product preparation, at each erased position the survivor is a pure product phase program on $`n`$ sites. Let $`w_\ell`$ be its charge distribution. Shift $`j`$ contributes at most $`\sqrt{w_jw_{j+k}}`$ by the pure-program formula. A weight-$`j`$ string and a weight-$`j+k`$ string differ in at least $`k`$ positions. If the probability of bit one at site $`i`$ is $`u_i`$, each differing site contributes $`\sqrt{u_i(1-u_i)}\le1/2`$ to the square root of the product of their probabilities. All other factors are at most one. Summing the products of string probabilities gives

```math
\sqrt{w_jw_{j+k}}
 \le 2^{-k}\left[\binom nj\binom n{s-j}\right]^{1/2}.
```

The arithmetic-geometric mean inequality then gives $`p^*_{\mathrm{prod}}\le 2^{-k}\sum_{j=0}^s\binom nj`$. Its logarithm is at most $`-N\ln 2+o(N)`$ for $`s=o(N)`$. The fair product probe gives at least $`2^{-n}`$ because every charge has at least that mass and the first window suffices. The two inequalities match in the exponent. The upper bound applies to mixtures with known labels because the phase-average converse applies separately to each component.

## A finite comparison

With eight calls, one arbitrary erased probe and six delayed gates, the uncut graph profile admits two shifts, each with probability $`15/383`$, for total success $`30/383`$.

To bound unrestricted success, reveal the erased bit and average over sites and permutations as above. For normalized weights $`w_m`$, maximize the sum of four nonnegative branch-window values. The value for a given shift and bit must lie below the corresponding $`\alpha_\ell`$ or $`\beta_\ell`$ at every charge in that window. The [finite verifier](../verification/README.md) supplies matching rational data with objective $`3/25`$. This is an upper bound on the receiver that only sees the position.

For product preparation in this finite case, the two shift contributions are at most $`\sqrt{w_0w_{n-1}}`$ and $`\sqrt{w_1w_n}`$. In the first product of probabilities the paired strings have one common zero, and in the second they have one common one. The same string argument as above bounds these two terms by $`2^{-(n-1)}\sqrt{\sum_i(1-u_i)^2}`$ and $`2^{-(n-1)}\sqrt{\sum_i u_i^2}`$, respectively. Cauchy–Schwarz and $`(1-u_i)^2+u_i^2\le1`$ give an overall bound of $`2^{-(n-1)}\sqrt{2n}`$. At $`n=7`$ this is $`\sqrt{14}/64\lt 30/383`$, so the graph beats all product preparations at the same budget.
