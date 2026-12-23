# How many exact gates survive a fixed number of losses?

Let $`N`$ probes receive the same unknown qubit phase gate in parallel. Exactly $`t`$ probes are erased. Their positions are flagged before the $`n=N-t`$ data qubits arrive. What is the probability of applying the gate exactly to **all** $`n`$ data qubits? Denote the optimal worst-pattern, worst-phase success in the [operational model](model.md) by $`p^*_{N,t,N-t}`$.

| Lost probes | Maximal-batch success as $`N`$ grows |
| --- | --- |
| $`t=0`$ | $`1/(N+1)`$ exactly |
| $`t=1`$ | Asymptotic to $`1/(N\ln N)`$ |
| $`t=2`$ | $`\Theta(1/(N\ln N))`$ |
| Any fixed $`t\ge3`$ | $`\Theta_t(N^{-\lceil t/2\rceil})`$ |

The first two rows follow from the [lossless formula](proof.md) and the [one-loss theorem](maximal-batch.md). The third loss reduces success to order $`N^{-2}`$. A fourth loss leaves this exponent unchanged. The proof below gives matching orders for each fixed loss count. The [queried-label construction](growing-loss.md) sharpens the two-loss order to a leading constant of one, gives bounds uniform in growing loss counts and compiles with a quadratic gate bound. Leading constants at fixed $`t\ge3`$ remain open.

The protocol charges every attempted run and uses a shared, phase-independent classical permutation. The guarantee holds for every fixed erased set, averaging over that permutation as allowed in the model. The locations are independent of the permutation. No stored quantum system is protected. The accepted operation is exact on the whole batch, including data entangled with a reference.

## The information in the lost string

Fix a pure preparation and an ordered set of erased positions. Let $`b`$ be their hidden binary string, $`q=|b|`$ its weight, and $`v_{b,\ell}`$ the unnormalized component at surviving charge $`\ell`$. Tracing out the erased subsystem leaves a sum of pure survivor orbits. The phase $`e^{iq\phi}`$ is global within each term.

The accepted Choi operator has rank one. For each hidden string and success Kraus index, its data operator is a scalar times the target unitary. The all-zero data input puts the Fourier support of this scalar in $`[0,n]`$. The all-one input puts it in $`[-n,0]`$. Thus the scalar is constant. The contraction inequality at each matched data and program charge bounds the success contributed by $`b`$ by $`\min_\ell\lVert v_{b,\ell}\rVert^2`$. This extends the [maximal-batch argument](maximal-batch.md#what-an-exact-decoder-must-preserve) to all $`2^t`$ hidden components.

The worst-pattern success is bounded by the uniform average over ordered erased positions. A minimum of linear functions of the string populations is concave. Averaging the populations over site permutations can therefore only increase this upper bound. If $`w_m`$ is the resulting probability of full-register weight $`m`$, the mass at a particular lost string $`b`$ and surviving weight $`\ell`$ is

```math
w_{\ell+q}\frac{\binom{n}{\ell}}{\binom N{\ell+q}} .
```

At $`\ell=0`$ and $`n`$, the branch success is at most the smaller of $`1/\binom Nq`$ and $`1/\binom N{t-q}`$. Some endpoint requires at least $`\lceil t/2\rceil`$ specified minority bits for every $`b`$. Summing over the fixed $`2^t`$ hidden strings gives $`O_t(N^{-\lceil t/2\rceil})`$. The argument applies separately to each pure component of a mixed preparation, even with its classical label supplied to the decoder.

With $`t=2`$ the strings $`00`$ and $`11`$ together contribute at most $`2/\binom N2`$. For each mixed string, $`01`$ or $`10`$, write $`Q`$ for the smallest branch mass across survivor charges. Each $`1\le m\le N-1`$ then needs $`w_m\ge QN(N-1)/[m(N-m)]`$. Summing this inequality yields the sharper bound

```math
p^*_{N,2,N-2}\le \frac{2}{\binom N2}
            + \frac{1}{(N-1)H_{N-1}},\qquad
H_j=\sum_{m=1}^{j}\frac{1}{m}.
```

Both mixed strings need population at every interior charge. The reciprocal sum is the source of the logarithm.

## Align the hidden strings at both endpoints

Partition the probes into classes labeled by binary vectors $`x\in\{0,1\}^t`$, with $`N/2^t+O_t(1)`$ sites in each class. Choose sizes so the number of sites with coordinate $`i`$ equal to one is odd for every $`i`$. Start with $`\lfloor N/2^t\rfloor`$ sites per class, add a site to the $`i`$th unit-vector class $`e_i`$ whenever that coordinate needs a parity change, and balance the total with the all-zero class. This works for all sufficiently large $`N`$ at fixed $`t`$.

Randomly permute the classes over the physical sites. Put a controlled-Z gate between distinct sites whose labels have binary dot product one. Accept only patterns in which the erased sites have the $`t`$ distinct labels $`e_1,\ldots,e_t`$. If $`s_i`$ is the size of class $`e_i`$, then for each fixed erased set

```math
P_{\rm layout}=\frac{\prod_{i=1}^t s_i}{\binom Nt}
   \longrightarrow \frac{t!}{2^{t^2}}.
```

This factor is included in the reported success. On these patterns the erased vertices have no mutual edges. After undoing all surviving edges, the relative sign for an erased string $`b`$ is $`(-1)^{b\cdot X}`$, where $`X`$ is the binary sum of the occupied survivor labels. At both extreme charges $`X=0`$. For the full survivor string, this follows because each coordinate had an odd population before loss and exactly its own unit-vector site has been removed.

To prepare the charge amplitudes, set $`h=\lfloor t/2\rfloor`$, $`u=\lceil t/2\rceil`$, and take $`N\ge4t`$. The following $`R_q`$ are unnormalized squared amplitudes for the desired endpoint response to a hidden string of weight $`q`$.

```math
R_q=(2t/N)^{\mathrm{dist}(q,[h,u])},\qquad
a_m=\max_{\substack{0\le q\le t\\0\le m-q\le n}}
       \frac{R_q}{\binom n{m-q}},\qquad
Z=\sum_{m=0}^N\binom Nm a_m .
```

Give each full-register basis string of weight $`m`$ the positive amplitude $`\sqrt{a_m/Z}`$ before applying the graph gates and the queries. The maximum ensures that every branch has sufficient mass at every survivor charge. Reflection gives $`a_{N-m}=a_m`$. Also $`a_j=R_j`$ for $`0\le j\le t`$. The term $`q=j`$ attains this value. For $`q\lt j`$, put $`d=j-q`$ and use $`R_q/R_j\le (N/(2t))^d\le\binom nd`$. The latter inequality follows from $`\binom nd\ge(n/d)^d`$ and $`n\ge N/2`$.

## A filter that preserves the whole batch

Let $`V_\ell`$ have columns $`v_{b,\ell}`$, in the erased unit-vector order, and put $`G_\ell=V_\ell^\dagger V_\ell`$. At either endpoint the surviving charge space has a single basis state. The signed amplitudes there form the same vector $`v`$ with $`v_b=\sqrt{R_{|b|}/Z}`$, so $`G_0=G_n=vv^\dagger`$.

At an interior charge write $`D_\ell=\mathrm{diag}(G_\ell)`$. Its entry for $`b`$ is $`\binom n\ell a_{\ell+|b|}/Z\ge |v_b|^2`$. The overlap of two normalized columns is the mean sign of a nonzero binary character on a uniformly chosen weight-$`\ell`$ survivor string. If this character is negative on $`d`$ of the sites, its mean is

```math
c_\ell(d)=\frac{[z^\ell](1-z)^d(1+z)^{n-d}}{\binom n\ell}.
```

Every such $`d`$ is $`n/2+O_t(1)`$. For uniform control over $`1\le\ell\lt n`$, average the sign character over all $`d`$-element subsets of the sites. The resulting function on the binary cube equals $`c_\ell(d)`$ on strings of weight $`\ell`$. Orthogonality of distinct cube characters gives

```math
\sum_{\ell=0}^n\binom n\ell c_\ell(d)^2
    =\frac{2^n}{\binom nd}=O_t(\sqrt n).
```

Each interior binomial coefficient is at least $`n`$, hence $`|c_\ell(d)|=O_t(n^{-1/4})`$. The normalized Gram matrix has unit diagonal and only $`2^t-1`$ off-diagonal entries in each row. Its smallest eigenvalue is eventually at least $`1/2`$ by the row-sum bound. Consequently $`G_\ell\succeq D_\ell/2`$ at all interior charges.

Take $`M=vv^\dagger/2^{t+1}`$. In the interior, $`v^\dagger D_\ell^{-1}v\le 2^t`$ implies $`M\preceq G_\ell`$. The two endpoint matrices also dominate $`M`$. Factor $`M=B^\dagger B`$ with the common row $`B=v^\dagger/\sqrt{2^{t+1}}`$. For each data charge $`\ell`$, map $`V_\ell z`$ to $`Bz`$ and keep the data in its original subspace. The matrix inequality makes the row a contraction. Give zero success amplitude to all unmatched program charges. These charge-controlled operations form a contraction on the joint input.

For each lost string $`b`$, all data charges reach the same success environment with amplitude $`B|b\rangle`$. Their phases are exactly $`e^{i\ell\phi}`$. Discarding this environment gives $`\mathrm{tr}(M)`$ times the desired channel, also on an external reference. A fixed erased set therefore has unconditional success at least $`P_{\rm layout}/(2^{t+1}Z)`$. The [implementation](implementation.md#retrieve-every-surviving-gate-after-fixed-loss) specifies the controls.

## The normalization sets the success order

Bound the maximum in $`a_m`$ by the sum of its entries. Then $`Z\le\sum_q R_q S_q`$, where, writing $`(x)_j`$ for a descending factorial,

```math
S_q=\sum_{m=q}^{n+q}\frac{\binom Nm}{\binom n{m-q}}
   =\sum_{m=q}^{n+q}
       \frac{(N)_t}{(m)_q(N-m)_{t-q}}.
```

On $`m\le N/2`$ the summand is $`O_t(N^q/(m+1)^q)`$. On the other half, reflection gives the same bound with exponent $`t-q`$ and distance measured from $`N`$. A half with exponent $`j=0`$ contributes $`O(N)`$, a half with $`j=1`$ contributes $`O(N\ln N)`$, and a half with $`j\ge2`$ contributes $`O_t(N^j)`$. At $`t=2`$ the mixed strings have the harmonic contribution, while each unmixed endpoint weight $`R_q=4/N`$ reduces its contribution to $`O(N)`$. This proves $`Z=O(N\ln N)`$.

For $`t\ge3`$, $`\max(q,t-q)\ge2`$. Its power of $`N`$ dominates the smaller harmonic term if one occurs. Since $`\max(q,t-q)-\mathrm{dist}(q,[h,u])=u`$, each $`R_q S_q`$ is $`O_t(N^u)`$. This yields the matching lower bound for every fixed $`t\ge3`$.

## Compare a finite register with product probes

On a pure product probe the extreme survivor probabilities have geometric mean at most $`2^{-n}`$. The lossless full-window formula on those survivors gives the same upper bound on success. Fair product probes attain it for every erased set. Mixing product probes, with their labels available, preserves the upper bound. This is the [product-state argument](maximal-batch.md#product-probes) with $`n=N-t`$.

For $`N=16`$, $`t=2`$, and $`n=14`$, the class sizes in binary order are $`(2,5,5,4)`$. Every fixed lost pair has usable labels with probability $`5/24`$. The smallest interior row-sum lower bound on the normalized Gram is $`4/7`$. Using the charge-specific row-sum and $`v^\dagger D_\ell^{-1}v`$ for the finite filter gives

```math
p_{\rm graph}\ge \frac{90200}{78898617} > \frac{1}{16384}=p^*_{\rm product}.
```

The [finite verifier](../verification/README.md) counts the actual signed survivor strings at every charge for this case. The constants in this finite certificate come from its own Gram matrices.
