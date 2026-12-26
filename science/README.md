# How many calibration shots does exact transfer require?

[Overview](../README.md) · [Learning guide](../learning/README.md) · [Related work](../references/README.md) · [Verification](../verification/README.md)

A Clifford setting can reveal the sign of a parity of the faults. A target setting can combine many parities. Two different uses of this fact give the upper and lower bounds.

| Question | Argument |
|---|---|
| What can a learner do with each output? | [The experiment and theorem](model.md) define fresh runs, known positions and fixed-precision prediction. |
| Why is the number of possible faults enough for an upper bound? | [Sampling the fault parities](estimator.md) gives a signed estimator and separates a correlated, single-observable case. |
| How can a single unknown rate influence a whole codeword? | [Coding and preparation](coding.md) build the decoder and supply nearly uniform bits with finite rates. |
| Why does access to every output still leave little information? | [The complete record](record.md) bounds all earlier parity choices against the same message bit. |
| Can one circuit realize those constraints? | [The work qubit](decoder.md) implements a nonlinear target and converts distinguishability to a lower bound for adaptive experiments. |
| What changes if the final noise is reduced? | [The comparison](boundary.md) gives the low-noise estimator, a six-bit test and the scope of the result. |

For a short route through the hardest inference, read the [record bound](record.md) first. Its random variable Z is an entire noisy data string. Pauli Z on the work wire is a separate observable. The estimator uses masks of fault strings, while the record proof uses masks of messages and of received words.
