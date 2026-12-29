# Two exact phase gates after one flagged erasure

There are ten probes, one call to $`U_\phi`$ per probe, and no access to the unknown gate afterward. Exactly one probe is erased and the receiver learns its position. Two data qubits arrive after the erasure. The receiver must apply $`U_\phi\otimes U_\phi`$ to both data qubits on every successful run.

## Prepare two blocks

Use two independent five-probe blocks. Within each block prepare the equal superposition of the six strings below. Each occupied probe picks up the same phase $`e^{i\phi}`$ during interrogation, so string $`m`$ carries phase $`e^{im\phi}`$. The program is coherent across all six charges.

| Charge | Probe string |
| ---: | --- |
| 0 | 00000 |
| 1 | 10000 |
| 2 | 11000 |
| 3 | 11100 |
| 4 | 11110 |
| 5 | 11111 |

After loss, discard the entire block containing the erased probe. Since the blocks were prepared independently, the other block still holds its pure, six-charge program. Every possible one-probe erasure leaves one such block. Both blocks count toward the ten-query cost.

## Retrieve the gate

Relabel the six strings by their charge $`m`$ with a fixed, reversible change of basis. The data basis states have weights $`\ell=0,1,1,2`$ in the order $`00,01,10,11`$. The decoder coherently computes $`j=m-\ell`$ and checks whether $`j`$ is one of $`0,1,2,3`$. It reveals the value of $`j`$ on success. Computing the difference coherently keeps the separate values of $`\ell`$ and $`m`$ from being revealed. The program index is uncomputed from $`j`$ and the data weight before the discarded workspace can carry data-charge information.

| Accepted label $`j`$ | Program charge for $`00`$ | Program charge for $`01`$ or $`10`$ | Program charge for $`11`$ |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 1 | 2 |
| 1 | 1 | 2 | 3 |
| 2 | 2 | 3 | 4 |
| 3 | 3 | 4 | 5 |

Each accepted label has one usable program component for every data weight. All six program amplitudes have magnitude $`1/\sqrt{6}`$. For an input

```math
\lvert\Psi\rangle=\sum_{x\in\{00,01,10,11\}}\lvert x\rangle_D\lvert r_x\rangle_R,
```

the vectors $`\lvert r_x\rangle`$ can be arbitrary and can include the amplitudes of the superposition. Conditioned on label $`j`$, the unnormalized joint output is

```math
\frac{e^{ij\phi}}{\sqrt{6}}
\sum_x e^{i|x|\phi}\lvert x\rangle_D\lvert r_x\rangle_R.
```

Only the desired relative factors $`e^{i|x|\phi}`$ remain after normalization. The factor $`e^{ij\phi}`$ is global. Every accepted label has probability $`1/6`$ for a normalized input and the four labels are disjoint, so the total success probability is exactly $`2/3`$. In particular the input superposition of $`00`$ and $`11`$ acquires relative phase $`e^{2i\phi}`$, even though the success flag contains no information about the input's weight.

## Compare product probes

With the same ten queries and one erased probe, a product strategy has nine independent one-qubit charges. The individual occupation probabilities can all differ and the decoder can still act jointly on the nine survivors. For any such distribution $`w`$, the [converse](../science/proof.md) lower bounds failure by the largest mass in two consecutive charges. That maximum is at least the average $`\sum_m w_m(w_m+w_{m+1})`$. In the Fourier representation of this average, the factor contributed by a Bernoulli site of occupation probability $`a`$ is

```math
\lvert 1-a+ae^{i\theta}\rvert^2
=1-4a(1-a)\sin^2(\theta/2)
\geq \cos^2(\theta/2).
```

The weight $`1+\cos\theta`$ in the average is nonnegative. Thus the fair-coin profile gives a lower bound on the average for every choice of the nine occupation probabilities. Expanding that fair-coin integral gives the product-probe success bound

```math
p_{\mathrm{prod}}\leq
1-\frac{\binom{18}{9}+\binom{18}{10}}{4^9}
=\frac{84883}{131072}
\approx 0.64760590.
```

The same bound holds if the strategy randomly chooses its product preparation and tells the decoder which one it chose. The entangled protocol's success is $`2/3`$ on every erasure pattern. These finite numbers give an advantage at fixed query budget for an exact joint task. See the [verification](../verification/README.md) and the [implementation](../science/implementation.md) for the finite checks and full receiver.

## Six gates from eight calls

Use a weighted graph probe on eight sites, lose one flagged site, and request six delayed gates. Seven program qubits survive. Applying the [uncut graph profile](../science/maximal-batch.md#a-probe-that-attains-the-leading-constant) gives two usable shifts. A data basis string of weight $`r`$ uses survivor charge $`r`$ for shift zero and charge $`r+1`$ for shift one. The two paths are orthogonal at any fixed data weight. Each path uses the same filter response for both erased-bit values and admits probability $`15/383`$.

For example, start with a superposition of the all-zero and all-one data strings together with a reference. Shift zero uses program charges 0 and 6 for those two terms. Shift one uses charges 1 and 7. The relative phase factor is $`e^{6i\phi}`$ in both accepted outcomes. Clearing the original program and data-weight labels before measuring protects the coherence. Adding the probabilities gives $`30/383`$. The [proof](../science/near-maximal-batch.md#a-finite-comparison) gives the product ceiling $`\sqrt{14}/64`$ and the unrestricted revealed-bit bound of $`3/25`$.

## Fourteen gates after two losses

Give sixteen probes the four label classes $`00,01,10,11`$ with sizes $`2,5,5,4`$. Randomly permute the labels before preparing the graph. For any fixed pair of erased sites there are $`\binom{16}{2}=120`$ equally likely unordered pairs of labels counted with multiplicity. Exactly $`5\times5=25`$ pairs remove one site of type $`01`$ and one of type $`10`$. The receiver rejects every other layout. Its eventual success includes the factor $`25/120=5/24`$.

Prepare the [weighted graph probe](../science/fixed-loss.md#align-the-hidden-strings-at-both-endpoints). In each usable layout the surviving class sizes are $`2,4,4,4`$. At zero surviving charge all four hidden directions have positive sign. At full charge the surviving labels contain an even number of ones in each coordinate, so the four signs again agree. Their unnormalized **squared** target responses across hidden strings are $`(1/4,1,1,1/4)`$. The same row response works at all interior charges by the verified Gram inequalities.

Now supply the fourteen data qubits entangled with a reference in the state proportional to $`|0^{14}\rangle|0\rangle_R+|1^{14}\rangle|1\rangle_R`$. For any fixed hidden string, the successful filter multiplies both terms by the same amplitude and the second term by the extra phase $`e^{14i\phi}`$. Discarding the hidden-string environment and measuring the success flag therefore preserves the relative phase with the reference. The same argument works for every pair of data charges. Including the rejected layouts, the certified success probability is $`90200/78898617`$, above the fair-product optimum $`1/16384`$. [Exact finite check](../verification/test_fixed_loss.py)

## Two label qubits

Compare the graph above with the [alternating label circuit](../science/growing-loss.md#two-losses-with-two-label-qubits) at the same sixteen calls, two fixed erasures and fourteen data qubits. Select two of the sixteen ordinary query sites uniformly to carry the labels. Exactly $`\binom{14}2`$ of the $`\binom{16}2`$ choices avoid both erasures, giving a usable layout with probability $`91/120`$. The other fourteen sites initially carry Dicke states. On a usable layout twelve of those sites survive.

| Data weight | Label | Required surviving Dicke weight |
| --- | --- | --- |
| 0 | 00 | 0 |
| 1, 3, …, 13 | 01 | Data weight minus one |
| 2, 4, …, 12 | 10 | Data weight minus one |
| 14 | 11 | 12 |

The preparation uses one more Dicke excitation than the last column. For data weight one, the test selects label $`01`$ and zero surviving Dicke excitations. The original term with label $`01`$ and one Dicke excitation can pass if that excitation was lost. The next term with the same label starts with three Dicke excitations. Losing just two cannot reduce three to zero. This is why two alternating interior labels suffice.

Follow the superposition of data weights one and fourteen. For hidden string $`01`$ the selected terms had original total charges two and fifteen. Their phase difference is $`13\phi`$, exactly the desired difference. The same holds for hidden string $`10`$, with both weights receiving the same positive amplitude $`1/\sqrt Z`$. Neither other hidden string contributes. The receiver clears the labels before reading the flag, so no record distinguishes the two data weights.

Here $`Z=26H_{13}+28=1534073/13860`$. Including both passing strings and the layout factor gives

```math
p=\frac{91}{120}\frac{2}{Z}
=\frac{21021}{1534073}.
```

This exceeds the earlier graph guarantee and the product optimum $`1/16384`$. Finite optimality at sixteen calls remains open.

## Four calls with a visible layout

Pair the four sites as $`(1,2)`$ and $`(3,4)`$. Give equal amplitude $`1/\sqrt{12}`$ to every string of weight zero, one, three or four and to the two paired strings `1100` and `0011`. Apply the four parallel calls. Let the selector erase site 1 while knowing this design. The survivor order is 2, 3, 4.

| Data weight | Select on survivors | Completion if lost bit is 0 | Completion if lost bit is 1 |
| --- | --- | --- | --- |
| 0 | `000` | `0000` | `1000` |
| 1 | `100` | `0100` | `1100` |
| 2 | `011` | `0011` | `1011` |
| 3 | `111` | `0111` | `1111` |

All eight completions occur in the superposition. The lost bit remains unobserved. For example, attach a reference to a superposition of the weight-one and weight-two data strings `100` and `011`. In the first completion column the respective phase powers are one and two. In the second they are two and three. The relative phase is $`e^{i\phi}`$ in both cases. The filter clears the surviving program and the data-weight counter before reading the flag.

Each lost bit value contributes $`1/12`$ to success. Relabeling the pairs works for any lost site. To bound any strategy, use the [outer-layer inequality](../science/visible-layout.md#a-finite-upper-bound-for-two-or-more-excess-survivors). The weights zero, one, three and four together must cost at least $`5p`$ for worst-case success $`p`$. For weight two, add the response for lost zero at survivor charge two and lost one at survivor charge one. Together they require population at least $`p`$. Normalization gives $`6p\le1`$. The attained $`1/6`$ beats the general prefix design's $`1/7`$ and the best product probability $`1/8`$.

## Separating two hidden strings

A small example of the [square-root batch receiver](../science/gaussian-window.md) uses eight phase calls, one erased position and two delayed data qubits. Give each total weight from two through six probability 1/5, uniformly distributed inside that weight. Pair consecutive sites. Each pair of two ones contributes a minus sign to its string.

After any erasure, retain survivor weights $`j=2,3,4,5`$ coherently. At each weight there are two possible normalized sign columns, $`u_0,u_1`$, for the erased bit. Their signs differ exactly when the erased site's partner is one. A fraction $`j/7`$ of strings has this property, so

```math
c_j=\langle u_0,u_1\rangle=1-2j/7 .
```

The smaller Gram eigenvalue is $`1-|c_j|`$, at least $`4/7`$. Take the two dual rows with bras

```math
\sqrt{4/7}\,
\frac{\langle u_q|-c_j\langle u_{1-q}|}{1-c_j^2},
\qquad q=0,1 .
```

Each row kills the other column and responds with the same square-root factor to its own. The eigenvalue bound makes the two rows together a contraction. This calculation is why an ordinary overlap measurement would be insufficient.

Before multiplying by the filter's probability factor, the masses across survivor weights are as follows. Each entry includes the probability of the corresponding hidden bit.

| Erased bit | Weight 2 | Weight 3 | Weight 4 | Weight 5 |
| --- | --- | --- | --- | --- |
| 0 | 6/40 | 5/40 | 4/40 | 3/40 |
| 1 | 3/40 | 4/40 | 5/40 | 6/40 |

For two requested gates each accepted shift must cover three consecutive weights. In the first row the two minima are 4/40 and 3/40. The second row reverses them. Multiplying the sum by 4/7 gives **1/5** unconditional success. At any given shift, subtracting the data weight leaves the same global phase offset for all data basis states. The construction demonstrates exact filtering in finite dimensions. It does not optimize success for this small instance.
