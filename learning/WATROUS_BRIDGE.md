# From Watrous to exact phase-gate retrieval after erasure

An unknown phase is written into a register of probes. Some probes disappear before the data arrive. The receiver knows the lost positions and uses the surviving probes to apply a phase gate to the data. Its success flag certifies the complete gate on the supplied data, including any entanglement with a reference.

The educational anchor is **John Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018)**. Section numbers follow the author's prepublication manuscript, whose preface is dated January 2018. The [author's page](https://cs.uwaterloo.ca/~watrous/TQI/) provides the manuscript and errata. See [front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf), [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), and [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).

## Targeted reading

| Concept | Watrous section | Use in this project |
| --- | --- | --- |
| Tensor products, operators and the spectral theorem | §§1.1.1–1.1.3 | Organize the program into Hamming-weight eigenspaces and express a subspace contraction |
| Probability | §1.2.2 | Interpret a distribution of charges and condition on a lost subsystem |
| States, reductions and purifications | §§2.1.2–2.1.3 | Describe the surviving program and the data's inaccessible reference |
| Channels, Choi matrices and Kraus representations | §§2.2.1–2.2.3 | Express the exact accepted operation and control what each Kraus term can do |
| Measurements and outcomes | §§2.3.1–2.3.2 | Interpret the success flag and complete the instrument with a failure branch |
| Quantum state discrimination | §3.1 | Compare exact gate retrieval with exact marked-address identification |

Watrous supplies the operator and channel language. The integer-phase Fourier argument, sampling calculation and intact-block design are developed in the [project's proof](../science/proof.md). The [related work](../references/RELATED_WORK.md) describes the inherited phase-gate storage method and distinguishes the exact delayed-data task from metrology and covariant recovery.

## An exact accepted operation

Watrous writes an adjoint as a star and writes a column vector as an ordinary vector. Here kets denote vectors, and a dagger denotes the adjoint. His Choi convention places the output factor first. The unnormalized Choi operator of a unitary channel is the outer product of the vectorized unitary with itself, so it has rank one. An accepted completely positive operation has Kraus operators $`K_a`$ with $`\sum_a K_a^\dagger K_a\preceq I`$. Its output trace is the probability of the success flag. A failure branch completes the instrument.

For a loss pattern $`S`$ and phase $`\phi`$, the accepted map on the late data equals a scalar $`p_S(\phi)`$ times the channel of $`U_\phi^{\otimes k}`$. Equality is on all operators on the data register. Tensoring both sides with the identity on an external reference extends the equality to entangled inputs. Testing the diagonal action on basis states would leave the relative phase untested.

If an accepted Choi operator is a positive sum with rank one, each nonzero summand has support on that same line. This fact applies to the terms from different decoder Kraus operators. It also applies to any decomposition of a mixed surviving program: whenever a component succeeds, its induced accepted map implements the same gate.

## From charge to a programmable phase

One use of $`U_\phi=\mathrm{diag}(1,e^{i\phi})`$ on an occupied probe contributes a factor $`e^{i\phi}`$. An $`N`$-probe program therefore has phase factor $`e^{im\phi}`$ in each orthogonal component of total Hamming weight $`m`$. Let $`w_m`$ denote the squared norm of that component. Keeping their coherent superposition matters because replacing it with the probability vector would remove the phase.

The late data require factor $`e^{i\ell\phi}`$ on their charge-$`\ell`$ subspace, for each $`\ell`$ from $`0`$ to $`k`$. Fix a retrieval label $`j`$. On data of charge $`\ell`$, take the program component with charge $`j+\ell`$. Its phase factors as

```math
e^{i(j+\ell)\phi}=e^{ij\phi}e^{i\ell\phi}.
```

When the filter balances the amplitudes across all data charges, the first factor is global on the accepted branch. Measuring $`j`$ then preserves the relative phases between data charges. Each $`j`$ spends at most the smallest population among the required consecutive program charges. The matching retrieval uses that amount, and the Fourier converse shows that any exact retriever has the same limit on a pure program. See the [worked example](WORKED_EXAMPLE.md) for an explicit four-label instrument.

## From a lost subsystem to the resource law

Partial trace can be calculated by expanding the program in a computational basis of the lost probes. The expansion gives a mixture of survivor programs labeled by the lost bit string. The receiver sees the positions only. For the converse the lost string is a mathematical conditioning variable. It gives a sample of the program's original charge and limits the average spread of the remaining charge. The exact filter needs probability spread across consecutive charges, so a small spread forces failure.

The construction takes a complementary route. A uniform superposition over one string of each possible weight provides a flat charge profile within each block. Every affected block can be discarded using the position flags. Intact blocks remain pure and independent across blocks, and their charge distributions convolve. The resulting spread supports enough overlapping charge windows to match the failure lower bound in order.

## From the Choi condition to the maximal-batch filter

Revisit §§1.1.3, 2.1.3 and 2.2.2. With one loss and as many data qubits as survivors, the lowest and highest data charges together force the scalar multiplying the target unitary to be constant in the unknown phase. For each data charge the two erased-bit components give two program vectors, with a two-by-two Gram matrix. The same operator must be dominated by every one of these matrices. Its trace is the accepted probability. This is the contraction argument of §2.2.2 applied to a pair of program directions instead of a single direction.

Use [M30](MILESTONES.md#m30-the-complete-loss-and-batch-law) and the [maximal-batch proof](../science/maximal-batch.md) to see why the extreme charges fix the allowed ray. The graph probe makes the extreme rays agree and gives a small overlap between the two hidden branch directions elsewhere. The [circuit](../science/implementation.md#retrieve-the-maximal-batch-after-one-erasure) uncomputes the data-weight counter before reading out success, so it preserves coherences between charges.

## Use several charge shifts

Keep the same Choi argument and take Fourier coefficients of the scalar multiplying the target unitary. For a fixed shift, the Gram inequalities say that one prescribed response to the two hidden branch vectors is a contraction at every charge in the window. At a fixed data weight, different shifts use orthogonal program charges and leave orthogonal shift labels. This direct sum is a contraction. The shift persists as a legal environment record because it takes the same value across the data weights in that branch.

In the [near-maximal proof](../science/near-maximal-batch.md), distinguish the erased bit in the mathematical expansion from the shift recorded by the apparatus. Use the [eight-call example](WORKED_EXAMPLE.md#six-gates-from-eight-calls) to match the weight pairs across the two shifts. Then explain why eliminating a few extreme shifts lets the encoder spend less probability on tail charges.

## Compare the flagged search task

Use §2.1.3 to expand the erased port in its address basis, then apply §3.1 to the resulting density operators for two different marks. Express the overlap of those operators as a sum of squared overlaps between all pairs of hidden branches. Compare this with the rank-one Choi argument in §2.2.2, which controls every accepted branch of a single target gate.

In [flagged marked-address search](../science/flagged-search.md), identify where the protected register enters each hidden-branch inner product. Explain why certain classical outputs and coherent recovery of a superposition impose different conditions on the erased port. Use [M17](MILESTONES.md#m17-the-mixed-survivor-program) for the shared reduction and [M29](MILESTONES.md#m29-implementation-attribution-and-limits) for the resource comparison.

Follow the [30 milestones](MILESTONES.md) for the dependency order, the [worked example](WORKED_EXAMPLE.md) for a finite run, or the [science index](../science/README.md) for the exact statements and resource accounting.

## More than one unobserved bit

Use §§2.1.3 and 2.2.2 to expand the partial trace into four hidden strings after two losses. For a given data charge, each string produces a different program vector. A common contraction must give each hidden string the same response across **all data charges**. Its response may depend on the hidden string. This distinction explains why no measurement of the erased bits is needed. In the [fourteen-gate example](WORKED_EXAMPLE.md#fourteen-gates-after-two-losses), track the zero-charge and full-charge data components of a superposition entangled with a reference through the same filter.

At three losses, list each hidden string's number of ones and zeros. At least one of these counts reaches two. Relate this observation to the two charge endpoints in the [fixed-loss proof](../science/fixed-loss.md#the-information-in-the-lost-string).

## From a partial trace to a measured success flag

Use §§1.2.2, 2.1.3 and 2.3.1–2.3.2 in the [two-label calculation](WORKED_EXAMPLE.md#two-label-qubits). First count the layouts that avoid a fixed pair of erased positions. Then expand the lost subsystem in its computational basis. For either passing string, trace the controlled bras on data weights one and fourteen. Identify the sole measured bit and explain why the same output label is required on both weights.

For [growing loss](../science/growing-loss.md), replace the pair by a sample of $`t`$ sites. Show that all $`q`$ marked sites enter this sample with probability $`\binom tq/\binom Nq`$. Apply the result separately to ones and zeros. The smaller endpoint population bounds each hidden response. Comparing their geometric mean with fair product probes explains why entangling the preparation helps so little when very few probes survive.

## Which averages can the loss selector exploit?

Use Section 1.2.2 to compare first averaging success over preparation labels at each fixed loss pattern with first minimizing over patterns at each label. In the [two-label experiment](WORKED_EXAMPLE.md#two-label-qubits), a fixed erased pair misses both labels with probability $`91/120`$. If the selector knows where the labels are, one targeted erasure suffices to force rejection of that design.

Revisit Sections 2.1.3 and 2.2.2 for the [visible-layout proof](../science/visible-layout.md). Purify one fixed mixed probe and index the hidden columns by the erased bits and purification basis. For each hidden column, the accepted scalar must be the same at all charges. The scalar may change between columns. Use that freedom to choose a different survivor charge in each column when bounding the population of one total-weight layer. This is a proof technique, with no measurement of lost bits by the decoder.

Finally use Sections 2.3.1–2.3.2 to check the [four-call filter](WORKED_EXAMPLE.md#four-calls-with-a-visible-layout). Verify that the selected unit rows act on orthogonal data sectors but leave a single success flag. Explain why preserving a record of the data weight would destroy the coherence in the example.

## Reading the square-root success law

Use Watrous §1.2.2 for the conditional probability distinction in [the converse](../science/gaussian-window.md). A hypothetical measurement of the erased sites gives an observer a sample of the original bits. Holding the full charge fixed makes the erased count hypergeometric even for a probe with highly unequal amplitudes inside that charge. This averaging statement needs a uniformly sampled loss pattern. The actual guarantee is worst-pattern because an average upper bound on success also bounds the minimum.

Return to §§2.2–2.3 to interpret the receiver. Distinct erased strings usually give nonorthogonal surviving states. A trace-decreasing operation can separate linearly independent columns exactly. The reciprocal of its norm before rescaling determines how much amplitude can be kept. The [eight-query example](WORKED_EXAMPLE.md#separating-two-hidden-strings) makes that rescaling visible. The simultaneous norm bound and the limiting normal overlap are derived in the project.

## Why the erased word matters

For [two erased qutrits](../science/three-level-filter.md#eight-queries-and-two-erased-positions), use §2.1.3 to write separate terms for the lost words 01 and 10. Both remove the same phase factor. At survivor counts (3,1,2) their normalized columns have inner product 1/3. Using an overlap with one column as a measurement would therefore also respond to the other.

Revisit §§2.2.2 and 2.3.1. Multiply the full list of overlaps by the inverse Gram matrix and scale the result to a contraction. Which output register can be measured immediately? The recovered word can be read because it labels a term of the partial trace. The surviving counts must stay coherent until the receiver subtracts the data-dependent shift. Test this distinction on a superposition of data words 00 and 11. A recorded count would distinguish the two contributions that should end at a common shift.

## The failure cost of one lost probe

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, §§2.1–2.3. Average the missing bit over all positions at fixed charge. Explain why the two conditional profiles cannot both equal the lossless profile. Then follow the [joint argument](../science/erased-program.md).
