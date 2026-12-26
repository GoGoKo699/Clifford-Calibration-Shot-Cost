# From a parity measurement to a shot bound

A device can run a circuit at angles that are multiples of π/2. How many fresh runs would it take to predict a Pauli mean at another angle, with the same noise? The answer depends on how much of the target signal survives in the allowed experiments.

[The 30 milestones](milestones.md) trace both bounds. For the exact access rules and quantifiers, start with the [model](../science/model.md). For the proofs, use the [science index](../science/README.md).

## One fault, one angle

Prepare a qubit in the zero state, rotate it about the y axis through θ, then measure Pauli Z. An X fault just before measurement flips the sign. Write x = 1 for a fault and x = 0 otherwise. With x fixed, the mean is

`gθ(x) = (−1)^x cos θ.`

At θ = π/3 the target mean is half the mean at θ = 0. This works for any fixed fault probability shared by the two settings. In particular, a flip probability of 0.1 gives a grid mean of 0.8 and a target mean of 0.4.

In ten fresh runs at zero angle, eight positive and two negative outcomes would give a sample mean of 0.6. The prediction would be 0.3. The factor of one half is exact. The measured input to that rule still fluctuates. For many faults, a prediction can combine many such inputs, and the cost of their fluctuations is the central issue.

## The reading bridge

Use Ryan O’Donnell, [*Analysis of Boolean Functions*](https://arxiv.org/pdf/2105.10386), May 2021 edition, [arXiv:2105.10386v1](https://arxiv.org/abs/2105.10386v1). The same parity basis describes what a calibration setting can measure and what a noisy output can conceal. These passages give the common mathematics.

| Passage | Translate the notation | Use in the project |
| --- | --- | --- |
| [§§1.2–1.3, pp. 20–25](https://arxiv.org/pdf/2105.10386#page=20) | Replace a sign coordinate by `(−1)^xᵢ`. Replace a subset S by its binary indicator mask a. The product over S becomes `χ_a(x) = (−1)^(a·x)`, with the dot product taken modulo two. | The [estimator](../science/estimator.md) expands a real conditional mean in these characters. The values can lie anywhere in [−1, 1]. |
| [§1.4, pp. 25–28](https://arxiv.org/pdf/2105.10386#page=25) | The coefficient `ĝ(a)` is the **uniform** average of `g(x)χ_a(x)`. Parseval equates the sum of squared coefficients to the uniform mean of `g²`. | The upper bound controls the cost of sampling coefficients. The [record proof](../science/record.md) uses orthogonality again, this time over message masks. |
| [§1.5, pp. 28–31](https://arxiv.org/pdf/2105.10386#page=28) | A probability mass `P(x)` on M bits has density `2^M P(x)` relative to uniform. Its coefficient at a is the actual parity bias `E_P χ_a`. | This separates a known response from an unknown noise law. A related density `1 + βχ_h(u)` makes just one message parity biased in the [coded construction](../science/coding.md). |
| [§2.4, starting on p. 53](https://arxiv.org/pdf/2105.10386#page=53) | An independent flip with probability p has sign correlation `ρ = 1 − 2p`. A parity on d independently flipped bits acquires a factor `ρ^d`. | The [full record](../science/record.md) also reveals the final data. Retaining those data changes the calculation below. |

Here β denotes the mean sign of the selected message bit. The three masks in the proofs act on different strings. Mask a selects faults, h selects the message bit, and r selects a parity of the data before the last noise stage.

## Where the circuit enters

Expand the target response g at a fixed angle vector. Averaging the expansion under the physical fault law P gives

`E_P g = ĝ(0) + ∑_{a ≠ 0} ĝ(a) E_P χ_a.`

All dependence on the unknown law is now in the parity biases. The circuit has to supply experiments for those biases. At a Clifford setting, pushing the measured Pauli back through the gates gives a fixed Pauli with a possible sign flip at each anticommuting fault. The stabilizer input gives a zero mean or a known sign. Thus a nonzero grid response isolates one character.

Why must a needed character appear somewhere? For each independently variable angle, the response is a linear combination of 1, cosine and sine, with the other angles held fixed. Projecting onto a fault character preserves this property. If the projection vanished on the grid, interpolation one angle at a time would make it vanish at the target too. This supplies the witness used by the [sampling proof](../science/estimator.md). Finding witnesses can require exponential classical work.

## What changes when the final data are visible?

Consider one encoded bit c. Independent flips F and N of probabilities p and q produce `Y = c ⊕ F` and then `Z = Y ⊕ N`. Suppose the work qubit carries the sign of Y. A measurement can use Z to interpret that sign. To keep this information, group paths by their final bit **before** taking absolute values.

For c = 0 each signed entry is the probability of a path with Y = 0 minus the probability with Y = 1.

| Final bit | Positive path | Negative path | Signed entry |
| --- | --- | --- | --- |
| Z = 0 | `(1−p)(1−q)` | `pq` | `1−p−q` |
| Z = 1 | `(1−p)q` | `p(1−q)` | `q−p` |

For p and q below one half, the absolute entries sum to `1−2 min(p,q)`. Changing c exchanges the two final bit values and reverses both signed entries, preserving the sum. At p = 0.2 and q = 0.1 the sum is 0.8, even though the mean sign of Y alone for c = 0 is 0.6. When q = 0, Z reveals Y and there is no contraction.

Independent coordinates multiply this factor over the positions selected by r. That controls large masks. For small masks the factor can be close to one. The [record proof](../science/record.md) instead counts likely error strings and uses orthogonality to find **one** h that works for every small mask. This step controls the whole record, including its correlations.

## From the record to the theorem

The [coding argument](../science/coding.md) needs a reliable, shallow decoder. It draws on the expander-code result identified in the [references](../references/README.md). The [circuit proof](../science/decoder.md) implements decoding with one work qubit and shows why every matched Clifford choice exposes at most the final string and one earlier parity. It then converts an output distance into a bound on fresh runs, allowing classical choices of settings and joint measurements.

The [comparison at lower terminal noise](../science/boundary.md) explains how the same architecture can become easy to calibrate. The [finite checks](../verification/README.md) illustrate the calculations. The asymptotic conclusion depends on the proofs and their access assumptions.
