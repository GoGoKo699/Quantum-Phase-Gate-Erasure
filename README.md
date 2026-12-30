# Quantum Phase Gate Erasure

**Can a quantum program retain an unknown phase gate after some of its probes are lost?** The data arrive after the queries and the loss. The decoder sees which probes were erased and announces success or failure. On success it applies the exact phase gate to the entire data batch, including data entangled with an external reference.

Prepare independent blocks of entangled probes in uniform superpositions over their excitation numbers. An unknown gate call on each probe writes its phase into that superposition. Discard blocks touched by an erasure and combine the intact blocks coherently. The decoder uses the surviving excitation numbers to apply the gate and herald exactness. When every survivor must supply a gate, a second design uses a few of the queried qubits to label a superposition of excitation numbers.

## Main results

The default guarantee holds for every erased set chosen independently of the preparation's shared random labels. The [visible-layout result](science/visible-layout.md) lets the selector see the labels first.

With $`N`$ parallel queries, any $`t`$ flagged erasures, and $`k`$ delayed data qubits, the smallest worst-case failure probability satisfies

```math
f^*_{N,t,k}=\Theta\!\left(\min\!\left\{1,
  \frac{k}{1+\sqrt{N(N-t)/(t+1)}}\right\}\right).
```

The constants are uniform over the budgets. For one gate and $`t\le N/4`$, this is of order $`\sqrt{t+1}/N`$. Exact success has positive probability precisely when $`k\le N-t`$. In the lossless case the success probability is exactly $`(1-k/(N+1))_+`$.

### The success curve for square-root batches

Suppose $`t/N\to\tau`$ with $`0\lt\tau\lt1/2`$ and $`k/\sqrt N\to\kappa>0`$. The best probability of exact success tends to

```math
2\Phi\!\left(-\kappa\sqrt{\frac{\tau}{1-\tau}}\right),
```

where $`\Phi`$ is the standard normal distribution function. For one quarter of the probes lost and a batch of about $`\sqrt N`$ gates, this gives **56.4%** success, compared with **24.8%** for optimal product probes.

One fixed probe puts equal probability on a broad band of total charges and uses signs to distinguish the hidden strings after erasure. A contraction on the survivors separates the strings exactly on success. No lost bit is supplied. The [proof and matching converse](science/gaussian-window.md) apply to every erasure pattern. The sign construction allows exponential control cost. [Eight-query example](learning/WORKED_EXAMPLE.md#separating-two-hidden-strings)

### A level pair chosen after erasure

For a diagonal **qutrit** gate, lose a quarter of the probes and only then choose two levels for the whole batch. The best limiting success for $`k/\sqrt N\to\kappa>0`$ is

```math
\max\left\{2\Phi(-\kappa/\sqrt2),\;
  \frac23\Phi(-\kappa/\sqrt3)\right\}.
```

At κ ≈ 3.3642750776 the optimum switches from equal occupations to a uniform choice of one binary pair. [Late Choice Phase Gates](https://github.com/GoGoKo699/Late-Choice-Phase-Gates) gives the [common upper bound and the optimization](https://github.com/GoGoKo699/Late-Choice-Phase-Gates/blob/40dd0e880af8ba926048639f61b59cea46c44dab/science/quarter-loss.md). The [three-level construction](science/three-level-filter.md) here uses one fixed probe. Its filter separates all compatible lost words from the surviving systems alone, even words with the same counts. For [eight calls with two losses](science/three-level-filter.md#eight-queries-and-two-erased-positions) a finite example succeeds with probability 1/63 for two output gates on every requested pair.

### Batches near the survivor count

With one flagged erasure and the full batch $`k=N-1`$, the optimal success probability is asymptotic to $`1/(N\ln N)`$. Product probes achieve exactly $`2^{-(N-1)}`$. The [maximal-batch proof](science/maximal-batch.md) derives the leading constant from the charge weights that must survive either value of the erased bit.

For $`k=N-1-s`$ with $`s=o(N)`$, the optimal success after one flagged loss is asymptotic to $`(s+1)/(N\ln[N/(s+1)])`$. A graph probe with truncated charge weights and a filter for several charge shifts attains the law. Every product preparation has at most $`\exp[-N\ln 2+o(N)]`$ success. [Near-maximal batch](science/near-maximal-batch.md)

**Using every survivor.** Two flagged losses leave the same leading success $`1/(N\ln N)`$ as one. For fixed $`t\ge3`$ the success is of order $`N^{-\lceil t/2\rceil}`$. When $`t/N\to\tau`$ with $`0\lt\tau\lt1`$, the optimum $`p^\star`$ has the exact exponential rate

```math
\lim_{N\to\infty}\frac{-\ln p^\star}{N}
=H(\tau/2)-\tau\ln2,
```

where $`H`$ is binary entropy in nats. This beats product probes exponentially. At the other extreme, with only $`o(\sqrt N)`$ survivors, the ratio of the optimum to fair-product success tends to one.

The [proof for growing loss](science/growing-loss.md) also gives constant-factor bounds through $`t=O(N/\ln N)`$ for $`t\ge3`$. The [label circuit](science/implementation.md#use-queried-qubits-as-labels) uses $`O(N^2)`$ known gates. Every label qubit is queried and exposed to erasure. The [graph circuit](science/fixed-loss.md) gives an alternative for fixed losses.

### If the selector sees the layout

Request $`n=N-t`$ exact gates and reveal all shared preparation labels before choosing the losses. For $`n\le t+1`$, every fixed probe with positive success on all patterns must be a pure product. The optimum is $`2^{-n}`$. **Entanglement helps exactly when at least two more probes survive than are lost.** A fixed superposition of strings within $`t`$ bit flips of an initial run of ones beats product probes on every pattern in this regime. The receiver coherently selects a surviving prefix by data weight and heralds the joint gate.

For $`t/N\to\tau`$ the visible-layout exponent is $`H(\min\{\tau,1/2\})-\tau\ln2`$ in nats per probe. This makes success exponentially smaller than with independent layouts at every fixed loss fraction strictly between zero and one. Within $`o(\sqrt N)`$ sites of equal survivor and loss counts, the ratio to product success tends to one. The [proof](science/visible-layout.md) gives both finite bounds and a sharper four-call receiver.

### Finite examples

| Case | Exact accepted operation |
| --- | --- |
| Four queries, one erased probe selected after seeing the layout, three output gates | A fixed twelve-string probe achieves the exact optimum $`1/6`$. Product probes achieve $`1/8`$. |
| Ten queries, one arbitrary erased probe, two output gates | Two five-probe blocks achieve $`p=2/3`$ on every erasure pattern. |
| Same budgets with product probes | Every product-probe strategy has $`p\le 84883/131072\approx64.76\%`$ in the worst case, even with joint decoding. |
| Eight queries, one arbitrary erased probe, seven output gates | The graph circuit succeeds with probability $`15/383`$. Product probes achieve at most $`1/128`$. |
| Eight queries, one arbitrary erased probe, six output gates | Two graph shifts give success $`30/383`$. Product probes give at most $`\sqrt{14}/64`$. |
| Sixteen queries, any two erased probes, fourteen output gates | Two label qubits give $`21021/1534073`$ for each fixed pair, including all failed layouts. Product probes attain at most $`1/16384`$. |
| Eight queries, one arbitrary erasure, two output gates | A signed probe on charges two through six gives 1/5 with a filter that separates the erased-bit branches. This illustrates the filter, without claiming finite optimality. |
| General budgets | The intact-block decoder attains the optimal worst-case failure order. |

## Run the storage and retrieval circuit

1. **Prepare and query the probes before the data arrive.** Choose a block length using the [layout for the query and loss budgets](science/proof.md#construction-that-attains-the-order). In each block, use the [known rotation sequence](science/implementation.md#prepare-and-select-the-blocks) to make an equal superposition of strings with a run of ones followed by zeros, one string per possible weight. Put any leftover probes in zero and apply the supplied unknown phase gate once to every probe in one parallel layer.
2. **Keep the intact blocks.** After the position flags arrive, discard each block touched by loss. Reversibly convert each intact block to its binary weight label. Compute the total program charge, then erase the individual labels coherently using the inverse of the known preparation for tuples of that charge. The [tuple-count table](science/implementation.md#compress-the-block-charges) supplies the rotation parameters.
3. **Apply the gate to the delayed data and herald success.** Compute the data batch's Hamming weight coherently, subtract it from the program charge, and apply the [specified flag rotation](science/implementation.md#apply-and-herald-the-gate) for the resulting shift. Uncompute the weight and measure the flag and shifted charge. On flag one, return the entire data batch with the phase gate applied exactly, including when the input shares entanglement with a reference. Flag zero means failure. This block layout always rejects if the batch exceeds the total number of probes in intact blocks.

Count all initial phase calls, including padding and probes later discarded. The circuit uses no protected stored register or later phase calls. The [resource account](science/implementation.md#apply-and-herald-the-gate) gives the exact success probability and the known gate and workspace costs. A finite gate set may change the accepted operation through rotation approximation.

## Run the maximal-batch circuit

For one flagged erasure and $`N-1`$ data qubits, prepare the [weighted Dicke superposition](science/maximal-batch.md#a-probe-that-attains-the-leading-constant), apply controlled-Z gates along the specified graph, and call the unknown gate once per probe. After the flag arrives, undo the edges among survivors. Compress the weights of the erased vertex's two survivor groups, its neighbors and its nonneighbors, with inverse Dicke transforms. Use the late data's weight as a coherent control for the common filter, uncompute the weight and measure the success flag. On success, return all the data qubits. The [circuit account](science/implementation.md#retrieve-the-maximal-batch-after-one-erasure) gives the known rotations and gate cost.

For a near-maximal batch, the [multi-shift circuit](science/implementation.md#retrieve-a-near-maximal-batch) keeps the difference between the program charge and the data charge and erases the original charge labels before reading success. This preserves data coherences across charges while retaining several accepted shifts.

For two losses, reserve two **ordinary query sites** chosen uniformly at random. Label the extreme data weights by $`00`$ and $`11`$ and alternate $`01`$ and $`10`$ on the interior weights. Entangle each label with a Dicke state on the other query sites. Reject if either label site is erased. Otherwise the data weight controls a joint test of the label and the surviving Dicke state. The same test amplitude survives for each data weight exactly when one of the two lost bits was occupied. [Work through the two labels](learning/WORKED_EXAMPLE.md#two-label-qubits).

## Read the science

| Question | Start here |
| --- | --- |
| When do the queries, erasures and data arrival happen? | [Operational model](science/model.md) |
| Why can intact blocks implement the exact joint gate? | [Construction and converse](science/proof.md) |
| What fraction of square-root batches can be retrieved exactly? | [Sharp success curve and product limit](science/gaussian-window.md) |
| What is the success law when the batch uses all surviving charges? | [Maximal batch after one erasure](science/maximal-batch.md) |
| What changes when the batch is slightly smaller? | [Near-maximal batch and product benchmark](science/near-maximal-batch.md) |
| What changes with a second, third or fourth lost probe at full batch size? | [Success for fixed loss counts](science/fixed-loss.md) |
| How fast does full-batch success vanish as losses grow? | [Queried labels and the exact exponential rate](science/growing-loss.md) |
| What changes when the selector sees the preparation labels? | [Product threshold and visible-layout exponent](science/visible-layout.md) |
| How do known gates implement the receiver? | [Circuit and resource account](science/implementation.md) |
| Which ideas come from phase storage and lossy metrology? | [Related work](references/RELATED_WORK.md) |
| How do I reproduce the finite cases? | [Verification](verification/README.md) |

The [science index](science/README.md) connects the results and their limits.

<a id="sister-project"></a>

## Related work on flagged marked-set search

[Quantum Parallel Marked Set](https://github.com/GoGoKo699/Quantum-Parallel-Marked-Set/blob/main/science/flagged-erasure.md) applies the same flagged-loss reduction to exact identification of a marked address. With five addresses and three parallel calls, a protected qutrit enables exact identification after one arbitrary port erasure and is optimal for coherent recovery of the queried-state span. Whether a qubit suffices for classical identification remains open. [Compare the two tasks](science/flagged-search.md).

## Learn the result

The educational anchor is John Watrous, *The Theory of Quantum Information* (2018). Start with the [Watrous bridge](learning/WATROUS_BRIDGE.md), follow the [ten-query experiment](learning/WORKED_EXAMPLE.md) or the [four-call receiver](learning/WORKED_EXAMPLE.md#four-calls-with-a-visible-layout), or use the [30-milestone map](learning/MILESTONES.md).

## The failure cost of one lost probe

Erasing one arbitrary probe raises the leading one-qubit failure constant strictly above π. Even revealing the erased bit for the converse leaves a lower bound of 3.17246 to five decimal places.

[Derivation](science/erased-program.md) · [One-Qubit-Phase-Program](https://github.com/GoGoKo699/One-Qubit-Phase-Program)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
