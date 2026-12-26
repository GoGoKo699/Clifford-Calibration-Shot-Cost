# Related work and attribution

[Scientific account](../science/README.md) · [Learning guide](../learning/README.md) · [Bibliography](sources.bib)

## Exact interpolation and statistical prediction

Ruiqi Zhang and colleagues, [Learning Target-Equivalent Noise Channels with Applications in Hamiltonian Simulation](https://arxiv.org/pdf/2612.16668v1), give the model in equations 1–8 and the exact implication in Theorem 1(i). Appendix B, especially equations B2–B7, gives the signed grid decomposition used in the [estimator](../science/estimator.md) and the [extension to exceptional angles](../science/decoder.md). Their finite-shot examples concern particular circuits. Exact interpolation alone gives no small worst-case variance bound.

Here the known ideal circuit and an unknown fault law determine a **noisy** target mean. The character estimator reorganizes interpolation by possible faults. The lower bound uses independent local errors, one varying rate and a single public choice of logical bit that remains hard even with every final qubit. These are worst-case statements. They do not diagnose the performance of the experiments in that paper.

[Strikis et al.](https://arxiv.org/abs/2005.07601) learn compensation strategies using classically tractable variants. [Czarnik et al.](https://arxiv.org/abs/2005.10189) fit noisy-to-ideal relationships using near-Clifford training, and [Zhang et al.](https://arxiv.org/abs/2412.09518) study small perturbations of Clifford circuits. [Scavino](https://arxiv.org/abs/2606.21686) analyzes finite-shot mean-square errors of specific mitigation methods. A bound for one regression method would not cover all measurements and estimators in the [present experiment](../science/model.md).

## Other kinds of access

[Flammia’s ACES](https://arxiv.org/abs/2108.05803) uses designed collections of circuits to learn gate error rates. [Chen et al.](https://arxiv.org/abs/2206.06362) study which Pauli noise parameters are identifiable, with later work on [self-consistent gate-set learning](https://arxiv.org/abs/2410.03906) and [the impact of gauge freedom on predictions](https://arxiv.org/abs/2505.22629). Here the grid fixes the entire circuit apart from independent angle choices. In particular the learner cannot isolate the first unknown flip. Our examples are identifiable at infinite precision.

The lower bounds of [Takagi, Tajima and Gu](https://arxiv.org/abs/2208.09178) and [Quek et al.](https://arxiv.org/abs/2210.11505) concern the cost of recovering ideal information from noisy computations. We use the familiar connection to distinguishability in the opposite experimental arrangement. The target itself is noisy, and running it directly would make estimation easy.

Related analyses address [logical failure under restricted fault labels](https://github.com/GoGoKo699/Logical-Error-Calibration-Threshold/blob/d5ef8ce7acfeaf32cdc97c4376fb112ad22bd39a/science/sampling.md), [learning a later-requested Pauli correlation with limited side memory](https://github.com/GoGoKo699/Pauli-Learning-Memory-Thresholds/blob/3db23786e51112814b41bf0dc06a515bd418cfeb/science/coherent_memory.md) and [certification with noisy local reports](https://github.com/GoGoKo699/Noisy-Local-Certification/blob/1cc7585e970647aa32cf13e05e077456b0649d54/science/model-and-results.md). The present learner has unrestricted joint readout, a known observable and no need to infer an unknown support. The restriction is the family of circuits that can be run.

## Ingredients used in the proofs

- Ryan O’Donnell, [Analysis of Boolean Functions](https://arxiv.org/pdf/2105.10386), corrected 2021 edition, sections 1.2–1.5 and 2.4. See the [reading bridge](../learning/README.md) for normalization, signs and noise.
- Michael Sipser and Daniel Spielman, [Expander Codes](https://cs.yale.edu/homes/spielman/Research/expanders.html), Theorem 19, restated as Theorem 1 of Gilles Zémor’s [On Expander Codes](https://courses.grainger.illinois.edu/cs598sgt/sp2015/zemor.pdf). The [coding proof](../science/coding.md) uses the high-rate, logarithmic-depth guarantee and includes a direct random-matching argument with alternating local replacements. See also Spielman’s [linear-time construction](https://cs.yale.edu/homes/spielman/Research/ITsuperc.pdf) for the distinction between sequential work and circuit size.
- Farid Ablayev, Cristopher Moore and Chris Pollett, [Quantum and Stochastic Branching Programs of Bounded Width](https://arxiv.org/abs/quant-ph/0201139v2). One-qubit programs for logarithmic-depth Boolean computation are an established idea. The [explicit commutator](../science/decoder.md) keeps the data wires as controls even when the angle slots are independently replaced.
- Jop Briët and colleagues, [Noisy decoding by shallow circuits with parities](https://arxiv.org/abs/2302.02870), study restricted decoding circuits and recovery of messages. In the [record problem](../science/record.md) the observer can perform unlimited computation on a later noisy word and an earlier parity. The conclusion concerns one bit that is publicly specified in advance.
