# A decoder with one work qubit

[Science guide](README.md) · [Code and initial state](coding.md) · [Record bound](record.md) · [Noise comparison](boundary.md)

The following circuit turns the statistical distinction in the record bound into a separation between two physical devices. On both devices, each of the $`n+1`$ input qubits is in state $`|0\rangle`$. All fixed logic is Clifford. Every non-Clifford rotation occupies an independently adjustable slot.

## Order of operations

1. On $`n`$ data wires, prepare the noisy message with one selected bit and encode it using the [finite-rate construction](coding.md). The input sign bias is $`\beta`$.
2. Flip each data wire independently at probability $`p`$ to produce $`Y`$.
3. Use the data solely as controls. Compute $`f(Y)=h\cdot\mathrm{Dec}(Y)`$ on the work qubit at the target settings.
4. Flip each data wire independently at probability $`q`$, producing $`Z`$. The target observable is Pauli Z on the work qubit. The terminal noise acts on the data wires only.

The noise can be placed immediately after layers of the form Clifford followed by one Pauli rotation. At early boundaries insert Z rotations on the still-zero work qubit. A final work Z rotation before the terminal flips leaves its Z expectation unchanged. Extra grid choices on those slots are allowed. No choice changes the fixed CNOT networks or switches noise off. All intermediate states are classical mixtures over the data word, with a conditional quantum state on the work wire.

## Compiling the target

Expand the bounded-fan-in logarithmic-depth Boolean decoder for the selected bit into a formula of AND and NOT gates. Fixed fan-in gates have constant-size replacements. For every fixed data string $`y`$ we will realize $`X^{f(y)}`$ up to a scalar phase on the work wire. A leaf uses a CNOT controlled by the corresponding data bit. A constant needs the identity or X. Negation appends X.

For an AND of two subformulas with programs $`U_f,U_g`$, set

```math
A=U_f,\qquad B=T U_g T^\dagger,\qquad
U_{f\wedge g}=H A B A^\dagger B^\dagger H .
```

Here $`T=\mathrm{diag}(1,e^{i\pi/4})`$ and $`H`$ is Hadamard. The phases of the subprograms cancel. If either bit vanishes, the commutator is identity. When both are one, $`XTXT^\dagger`$ is diagonal with entries $`e^{i\pi/4},e^{-i\pi/4}`$. Squaring gives $`iZ`$, so the program applies $`iX`$. The phase does not alter the data mixture. Each T or inverse T is a Z rotation up to global phase. Inverse copies are separate rotation slots set appropriately at the target.

At depth $`d`$ the length is at most four times the previous maximum plus a constant. Thus $`O(4^d)`$ gates suffice, polynomial for the given depth. This is a concrete realization of the [one-qubit branching program principle](../references/README.md). It does not require reversible storage of a decoder transcript.

The target sign agrees with $`(-1)^{h\cdot U}`$ except on block decoding failure. Reliability is uniform over codewords, so the target mean differs from $`\beta`$ by at most twice the block failure probability even for the physically prepared message.

## What every Clifford setting returns

Replace **each** rotation by any grid choice. The work starts on a fixed Pauli axis. A one-qubit Clifford permutes the axes and contributes a known sign independent of the data. A controlled X preserves the current axis up to a sign. That sign is constant for the X axis and is $`(-1)^{y_i}`$ for Y or Z when controlled by bit $`i`$. Induction gives a known axis $`P`$, fixed sign $`s`$ and mask $`r`$ with conditional work state

```math
\rho_w(y)=\tfrac12\big(I+s\chi_r(y)P\big).
```

This argument permits independent substitutions in copies that were inverses at the target. It does not require these copies still to cancel.

The full output is a mixture of computational basis states for $`Z`$ and these two orthogonal work states. The pair $`(Z,r\cdot Y)`$ therefore suffices to prepare the entire output by a channel independent of the unknown rate. This is why an arbitrary quantum measurement cannot uncover a second earlier parity.

## From a hidden sign to a shot lower bound

Use $`q=q_+`$. Choose the public $`h`$ from the [simultaneous record bound](record.md). Conditional on either selected bit, the actual message distribution differs from the ideal uniform class by exponentially small total variation. Stochastic maps and quantum channels contract distance. Consequently the two conditional output states have trace distance exponentially small in $`n`$, uniformly over the grid. We use half the trace norm as distance.

Each physical device produces a mixture of those same two conditional states, with weights $`(1\pm\beta)/2`$. Thus two fixed distinct rates have grid output distance at most $`e^{-cn}`$ for some $`c\gt0`$ and large $`n`$, although their target gap tends to $`|\beta_0-\beta_1|`$. For example, flip probabilities $`1/8`$ and $`1/4`$ give limiting gap $`1/4`$. Error $`1/16`$ suffices to distinguish them for large $`n`$.

**Off-grid rotations.** Write $`u=\cos\theta`$, $`v=\sin\theta`$, $`d=|u|+|v|`$. Assign the two grid rotations at angles zero and $`\pi`$ the coefficients $`(|u|/d\pm u)/2`$ and the pair at $`\pi/2,3\pi/2`$ the coefficients $`(|v|/d\pm v)/2`$ in that order. The coefficients sum to one and reproduce the cosine and sine. Their absolute sum is $`d\le\sqrt 2`$. This is the signed channel identity of [Zhang et al., Appendix B](../references/README.md). Apply it to the entire state difference, one exceptional slot at a time. With at most $`j`$ such slots, distance is bounded by

```math
D_j\le 2^{j/2} e^{-cn}.
```

**Adaptivity.** A fresh query takes a classical setting and returns a state. In a hybrid replacing a single query, its incoming classical distribution and conditional memory are identical. Tensoring each new response with the same conditional memory and averaging gives a change at most $`D_j`$. Subsequent operations contract this distance. A telescoping sum over $`S`$ shots bounds the final distinguishing distance by $`S D_j`$. This permits a joint measurement of all received states and intermediate measurements used for feedback.

An estimator with error below half the gap and success at least two thirds under each hypothesis gives a binary test with outcome distance at least one third. Hence $`S D_j\ge1/3`$. No quadratic strengthening of this hybrid bound is needed.

## Resource accounting

There are $`n+1`$ input qubits and

```math
M_n=1+D(k-1)+2n
```

potential one-qubit faults, counting the two data noise stages, all randomization and the single varying flip. Here $`D`$ is the constant in the [initialization proof](coding.md). The circuit has no intermediate measurements, discards or resets. It uses all-to-all CNOTs and ideal operations outside the specified noise stages. Polynomial length can have a large degree. The hard instance is nonuniform.

Since $`M_n=\Theta(n)`$, any $`j=o(M_n)`$ leaves an exponential shot lower bound. The [length construction](coding.md) permits every sufficiently large outer size parameter. Thus for any large budget $`M`$ there is an instance with $`M_n\le M`$ and $`M_n=\Theta(M)`$. This proves the worst-case statement for all large budgets. The flip probabilities can all be made arbitrarily small fixed constants by choosing the design points, randomization depth and required precision accordingly.
