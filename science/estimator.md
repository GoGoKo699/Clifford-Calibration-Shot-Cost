# Sampling the fault parities

[Science guide](README.md) · [Access model](model.md) · [Finite checks](../verification/README.md)

Suppose the fault string were fixed to $`x\in\{0,1\}^M`$. The target expectation $`g(x)`$ could then be calculated from the circuit description. The fault law is unknown, but this entire response table is known in principle. A calibration experiment only needs to learn how to average it.

## Why a suitable setting exists

For every mask $`a`$ write $`\chi_a(x)=(-1)^{a\cdot x}`$ with binary dot product. Use the uniform Fourier convention

```math
\widehat g(a)=2^{-M}\sum_x g(x)\chi_a(x).
```

At a grid point, propagate the measured Pauli backwards. An inserted Pauli changes only its sign, and each Clifford maps a Pauli to a signed Pauli. The final stabilizer expectation is zero or a sign. Consequently the response as a function of faults at any one grid point is zero or $`s\chi_a`$ with a known sign $`s`$.

To see what the whole grid supplies, consider a rotation channel as a function of one angle. Expanding the two factors of the rotation about a Pauli shows that it belongs to the span of $`1,\cos\theta,\sin\theta`$. Values on the four grid angles determine any member of this span. Apply this one coordinate at a time, just as in [the exact transfer argument](../references/README.md). Taking a Walsh coefficient in the fault variables preserves this angle dependence.

If $`\widehat g(a)\ne0`$, the same coefficient must be nonzero somewhere on the grid. That setting has response $`s_a\chi_a`$. A search through grid settings, propagating a Pauli at each one, finds such a witness. This conclusion only needs the description of the known gates and fault positions.

## One-shot estimator

The uniform average defining a coefficient is different from the expectation under the device law $`P`$. Fourier inversion gives

```math
\mu=\widehat g(0)+\sum_{a\ne0}\widehat g(a)\,\mathbb E_P\chi_a .
```

Let $`B=\sum_{a\ne0}|\widehat g(a)|`$. If this vanishes, return the constant coefficient directly. Otherwise perform these steps for each shot.

1. Draw a nonzero mask with probability $`|\widehat g(a)|/B`$.
2. Run its witness and measure the specified Pauli to get $`J\in\{-1,1\}`$.
3. Return the known constant plus $`B\,\mathrm{sgn}(\widehat g(a))s_aJ`$.

The sign-corrected measurement has mean $`\mathbb E_P\chi_a`$. The estimator is unbiased and lies in an interval of length $`2B`$. Parseval and Cauchy–Schwarz give

```math
B^2\le (2^M-1)\sum_a\widehat g(a)^2
     =(2^M-1)2^{-M}\sum_x g(x)^2\le 2^M-1 .
```

Hoeffding's inequality therefore gives error at most $`\epsilon`$ with failure probability at most $`\delta`$ using

```math
\left\lceil 2 B^2\epsilon^{-2}\ln(2/\delta)\right\rceil
```

shots. The upper bound in the [theorem](model.md) follows. The construction may enumerate exponentially many fault strings and grid settings. It assumes the usual exact description model for choosing the sampling distribution. With numerical descriptions one can first collect all available characters, then approximate their signed coefficients to total absolute error at most $`\epsilon/2`$ and reserve half the error for sampling. This avoids a test of whether an individual real coefficient vanishes.

## A case where signs are essential

Let two X faults toggle data bits initially zero. Prepare the work in the plus state and measure X. Apply rotations about the four commuting Paulis

```math
Z_w,\quad Z_1 Z_w,\quad Z_2 Z_w,\quad Z_1Z_2Z_w
```

by angles $`(\pi/4,-\pi/4,-\pi/4,\pi/4)`$. On input bits $`x_1,x_2`$ the net angle is $`\pi x_1x_2`$. Thus $`g=(-1)^{x_1x_2}`$ has coefficients $`(1,1,1,-1)/2`$ in order 00, 01, 10, 11. The constant is free and $`B=3/2`$. The [tests](../verification/README.md) enumerate every grid choice.

For the joint fault laws $`(5,5,5,1)/16`$ and $`(3,3,3,7)/16`$ the target means are $`7/8`$ and $`1/8`$. No individual grid expectation differs by more than $`1/2`$. A convex average of grid responses would miss the target gap.

## A restricted matching rate

Only in this subsection allow **correlated** faults and return **only the single Pauli sign**. For even $`M\ge2`$ reuse the same work qubit on disjoint pairs. The net phases add, so the response is the product of the two-bit signs and every coefficient has magnitude $`d=2^{-M/2}`$. The constant coefficient equals $`d`$. Consider the two distributions

```math
P_\pm(x)=2^{-M}\{1\pm s[g(x)-d]\},\qquad 0\lt s\le1/4 .
```

They are nonnegative and normalized. Their target means are $`d\pm s(1-d^2)`$. Any nonconstant witnessed parity has means of magnitude $`sd`$ with opposite signs under the two laws. For a binary sign the relative entropy in natural units is

```math
sd\ln\frac{1+sd}{1-sd}\le 4s^2d^2 .
```

Constant or zero conditional responses give no information. The chain rule sums this bound for adaptive choices. A success probability of two thirds in distinguishing requires total variation at least one third, hence relative entropy at least $`2/9`$ by Pinsker's inequality. Taking $`s=2\epsilon`$ for $`0\lt\epsilon\le1/8`$ forces $`\Omega(2^M/\epsilon^2)`$ shots.

The data wires in this example would reveal the fault bits if returned. The [whole-output lower bound](decoder.md) therefore needs a different physical construction.
