# Science of phase-gate storage under erasure

An intact probe program carries the unknown gate in the relative phase between its excitation sectors. A loss flag identifies physical sites; it does not reveal which excitation was lost. The intact-block construction retains pure survivor blocks. At near-maximal batch sizes after one erasure, the graph probe instead keeps every surviving qubit. It uses orthogonal shift labels to preserve coherence while filtering both hidden loss branches. The converse treats the lost bits as a classical record that narrows how widely charge can be distributed in a conditional survivor state.

| Step | Result |
| --- | --- |
| Define the timing, controls and exact output | [Operational model](model.md) |
| Use a pure program as a gate | [Charge-window receiver and optimality](proof.md) |
| Compare a block design with all encodings | [Achievability, sampling converse and finite separation](proof.md) |
| Determine the limiting exact success at square-root batch size | [Hypergeometric overlap, signed probe and product comparison](gaussian-window.md) |
| Store three phases and request a pair after quarter loss | [Simultaneous filter and eight-query test](three-level-filter.md) |
| Resolve success for one erasure and the maximal batch | [Hidden-branch Gram test and graph probe](maximal-batch.md) |
| Resolve the near-maximal success law | [Several shifts, truncated charge weights and the product benchmark](near-maximal-batch.md) |
| Resolve success with any fixed loss count at full batch width | [Endpoint bounds, graph probe and common filter](fixed-loss.md) |
| Determine the exponential rate and the two-loss constant | [Ordinary labels, Dicke states and growing loss](growing-loss.md) |
| Reveal the random layout before choosing losses | [Exact product threshold, fixed probe and finite bounds](visible-layout.md) |
| Compile the receiver with known gates | [Circuit and resources](implementation.md) |
| Relate exact storage to estimation, replication and recovery | [Related work](../references/RELATED_WORK.md) |
| Compare exact retrieval with identification after loss | [Flagged marked-address search](flagged-search.md) |

A different full-batch design labels each term inside the queried register. It accepts a balanced lost weight without observing any lost bit. Its proof counts every layout and compares with the exact product success across sparse, extensive and nearly complete loss. Exact success is possible when at least as many probes survive as there are output gates; success can still be small in that regime. The [ten-query example](../learning/WORKED_EXAMPLE.md) shows the receiver label and the cancellation of its global phase. The [verification route](../verification/README.md) checks finite algebra and exact examples.
