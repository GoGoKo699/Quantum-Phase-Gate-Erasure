# Related work

## Exact storage and gate replication

Sedlák and Ziman give the optimal lossless $`N`$-to-one probabilistic storage and retrieval of an unknown qubit phase gate. Their optimum $`N/(N+1)`$ and uniform charge program are the lossless single-gate benchmark. The coherent charge-shift receiver used here extends that construction to a batch and an arbitrary pure charge distribution. The new storage question is robustness to unknown physical loss positions before the decoder can compress the program. It requires one probe design to serve all patterns. [Sedlák and Ziman, *Phys. Rev. A* **102**, 032618 (2020)](https://doi.org/10.1103/PhysRevA.102.032618)

Pavličko and Ziman analyze a lossless-optimal retrieval device with its queried channels independently replaced by depolarizing or dephasing mixtures. Their successful output can retain phase noise. Here all calls are ideal, the erasures act on the already-queried probes, positions are known and the accepted output is an exact noiseless channel. An algebraic decomposition of noise without access to its realization cannot supply the erasure flag. [Pavličko and Ziman, *Phys. Rev. A* **106**, 052416 (2022)](https://arxiv.org/abs/2211.07079)

Dür, Sekatski and Skotiniotis replicate phase rotations approximately by handling the typical charge sectors of the desired operation. Their full article discusses the extreme-charge coherence of a GHZ state as a limitation on worst-case quality. Sekatski and coauthors extend channel cloning to noisy phase gates with approximate output. Exact application to the whole batch, including any superposition of its extreme charges, is the guarantee used here. [Dür, Sekatski and Skotiniotis, *Phys. Rev. Lett.* **114**, 120503 (2015)](https://arxiv.org/abs/1410.6008) · [Sekatski et al., arXiv:2509.08059](https://arxiv.org/abs/2509.08059)

## Lossy metrology and erasure correction

Phase-estimation work identifies the effect of loss on available number fluctuations. The conditional-variance bound here uses the same underlying leakage of excitation information. The task output is a quantum channel, and the proof must bound the probability of an exact successful branch, rather than a mean estimation error. The proof uses Fourier matching on the data charge range to connect charge concentration to this probability. [Demkowicz-Dobrzański et al., *Phys. Rev. A* **80**, 013825 (2009)](https://doi.org/10.1103/PhysRevA.80.013825)

Covariant Erasure Yield encodes a data qubit supplied before loss into two adjacent charge sectors, then recovers its entire state exactly on success. Its converse uses the erased charges to distinguish the two encoded sectors. Encoding a known superposition in such a code would supply a single program token. Delayed exact application at success approaching one requires a broader charge resource. Here the conditional spread of that resource controls an arbitrary batch of later-supplied data. [Covariant Erasure Yield, model and proof at the inspected revision](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/c51e759e502d272381c7694732bfa324955ba395/science/model.md)

## Circuits for the maximal batch

Bärtschi and Eidenbenz construct a unitary that maps every ordered bit string to its corresponding Dicke state. By linearity, one application prepares a coherent superposition of Dicke states from its ordered-string version. Inverting it on separate groups compresses their weights coherently. [Bärtschi and Eidenbenz, FCT 2019](https://arxiv.org/abs/1904.07358)

The graph circuit uses the controlled-Z rule for a qubit conditioned on its computational-basis value. A one on that qubit supplies a Z on each neighbor after undoing edges among survivors, as in graph-state measurement rules. Here the erased outcome is hidden and the initial superposition has nonuniform charge weights. The same data-controlled row matches both erased-bit components. [Hein, Eisert, and Briegel, *Phys. Rev. A* **69**, 062311 (2004)](https://doi.org/10.1103/PhysRevA.69.062311)

The [maximal-batch proof](../science/maximal-batch.md) uses the full range of survivor charges to match the two hidden branches and obtain the sharp success law. The general minimax failure law, the intact-block design and the finite product-probe comparison are in the [main proof](../science/proof.md). The [bibliography](references.bib) lists the starting sources.
