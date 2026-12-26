# The shot cost of Clifford calibration

**Can an exact prediction rule become unusable with finite data?** Yes. Even when just one noise rate is unknown, predicting one noisy Pauli expectation from matched Clifford circuits can require exponentially many executions.

[Scientific account](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Checks](verification/README.md)

A calibration run keeps the input, circuit structure and noise fixed. Each rotation angle can be changed independently to a multiple of π/2. [Zhang and colleagues](https://arxiv.org/abs/2612.16668) showed that exact agreement on this grid implies agreement at every target angle. The question here is how many runs are needed when each run supplies a fresh, noisy output.

## The worst-case cost

For $`M`$ possible Pauli fault locations, fixed sufficiently small additive error and success probability at least two thirds, the worst-case shot count is

```math
\exp(\Theta(M)).
```

This counts all specified faults, including known ones. The learner can retain every output qubit and make a joint measurement. The lower bound still holds with a sublinear number of non-Clifford rotations per calibration run. The [upper bound](science/estimator.md) samples fault parities and needs only one Pauli measurement per shot. Its classical preparation can be expensive.

## Why the last noise matters

A work qubit reads a word before a final round of data errors. The target setting corrects errors and saves a particular logical bit. At every Clifford setting the work qubit can carry at most one parity of the earlier word. The observer also gets the entire later word. The [central proof](science/record.md) bounds what those two records can reveal together.

For any two fixed terminal error probabilities below one half, a circuit family can be chosen so that moving from the lower to the higher one changes calibration from constant to exponential shot cost. **The target expectation stays the same.** Only the data wires suffer the final errors.

| Six data bits | Best distance with the final word and one earlier parity | Distance from the target work sign |
|---|---:|---:|
| No final errors | 0.836 | 0.836 |
| Final flip probability 1/4 | 0.563 | 0.836 |

Distances are total variation between two conditional message classes, rounded to three decimals. [The exact calculation](science/boundary.md) uses two repetition triples. Larger codes establish the asymptotic law.

The result concerns prediction without running the target or probing individual layers. It does not assign an exponential cost to a specific Hamiltonian simulation or to all error mitigation.

## Reproduce the examples

With Python 3.10 or newer, run the standard-library checks from the repository root.

```sh
python3 -B -m unittest discover -s verification -v
```

The [verification guide](verification/README.md) lists the quantities tested and their exact values. The [model](science/model.md) states the assumptions behind the analytical bounds.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
