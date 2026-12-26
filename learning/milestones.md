# Thirty milestones in Clifford calibration

The first 12 milestones bring together three prerequisites for the problem. They cover circuit responses, probability on bit strings and the information available in a shot. The remaining 18 trace the scientific argument. More space goes to the lower bound because it must construct a physical circuit **and** control every allowed way of observing it.

Each question names a target. The second paragraph gives its prerequisites, its role in the argument and the relevant sources. Section numbers refer to O’Donnell’s [*Analysis of Boolean Functions*](https://arxiv.org/pdf/2105.10386). The [reading bridge](README.md) translates the notation and works through two examples. The [science index](../science/README.md) leads to the full proofs.

## Background and preliminaries

### M01 · What is a single shot estimating?

Distinguish the observed sign, the conditional mean g(x) for one fixed fault string x, and the noisy target mean averaged over fresh fault strings. A sign can fluctuate even with the faults held fixed.

Start with the [one-qubit example](README.md) and the [shot model](../science/model.md). This distinction separates the known circuit response from the unknown fault law.

### M02 · How can a fault change a Pauli sign?

Propagate the measured Pauli backwards through Clifford gates. A Pauli fault that anticommutes with the propagated observable reverses its sign. Two reversals cancel. The known stabilizer input fixes the remaining expectation to zero or a sign.

Given M01, this identifies the local physical rule behind a [Clifford response](../science/estimator.md) and explains why only the parity of selected faults matters.

### M03 · How does a mask encode a parity?

Represent a subset of fault positions by a binary mask a. A character `χ_a(x)` is positive for even overlap and negative for odd overlap. Multiplying two characters adds their masks modulo two.

Use M02 and [§§1.2–1.3](https://arxiv.org/pdf/2105.10386#page=20) to translate sign propagation into the language of the [estimator](../science/estimator.md).

### M04 · Why can parities describe a general response?

A nonconstant character averages to zero on uniform strings by pairing strings that differ in one selected position. Hence distinct characters are orthogonal. There are as many of them as strings, so they form a basis even for real-valued responses.

M03 supplies the product rule. [§§1.3–1.4](https://arxiv.org/pdf/2105.10386#page=23) give the projection and Parseval identities used in both the [upper](../science/estimator.md) and [lower](../science/record.md) bounds.

### M05 · Which average uses the device noise?

Compute a response coefficient under uniform counting. Average a character under the physical law to get its bias. The first quantity is known from the circuit. Only the second depends on the unknown law.

Combine M01 and M04 with [§1.5](https://arxiv.org/pdf/2105.10386#page=28). This explains why the [upper bound](../science/estimator.md) can accommodate correlations within a shot when the joint law stays fixed across settings.

### M06 · What information does the angle grid preserve?

Resolve a Pauli observable into parts commuting and anticommuting with a rotation generator. The angle enters through 1, cosine and sine. Values at 0, π/2 and π already determine all three coefficients for one angle.

Use M02 and the [rotation model](../science/model.md). Independent angle choices let the [interpolation argument](../science/estimator.md) repeat this step across the circuit.

### M07 · How can exact reconstruction cost many runs?

An unbiased signed estimate can take large positive and negative values that nearly cancel in the mean. Relate a bound on its magnitude to the number of independent samples needed for additive precision and a specified failure probability.

M01 and M05 give the quantity to estimate. The [sampling bound](../science/estimator.md) makes the scale of the signed terms relevant even when reconstruction is exact.

### M08 · How does bit noise affect a parity?

An independent flip with probability p multiplies the expected sign by `1−2p`. Products of independent signs multiply these factors. Two successive independent flips with probabilities p and q have net flip probability `t(q) = p + q − 2pq`.

From M03 and [§2.4](https://arxiv.org/pdf/2105.10386#page=53), connect a single sign to the two noise stages in the [coded circuit](../science/coding.md).

### M09 · How many likely error strings are there?

For n independent flips at fixed probability t, typical strings have mass near `2^(−n h₂(t))` on the exponential scale. Here h₂ is binary entropy in bits. The capacity of the binary symmetric channel is `C(t) = 1 − h₂(t)` bits per use.

M08 makes the net channel explicit. Entropy sets both a [rate for decoding](../science/coding.md) and a [bound on the mass of a typical word](../science/record.md).

### M10 · Why does the depth of a decoder matter?

A binary linear code sends k message bits to n data bits at rate k/n. Reliability concerns whether a decoder can recover the whole message. Depth concerns whether the circuit can implement the required decision efficiently.

Build on M09. A bounded fan-in, logarithmic-depth decision circuit unfolds into a polynomial-size formula, linking the [code requirement](../science/coding.md) to the [one-qubit implementation](../science/decoder.md).

### M11 · What would rule out every possible measurement?

A single small Pauli bias controls one observable. The total variation distance between two classical laws bounds the distinguishing advantage for any event. Trace distance plays this role for quantum outputs. Preparing states from a classical record cannot increase distinguishability.

Return to M01 and M07. The [full-output argument](../science/decoder.md) needs a bound on a complete [record](../science/record.md) to cover measurements chosen by the observer.

### M12 · What must the two bounds establish?

State the task with a known circuit, M possible faults including known-rate slots, a fixed unknown noise law in the stated class and fresh matched executions. An upper bound needs a prediction rule for all instances. A worst-case lower bound needs a pair of instances with separated targets that every allowed experiment struggles to distinguish.

Combine M05–M07 and M10–M11 in the [formal question](../science/model.md). Count shots separately from offline computation. Direct target trials, intermediate access and coherent queries to settings would change this experiment.

## Narrative and innovation

### M13 · Where is the experiment for a needed coefficient?

Project the angle-dependent response onto a fixed fault character. A projection that vanishes at every grid point vanishes everywhere by interpolation. Thus each nonzero target coefficient has a grid setting where the conditional response is that character up to sign.

Combine M02, M04, M06 and M12. The [witness argument](../science/estimator.md) turns an existence statement about angles into a way to measure a specific bias.

### M14 · How can one shot sample an entire expansion?

Add the constant coefficient exactly. Sample a nonzero mask in proportion to its coefficient magnitude. Multiply the measured sign by the coefficient sign, the witness sign and the sum B of nonconstant magnitudes. If B is zero the answer is known without shots.

M05, M07 and M13 give unbiasedness and a bound on fluctuations. Parseval from M04 and Cauchy–Schwarz give `B² ≤ 2^M − 1`, yielding the [exponential upper bound](../science/estimator.md) even if the offline search is expensive.

### M15 · Why does a flat spectrum settle only a narrower question?

For even M the sign from a sum of disjoint pairwise bit products has equal-magnitude Walsh coefficients. Two small opposite tilts of the uniform law along its centered response can separate the target while changing each nonconstant parity mean only slightly.

Use M04, M05 and M11 to locate the limits of the [correlated example](../science/estimator.md). It concerns a single Pauli observation under correlated laws. Independent faults and arbitrary output measurements require a different construction.

### M16 · How can the timing of noise separate two experiments?

Encode U as GU. A decoder sees `Y = GU ⊕ F` after independent flips of probability p. The final data are `Z = Y ⊕ N` after further flips of probability q. For two fixed terminal probabilities q₋ < q₊, choose a limiting rate strictly between `C(t(q₊))` and `C(t(q₋))`.

Use M08, M09 and M15 to design the [two stages](../science/coding.md). This choice leaves room for reliable decoding at q₋. Exceeding capacity at q₊ alone says too little about a particular message bit.

### M17 · How can a shallow decoder attain the required reliability?

Choose a high-rate outer expander code that corrects a fixed fraction of errors. Use a sufficiently large constant inner block so its independent block failures rarely exceed that fraction. The concatenation gives exponentially small block error at p and at the lower net flip probability t(q₋).

M10 and M16 set the depth and rate requirements. The [coding proof](../science/coding.md) explains the choice of rates and the [imported expander theorem](../references/README.md) that supplies the outer decoder.

### M18 · How can one unknown flip bias a whole message?

Let b be the output of the unknown flip on zero, with mean sign β. Fill the other message coordinates uniformly in a basis with first coordinate `h·U = b`. Relative to uniform, the message has density `1 + βχ_h(U)` for a fixed nonzero mask h.

M05 and M16 explain how [biasing a parity](../science/coding.md) isolates one varying rate. The mask is public. The two hypotheses differ in the distribution of b.

### M19 · Where do the other random bits come from?

Generate nearly uniform bits from a constant number of independent layers of biased flips and fixed invertible CNOT transformations. Scrambling spreads each nonzero mask. Bounding the sum of squared biases gives exponential closeness to uniform for a suitable fixed choice.

Use M04, M08 and M18 to connect the [physical initialization](../science/coding.md) to the ideal message law with only linearly many fault slots and no extra register revealing the random choices.

### M20 · What if the observer gets the final string and an earlier parity?

For a mask r give the observer `(Z, r·Y)`. For each z, under uniform U define `T_r(z) = E[χ_h(U) χ_r(Y) 1{Z=z}]`. The two possible parity indicators are `(1 ± χ_r(Y))/2`. Their signed masses therefore involve both T₀ and Tᵣ.

M11, M16 and M18 turn a comparison of two biases into the [record problem](../science/record.md). Summing absolute values over z keeps correlations available to an observer.

### M21 · Why are large masks suppressed even with Z visible?

Condition on U. For each selected coordinate, keep the signed contributions at the two final bit values separate. Their absolute values sum to `1 − 2 min(p,q₊)`. Independence multiplies this factor across selected positions.

Use M08 and M20 with the [one-bit calculation](README.md). The [large-mask bound](../science/record.md) is exponentially small for weights above a positive fraction of n and needs both flip probabilities positive.

### M22 · What controls short parities?

Discard an exponentially unlikely tail of net error words. For a fixed r, average the squared signed sums over uniform message masks h. Orthogonality removes cross terms between distinct messages. The cap on each retained word’s mass then gives exponential decay from the strict rate gap.

M04, M09, M16 and M20 supply the [small-mask estimate](../science/record.md). It works even for r = 0, where the product factor in M21 gives no decay.

### M23 · How can one public h work for all settings?

There are at most `2^(n h₂(α))` masks of weight at most αn for small positive α. Choose α and the typicality allowance so their exponent cost fits inside the rate gap. Sum the squared bounds before choosing h, then restore the discarded probability mass.

M21 and M22 give a [simultaneous record bound](../science/record.md) for one nonzero h. Choosing h separately after each experiment would fail to define a single hard circuit.

### M24 · How does the target read the selected bit?

Compute `h·Dec(Y)` on one work qubit with Y as read-only controls. A controlled X reads a bit. A commutator of two subprograms, one conjugated by a T gate, implements AND up to phase after a basis change. Logarithmic depth keeps the expanded program polynomial.

M10, M17 and M23 give a [target decoder](../science/decoder.md) for the chosen h. With classical data, branch phases do not change the output law. The work sign tracks β before terminal data noise.

### M25 · What survives when every rotation is set to a Clifford angle?

For each fixed setting, a work Clifford maps a Pauli axis to another fixed axis. A data-controlled X can only reverse the sign on that axis. The final sign is a known constant times a parity of Y, even when rotation slots are changed independently.

Combine M02, M20 and M24. The [Clifford circuit analysis](../science/decoder.md) shows how the classical record suffices to prepare the entire final state, closing the gap between a parity calculation and full quantum access.

### M26 · Are the two physical devices still hard to distinguish?

Restore the actual initialization on both devices. Its exponentially small variation error stays small under subsequent processing. The two fixed unknown rates give a constant target gap up to exponentially small decoding and preparation errors. Every grid output pair remains exponentially close in trace distance.

M11, M19 and M23–M25 join the [ideal record proof](../science/record.md) to the [physical claim](../science/decoder.md). The construction has M proportional to n even after counting the known noise sources.

### M27 · How many exceptional angles can the argument tolerate?

A rotation channel admits a signed expansion in Clifford choices with absolute coefficient sum at most √2. Applying this at j exceptional slots multiplies the distance bound by at most `2^(j/2)`. For j sublinear in M this retains exponential decay.

Use M06 and M26 in the [interpolation bound](../science/decoder.md). This estimates distinguishability of entire states with a per-shot allowance for exceptions.

### M28 · Can adaptive choices or joint measurements recover the signal?

Replace one fresh response at a time between the two devices. With a classical setting choice, the distance added at each replacement is at most the worst single-shot distance. Subsequent processing, including a joint measurement, cannot increase it.

M11, M12 and M27 yield the [adaptive lower bound](../science/decoder.md). Estimating to less than half the target gap with success at least two thirds would distinguish the pair. If D bounds the per-shot trace distance, N shots must satisfy `ND ≥ 1/3`. This gives an inverse-distance lower bound only.

### M29 · What makes the same architecture easy at q₋?

A grid shot exposes Z. Decode Z at the lower net error probability and evaluate the public parity h. Its mean is exponentially close to the target, so a constant number of shots suffices at fixed precision for large n.

Use M16, M17 and M24 to explain the [comparison and finite example](../science/boundary.md). The code is chosen for two fixed noise values. With q = 0 the observer even recovers Y, while p = 0 removes the first stage of parity suppression.

### M30 · When does exact agreement give a useful statistical guarantee?

Join the universal upper bound to the independent-fault hard family. At fixed sufficiently small additive error and fixed success probability of two thirds, worst-case shot cost grows as `exp(Θ(M))`. Exact grid transfer can coexist with expensive estimation, even with full fresh outputs and sublinear angle exceptions.

Read M12, M14, M15 and M28–M29 together against the [statement](../science/model.md) and [scope](../science/boundary.md). The bounds leave the sharp exponent, practical costs for specific circuits and any shrinking noise window unresolved. The [finite checks](../verification/README.md) illustrate parts of the argument without establishing its asymptotic rate.
