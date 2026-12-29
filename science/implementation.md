# Circuit for exact phase-gate retrieval

The storage circuit prepares a product of equal-size blocks, then applies one unknown phase gate to each probe qubit in parallel. After the erasure flags arrive, the retrieval circuit selects intact blocks and applies the requested phase to data that may be entangled with a reference. The known gate set consists of $`X`$, CNOT, Toffoli and single-qubit rotations with specified real angles. This gate set gives an exact circuit model.

## Prepare and select the blocks

For a block of $`L`$ probes, prepare the uniform superposition of strings $`1^j0^{L-j}`$ for $`0\leq j\leq L`$. Start with all qubits in $`0`$. Rotate qubit $`i`$ conditioned on qubit $`i-1`$ being $`1`$, with no control for $`i=1`$. The rotation sends $`0`$ to $`0`$ with probability $`1/(L-i+2)`$ and to $`1`$ with the complementary probability. Once a branch has a zero, the later qubits in that branch stay zero. Each possible stopping position has probability $`1/(L+1)`$, including the branch with all ones. The block uses one unconditional rotation and $`L-1`$ controlled rotations. Querying the phase gate writes $`e^{ij\phi}`$ into the amplitude of the string of weight $`j`$.

Use the flags to select $`R`$ intact blocks. Because the initial state is a product across blocks, erasure of another block leaves the selected blocks in a pure product state. There are $`T=RL`$ phase-exposed qubits in the selected blocks.

## Compress the block charges

Convert each unary string to a label $`j`$ using reversible gates. In order $`i=1,\ldots,L-1`$, apply CNOT with qubit $`i+1`$ as control and qubit $`i`$ as target. At step $`i`$ both original bits in that step are available. The resulting bits encode $`x_i\oplus x_{i+1}`$, with $`x_{L+1}=0`$. They contain a single $`1`$ at position $`j`$ for a nonzero label and all zeros for label $`0`$. XOR the binary index into a fresh register and clear the original bits with equality controls on that register. This costs $`O(L\log(L+1))`$ gates per block.

Compute the total charge $`M=\sum_i j_i`$ into a fresh register. Let $`C_r(s)`$ count ordered tuples of $`r`$ labels in $`0,\ldots,L`$ with total $`s`$, with $`C_0(0)=1`$ and $`C_0(s)=0`$ otherwise.

```math
C_r(s)=\sum_{j=0}^{L}C_{r-1}(s-j).
```

For each total $`M`$, a controlled unitary prepares the uniform superposition of its label tuples. Start a work register with remainder $`s=M`$. With $`r`$ labels left and $`C_r(s)>0`$, prepare the next label $`j`$ with real nonnegative amplitude $`\sqrt{C_{r-1}(s-j)/C_r(s)}`$, then subtract $`j`$ from the remainder. The amplitudes telescope and the remainder returns to zero. The inverse of this circuit, controlled by $`M`$, erases the individual labels coherently and leaves the charge state

```math
\sum_{M=0}^{T}\left[\frac{C_R(M)}{(L+1)^R}\right]^{1/2} e^{iM\phi}|M\rangle.
```

The table can be computed in $`O(R^2L)`$ classical integer additions and subtractions using a sliding sum. Each entry has at most $`1+R\log_2(L+1)`$ bits. A binary tree uses at most $`L`$ rotations for each controlled label preparation. There are at most $`rL+1`$ possible remainders at step $`r`$, giving $`O(T^2)`$ rotations. The equality and prefix controls contribute $`O(\log(T+1))`$ gates per rotation using reusable work qubits.

## Apply and herald the gate

For a requested batch of $`k\geq1`$ phase gates, reversibly compute the data Hamming weight $`s`$ and replace program charge $`M`$ with $`m=M-s`$. A modular register of width sufficient to represent $`T+k+1`$ distinct values separates negative differences from the accepted range. If $`0\leq m\leq T-k`$, rotate a flag from $`0`$ with amplitude on $`1`$ given by

```math
\left[\frac{\min\{C_R(m),C_R(m+k)\}}{C_R(m+s)}\right]^{1/2}.
```

Otherwise leave the flag at $`0`$. If $`k>T`$, this decoder always rejects. The count profile is symmetric and unimodal since discrete uniform sequences are symmetric and unimodal and convolution preserves that property. Therefore the numerator is the smallest count in the window $`m,\ldots,m+k`$ and the rotation is well defined. Uncompute the weight and measure the flag and $`m`$. On success the amplitude for data weight $`s`$ includes $`e^{i(m+s)\phi}`$, multiplied by a factor independent of $`s`$. For a given $`m`$, the factor $`e^{im\phi}`$ is global. The data channel is $`U_\phi^{\otimes k}`$, including when the data are entangled with a reference. The success probability is

```math
p=\frac{1}{(L+1)^R}\sum_{m=0}^{T-k}\min\{C_R(m),C_R(m+k)\}.
```

The same steps apply to a target with a known integer charge spectrum in $`0,\ldots,k`$ containing both endpoints, if its charge can be computed and uncomputed coherently. For that target, count the cost of its charge computation in place of the Hamming-weight computation.

The flag stage uses $`O(Tk)`$ parameter rotations for $`1\leq k\leq T`$. Using classical flag-dependent parameters, the full preparation and retrieval cost for a $`k`$-qubit batch is $`O(N^2\log(N+1))`$ known elementary gates and $`O(N+k)`$ live qubits, with one parallel layer of $`N`$ unknown-gate calls. A finite discrete gate set generally requires angle approximation, which can change the accepted channel.

## Success when the batch grows with the number of probes

For identical intact blocks, the failure probability equals the mass of the $`k`$ most central total-charge levels, or one if $`k>T`$. This follows by comparing the symmetric unimodal count profile with its shift by $`k`$. Let $`\sigma_R^2=RL(L+2)/12`$ be the total-charge variance and let $`\Phi`$ be the standard normal distribution function. The standardized third absolute moment of a discrete uniform variable on $`0,\ldots,L`$ is bounded independently of $`L\geq1`$. Berry–Esseen and the integer endpoints of the central interval give

```math
p=2\Phi\left(-\frac{k}{2\sigma_R}\right)+O(R^{-1/2}).
```

The error bound is uniform in $`L\geq1`$ and $`k`$. In particular, when $`t\to\infty`$ and $`t/N\to0`$, use $`2t`$ blocks of size $`L=\lfloor N/(2t)\rfloor`$ and keep exactly $`R=t`$ intact blocks. If $`k\sqrt{t}/N\to a`$, this circuit’s worst-pattern success probability converges to $`2\Phi(-2\sqrt{3}\,a)`$.

## Retrieve the maximal batch after one erasure

For $`N\ge4`$, $`t=1`$ and $`k=n=N-1`$, use the [weighted graph probe](maximal-batch.md#a-probe-that-attains-the-leading-constant). The intact-block method above serves the general failure bound. This circuit keeps all surviving probes and uses their relative phases to attain the maximal-batch law.

### Prepare the graph probe

Start from $`N`$ zero qubits. Construct the ordered-string superposition $`\sum_m\sqrt{w_m}|1^m0^{N-m}\rangle`$. At step $`i`$, conditioned on all previous bits being one, stop at weight $`i-1`$ with probability $`w_{i-1}/\sum_{m\ge i-1}w_m`$. A single control on bit $`i-1`$ suffices. Use the [Dicke transform](../references/RELATED_WORK.md#circuits-for-the-maximal-batch), with reversed wire order for the ordered strings, to obtain $`\sum_m\sqrt{w_m}|D_m^N\rangle`$. Apply a controlled-Z on each edge of the specified circulant. Call the unknown phase gate once on each probe in one parallel layer. No additional register is kept through erasure.

### Compress the flagged survivor sectors

From the lost position, undo every controlled-Z whose endpoints survive. Split the surviving wires into the erased vertex's neighbor set and its complement. Apply the inverse Dicke transform independently to both groups. Use the [unary-to-binary conversion](#compress-the-block-charges) on each group to store its weight in a binary register and clear its old wires. The labels are $`(j,\ell-j)`$, with $`j`$ occupied neighbors and $`\ell`$ total survivor weight. For $`b=0,1`$ the branch vectors in these labels have coordinates

```math
v_{b,\ell}(j)
=(-1)^{bj}\left[
  \frac{w_{\ell+b}\binom Dj\binom{n-D}{\ell-j}}
       {\binom N{\ell+b}}
 \right]^{1/2}.
```

Terms outside the allowed weights are zero. The two groups' Dicke decompositions justify this compression for both hidden branches, so the decoder uses only the erased position.

### Filter coherently using the data charge

Compute the data weight $`\ell`$ into a reversible counter. Compute the known row

```math
F_\ell=\sqrt{b_N}(1,1)G_\ell^+ V_\ell^\dagger.
```

It has norm at most one and returns $`\sqrt{b_N}`$ on both branch vectors. For each control value $`\ell`$, use a unitary that sends the normalized row's adjoint to the same all-zero program label. Rotate a new flag, controlled on the weight and the all-zero program label, to put amplitude $`\|F_\ell\|`$ on flag one. Uncompute the data weight and measure the flag. On flag one the program label is fixed, and the data have acquired exactly $`U_\phi^{\otimes n}`$ with success $`2b_N`$. The input may be entangled with a reference. On flag zero the output may be discarded.

All parameters depend on $`N`$ and the flag, and they can be precomputed without knowing $`\phi`$. The weights, binomial tables and Gram matrices specify the angles by square roots and fixed elementary rotations. Each row has at most $`N`$ entries. Two-level rotations reduce a row to one basis label with $`O(N)`$ rotations on $`O(\log N)`$ label qubits. A Gray-code sequence and reversible equality tests implement each controlled two-level rotation using $`O(\log^2 N)`$ known elementary gates and $`O(\log N)`$ reusable work qubits. There are $`N`$ data weight values. Dicke transforms and graph controlled-Z gates use $`O(N^2)`$ known gates, so the overall bound is $`O(N^2\log^2 N)`$ known gates, $`O(N+k)`$ live qubits, and $`N`$ unknown-gate calls. The bounds use arbitrary known wire pairs. A restricted hardware graph must also account for routing. Exactness uses the specified real-angle controls. On a finite gate set, approximating the angles can change the accepted channel.

## Retrieve a near-maximal batch

For one loss and a batch of $`k=N-1-s`$ gates, use the [near-maximal charge profile](near-maximal-batch.md#a-graph-probe-with-truncated-charge-weights). The graph and flagged compression are the same as in the preceding circuit. In the preparation, omit any trailing weights after the final occupied sector. The controlled rotation for a zero weight inside the remaining range continues the unary string with amplitude one.

1. Reversibly replace the two compressed group weights by the neighbor-group weight and their total $`\ell`$. Independently compute the data weight $`r`$ into a counter. Compute $`j=\ell-r`$ and mark whether this shift is retained. When $`L=0`$, retain $`0\le j\le s`$. When $`L\ge1`$, retain $`L\le j\le s-L`$. Compute $`j`$ in a signed register or use an explicit comparison to rule out negative and out-of-range shifts.
2. For a retained shift, apply the contraction $`F_\ell=B G_\ell^+ V_\ell^\dagger`$ to the neighbor-weight label, conditioned on $`\ell`$. In the uncut case use $`B=\sqrt{(1-\rho_N)/Z'_N}(1,1)`$. In the truncated case use $`B=\sqrt{(1-\rho_N)/Z_L}\,I_2`$. The same $`B`$ works at each retained shift, and $`F_\ell V_\ell=B`$. The contraction has one output dimension in the uncut case and two in the truncated case. Keep that output in a success environment and require the remaining label bits to be fixed on success. Set the success flag to zero outside the retained shifts.
3. Clear the survivor total-weight label by subtracting the recovered value $`j+r`$. Reverse the data-weight computation. Measure the success flag, then discard the shift and branch environment on a successful run. Keeping the old total-weight label would destroy coherence between data weights. The success environment keeps only the same branch response $`B|b\rangle`$ and the same shift $`j`$ across the data superposition. The phase $`e^{ij\phi}`$ is common within that outcome.

The rank of each contraction is at most two. To implement it, use its known singular vectors to rotate the two right singular directions to the first two label states, then rotate a fresh flag by the singular values on those states. The coefficient of flag one is zero for all other states. A final unitary on the retained branch label applies the left singular-vector rotation. The basis reduction uses $`O(N)`$ two-level rotations per survivor charge on $`O(\log N)`$ label qubits. Only $`N`$ survivor charges need this reduction, since the matrix is the same for all retained shifts at a fixed charge. With the [earlier compilation of two-level rotations](#filter-coherently-using-the-data-charge), the bound is $`O(N^2\log^2N)`$ known elementary gates and $`O(N+k)`$ live qubits, including the $`O(\log N)`$ shift and counter workspace. The construction uses $`N`$ simultaneous unknown phase calls and no protected stored program. These gate bounds use arbitrary wire pairs and ideal known real-angle rotations. Hardware routing and approximate rotation synthesis require a separate error and cost analysis.

## Retrieve every surviving gate after fixed loss

For the [fixed-loss maximal-batch construction](fixed-loss.md), calculate the full-charge masses $`w_m=\binom Nm a_m/Z`$ and use the ordered-string rotations and Dicke transform [above](#prepare-the-graph-probe). Assign the class labels using the random permutation and apply the indicated controlled-Z gates. Query the $`N`$ probes once each in parallel. Only the classical assignment is kept separately through loss.

1. Check the erased labels. If they are not the distinct unit vectors, declare failure. Otherwise undo all graph edges among the survivors. Split them into the $`L=2^t`$ label classes and perform an inverse Dicke transform and unary-to-binary conversion in each class. Write their sizes as $`s_x'`$ and their weight tuple as $`j=(j_x)_x`$. The integer vector $`X(j)`$ below is a binary sum, using the parity of each $`j_x`$.
2. For hidden string $`b`$ in unit-vector order, the column of $`V_\ell`$ on tuple $`j`$ with $`\sum_x j_x=\ell`$ has the exact coefficient

```math
X(j)=\bigoplus_{x:j_x\ \mathrm{odd}}x,\qquad
V_\ell(j,b)=(-1)^{b\cdot X(j)}
 \left[\frac{a_{\ell+|b|}}{Z}\prod_x\binom{s_x'}{j_x}\right]^{1/2} .
```

3. Compute the data weight $`\ell`$ coherently. For the finite layout use any $`\lambda`$ certified to satisfy $`\lambda vv^\dagger\preceq G_\ell`$ at every charge. For the asymptotic proof use $`\lambda=2^{-(t+1)}`$ once the interior row-sum bound reaches $`1/2`$. Extend the following row by zero on tuples with the wrong total weight.

```math
F_\ell=\sqrt{\lambda}\,v^\dagger G_\ell^+ V_\ell^\dagger .
```

4. On that data-weight control, reduce the normalized row to a common all-zero tuple label with two-level rotations. Rotate a flag on this label to put amplitude $`\lVert F_\ell\rVert`$ on success. All other labels have zero success amplitude. Uncompute the data counter and measure the flag. The successful tuple label is the same for every data weight. For hidden $`b`$ the amplitude $`\sqrt\lambda\,v_b`$ multiplies the desired phase on every data component. This preserves entanglement with an external reference.

Each tuple appears in just one total-weight sector. Over all $`\ell`$ the number of nonzero row entries is at most $`\prod_x(s'_x+1)\le (N+1)^L`$. A row supported on $`r`$ labels can be reduced to one label in $`O(r)`$ two-level rotations, including moving its output to the common all-zero label. A controlled rotation on the tuple and data counter uses $`O_t(\log^2(N+1))`$ known elementary gates with reusable workspace, as in the [one-loss implementation](#filter-coherently-using-the-data-charge). Including Dicke transforms, graph gates, and charge counters gives $`O_t(N^2+(N+1)^{2^t}\log^2(N+1))`$ known gates and $`O_t(N+k)`$ live qubits. This is a direct compilation bound at fixed $`t`$ on arbitrary wire pairs. Real rotation angles are specified in the exact-control model.

The finite table requires one classical tuple enumeration and binomial counts, and Gram matrices of dimension $`2^t`$ for each charge. The normalized Gram entries also follow from the character sums in the proof. The class assignment uses at most $`O(N\log N)`$ classical bits to store a permutation. It can be sampled by uniformly permuting a fixed multiset; conditional label probabilities for sequential sampling are the remaining class sizes divided by the remaining site count. Exact random choices are part of the shared-classical-randomness model.

## Use queried qubits as labels

The [full-batch receiver for growing loss](growing-loss.md#a-label-carried-by-the-queried-probes) has one row for each data weight. Its cost stays quadratic in $`N`$ as $`t`$ grows. Use exact real rotations, arbitrary wire pairs and the [Dicke transform](../references/RELATED_WORK.md#circuits-for-the-maximal-batch).

1. Choose $`a`$ label positions uniformly, using two positions for the [alternating two-loss circuit](growing-loss.md#two-losses-with-two-label-qubits) or $`\lceil\log_2(n+1)\rceil`$ for the [general circuit](growing-loss.md#a-uniform-normalization-bound). Sampling distinct indices without replacement takes $`O(a\log(N+1))`$ classical bits for the resulting list. Share the list with the receiver. All label sites belong to the $`N`$ queried, erasable probes.
2. Prepare the index $`\ell`$ on a temporary ordered string $`1^\ell0^{n-\ell}`$ with probabilities $`R_{k_\ell}/Z`$ by the [successive rotations](#prepare-the-graph-probe). For each possible index use its string boundary as a control to write $`x_\ell`$ and the ordered string of weight $`h+k_\ell`$ onto the probes. Handle the two endpoints with a single control. Clear the temporary index by computing the probe weight, subtracting $`h`$ and flipping the first $`\ell`$ bits of the temporary string. Reverse the counter computation. Apply one Dicke transform on the $`B`$ nonlabel probes. The temporary workspace is now free. Call the unknown phase gate once on each of the $`N`$ probes in parallel.
3. On receiving the erasures, reject if a label site was lost. Otherwise apply the inverse Dicke transform on the $`b`$ surviving nonlabel sites. Coherently count the data ones. Controlled on the count $`\ell`$, XOR the expected $`x_\ell`$ and the ordered string of weight $`k_\ell`$ into their respective survivor registers. Uncompute the data count. Accept exactly on the all-zero survivor string. This implements the prescribed bra without recording which weight passed. Any unused outcome is failure.

The two Dicke transforms cost $`O(N^2)`$ known gates. The writes and XORs need $`O(N)`$ bit operations per index using a reusable equality flag. Binary counters and decoding their values cost $`O(N\log(N+1))`$ gates with reversible comparisons. Altogether this uses $`O(N^2)`$ known elementary gates and $`O(N)`$ live qubits, including the late data. No quantum register survives outside the queried sites. Use identity transforms on empty registers.

The layout and tables are classical. At most $`O(N)`$ preparation ratios are needed. Their square roots and the Dicke rotations specify the gates. The binomials have $`O(N)`$ bits each and a product of the $`n+1`$ denominators has $`O(N^2)`$ bits, so even direct common-denominator arithmetic is polynomial in bit cost. Gate counts exclude classical preprocessing and hardware routing. Rounding these rotations to a finite gate set can change the conditional channel.

## Cost of the square-root batch filter

The [sharp success curve](gaussian-window.md) uses a different preparation from the block circuit. Assign a fixed sign to every computational string in the selected weight band. One can search over assignments and test the Gram bound for each erased set and central survivor charge. This is a finite existence procedure and can require doubly exponential search. The signs become known control parameters. They require no protected quantum storage during the calls.

For an explicit unrestricted implementation, prepare the state by successive conditional rotations on the binary prefix tree and apply the specified diagonal signs before interrogation. This can use exponentially many known gates. After the pattern arrives, form the real matrix of the successful filter and complete it to an isometry by stacking it with the positive square root of the identity minus its Gram matrix, with distinct success and failure flags. Extend to a unitary on padded spaces. Charge and extracted-string registers, together with input, output and flag spaces, require only linearly many qubits at retrieval. Real orthogonal synthesis by two-level rotations and sign changes can still take exponentially many gates. The construction assumes exact known control.

On first success, use the extracted string to select the next amplitude filter. The survivor charge must remain coherent until the data weight has been subtracted. Announcing the extracted string alone is safe because the data have not yet interacted. The success formula includes both stages. None of the polynomial-cost guarantees for the block and prefix constructions transfers to this design.
