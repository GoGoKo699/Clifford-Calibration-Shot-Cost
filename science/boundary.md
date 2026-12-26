# When the last noise stage changes the cost

[Science guide](README.md) · [Construction](decoder.md) · [Run the checks](../verification/README.md)

The final flips affect only the data. The target work bit has already been computed. Its expectation is identical at the two terminal probabilities. Yet the experiments used to predict that expectation change their information content.

## Low terminal noise

Keep the [code, selected bit and initialization](coding.md) fixed. All rates except the input flip rate are known. A grid experiment can simply read the data in the computational basis. Under terminal probability $`q_-`$ its string $`Z`$ is the encoded word passed through independent flips at $`t(q_-)=p+(1-2p)q_-`$. Decode it in software and evaluate the selected parity. The mean sign differs from the target by at most twice the sum of the decoding error bounds for $`Y`$ and $`Z`$. That suffices for constant shot cost at fixed precision.

There is also an exact calibration rule. Write the conditional sign means given the initial flip bit $`b`$ as $`m_{V,b}`$, where $`V=Y`$ denotes the target decoder and $`V=Z`$ denotes this classical estimate. They are known by enumeration of the other faults. Put

```math
d_V=(m_{V,0}+m_{V,1})/2,\qquad
c_V=(m_{V,0}-m_{V,1})/2 .
```

The mean for either record is $`d_V+c_V\beta`$. The worst-case decoding error $`e_Z`$ implies $`c_Z\ge1-2e_Z`$, so for large lengths $`c_Z\ge1/2`$. If $`\bar J`$ is the sample average of the classically decoded signs, return

```math
d_Y+\frac{c_Y}{c_Z}(\bar J-d_Z).
```

This is unbiased and costs $`O(\epsilon^{-2}\log(1/\delta))`$ shots by bounded differences of the independent signs. The offline enumeration may be expensive. The rule relies on the promise that all other rates are known.

## High terminal noise

At $`q_+`$ the [full-record proof](record.md) and [circuit reduction](decoder.md) give an exponential shot requirement even when the observer can use the work qubit. Capacity alone would only constrain recovery of the entire message. A particular message bit could have been protected exceptionally well. The common choice of $`h`$ rules out that loophole, including a different parity selected for every query.

As a numerical design example, take $`p=0.05`$, $`q_-=0.01`$ and $`q_+=0.10`$. The two net flip probabilities are 0.059 and 0.14. Their capacities in bits per use are about 0.67654 and 0.41576. Rate 0.55 lies between them. For short masks, $`\alpha=0.005`$ and $`\xi=0.01`$ leave an exponent margin exceeding 0.078 in the second-moment estimate. For the [initialization](coding.md) with $`s_0=0.05`$, eight rounds suffice since $`2(0.905)^8\lt1`$. These numbers check the inequalities. They give no estimate of a practical block length.

## Six bits, by direct enumeration

Repeat each of two uniform message bits three times. Select their XOR and use a majority vote in each triple, then multiply the two signs. Let $`p=1/8`$. A triple fails with probability $`3p^2(1-p)+p^3`$. Hence the target sign conditional on selected bit zero has mean

```math
(1-2(3p^2(1-p)+p^3))^2=13689/16384 .
```

For bit one the mean changes sign. The binary sign distributions have total variation distance equal to that positive mean. This is the contrast of the target work readout between the two conditional message classes. The [exact tests](../verification/README.md) enumerate all 64 possible earlier parities for comparison.

| Final flip probability | Final string alone | Final string plus best earlier parity | Target work sign |
|---|---:|---:|---:|
| 0 | 13689/16384 | 13689/16384 | 13689/16384 |
| 1/4 | 301401/1048576 | 9/16 | 13689/16384 |

At a quarter flip probability the nine winning masks pick one bit from each triple. Maximizing over all masks grants at least as much information as any compiled grid setting. The table conditions on the selected bit, with ideal uniformity inside each class. To compare two mixtures with different input flip probabilities, multiply each conditional distance by the absolute difference of those probabilities. The finite example illustrates how the separation begins. The growing codes used for the asymptotic claim are different.

## Limits of the conclusion

- At $`q=0`$ the data reveal $`Y`$, so the decoder can be run afterwards. At $`p=0`$ a suitable parity of the early word reads the selected bit directly because $`G`$ is injective.
- The comparison fixes two separated probabilities before constructing the code. It gives no universal critical probability or shrinking transition window for a single family.
- The hard experiment charges each complete fresh run. Independently probing the unknown gate, interrupting the circuit, or running the target changes the problem. Direct Pauli measurement of the noisy target takes the usual inverse-square number of shots.
- The circuits implement a classical decoder coherently and deliberately isolate its role. Uniform noise on every gate, tied rotation parameters, geometric locality, and a given Hamiltonian simulation circuit need their own analysis. The sharp exponential constant under independent faults remains open.
