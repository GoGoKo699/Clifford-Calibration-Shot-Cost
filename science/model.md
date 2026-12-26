# Prediction from matched circuits

[Science guide](README.md) · [Upper bound](estimator.md) · [Lower bound](decoder.md)

## The experiment

A device always starts with the same known pure stabilizer state. Its ideal circuit consists of known Clifford blocks interleaved with Pauli rotations $`R_P(\theta)=\exp(-i\theta P/2)`$. Each rotation slot can be set independently. Number the slots from 1 to $`L`$. A known Hermitian Pauli is the target observable.

There are at most $`M`$ specified binary fault locations. At location $`i`$ a known Pauli $`P_i`$ is applied with probability

```math
p_i=(1-e^{-2\lambda_i})/2,\qquad \lambda_i\ge 0 .
```

All rates are finite. The faults are independent of each other, of the angle choices and across runs. Several such locations can follow one gate. This is the stochastic representation of a sparse Pauli–Lindblad channel used by [Zhang et al.](../references/README.md). Rates may vary across positions. Count every specified location, including those whose rates the observer knows. An ideal block incurs no fault locations. The lower bound uses only one-qubit X errors.

**Task.** A known target angle vector defines a noisy expectation $`\mu`$. Return an estimate within additive error $`\epsilon`$ with probability at least $`1-\delta`$. A shot is one fresh execution of this same circuit with angles chosen on the Clifford grid

```math
\{0,\pi/2,\pi,3\pi/2\}^L .
```

The learner may select the next setting classically from earlier results. It can keep every output qubit, use an arbitrary quantum memory and measure jointly. Offline processing and circuit descriptions are free in the shot count. No probe enters the circuit through its input, no intermediate register or environment is available and there is no coherent oracle over angle choices. The learner cannot bypass the grid by stopping the circuit early or running the excluded target.

The upper bound needs only a measurement of the specified Pauli on each run. It also works for a fixed joint law on the binary faults, with fresh independent draws from that law across runs.

## Worst-case theorem

Let $`S(M,\epsilon,\delta)`$ be the minimum worst-case shot budget over learners given the circuit and target, maximized over the above instances. There are absolute constants $`c,\epsilon_0\gt0`$ such that for sufficiently large $`M`$ and $`0\lt\epsilon\le\epsilon_0`$,

```math
e^{cM}\le S(M,\epsilon,1/3)
\le \left\lceil 2(2^M-1)\epsilon^{-2}\ln 6\right\rceil .
```

Thus the logarithm of the worst-case shot count is linear in the number of possible faults at fixed sufficiently small error. The exponent constants need not agree. The lower bound survives if each calibration shot can use $`o(M)`$ off-grid rotations. All other slots must still be on the grid. The upper bound simply leaves that freedom unused.

For the lower bound the two candidate devices differ in **one known location's rate**. They have a common polynomial-size circuit, chosen nonuniformly, with linear width and an ideal decoder between noisy stages. Their whole output states are exponentially close for every allowed calibration circuit, while their target means differ by a constant. The device pair, including the two candidate rates, can be supplied to the learner. This is a statistical obstruction even to deciding between two specified alternatives.

## A change of final noise

Fix $`0\lt p\lt1/2`$ and two terminal flip probabilities $`0\le q_-\lt q_+\lt1/2`$. They can be as close as desired **before** taking the large-size limit. A single circuit family designed for that pair needs exponentially many shots at $`q_+`$ and only a constant number at $`q_-`$ for fixed precision under the one-unknown-rate promise. The terminal probability is known in each experiment. The target reads one work qubit, so its mean is independent of the terminal corruption on the other wires.

The [coding choice](coding.md) places the message rate between the two effective binary-channel capacities. [The record bound](record.md) protects a particular message bit against all grid settings simultaneously. [The decoder](decoder.md) computes it before the last noise stage. [The converse comparison](boundary.md) explains the lower-noise case.

## Interpretation

Exact equality of the complete grid transfers to the target by interpolation. That theorem is compatible with a large shot cost because every informative calibration signal can be tiny. Likewise an upper bound on shots for prediction says little about the time required to find the right settings. The two statements answer different resource questions.
