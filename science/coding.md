# Placing the decoder between two noise stages

[Science guide](README.md) · [Complete record](record.md) · [One-qubit decoder](decoder.md)

Choose a code that a decoder can read before the last noise stage. After that stage the word alone should leave considerable uncertainty. The [record argument](record.md) will turn that uncertainty into a statement about a single, publicly specified bit even if the observer also learns an earlier parity.

## Two design points

Let $`h_2`$ denote binary entropy in bits, $`C(t)=1-h_2(t)`$ and $`t(q)=p+q-2pq`$. Fix $`0\lt p\lt1/2`$ and $`0\le q_-\lt q_+\lt1/2`$. Choose

```math
C(t(q_+))\lt R\lt C(t(q_-)).
```

This interval has positive width since $`t(q)`$ is increasing and $`C`$ is strictly decreasing here. All margins are fixed as the length increases. We construct binary linear encoders $`G`$ of dimension $`k`$ and length $`n`$ with $`k/n\to R`$. The classical decoder must have the following properties.

- Its block error probability is exponentially small in $`n`$, uniformly for every codeword, at both crossover probabilities $`p`$ and $`t(q_-)`$.
- A fixed bounded-fan-in Boolean circuit of depth $`O(\log n)`$ computes the decoded message. Efficiency of a sequential algorithm alone would not imply this guarantee.

## A code with the required depth

Use the [expander-code result of Sipser and Spielman](../references/README.md). For any fixed desired outer rate strictly below one, a binary linear family of at least that rate can correct a fixed positive fraction $`\tau`$ of adversarial errors by logarithmic-depth bounded-fan-in circuits. Take this rate $`R_o`$ above $`R/C(t(q_-))`$. The local code sizes and graph degrees are constants. Each local decision can therefore be implemented by a constant-size truth table using bounded fan-in, and a logarithmic number of parallel rounds suffices.

For the inner code take a fixed rate $`R_i`$ strictly between $`R/R_o`$ and $`C(t(q_-))`$. For length $`b`$ set $`a=\lfloor bR_i\rfloor`$. A sufficiently large **constant** $`b`$ gives an injective linear map of $`a`$ bits into $`b`$ bits with block error less than $`\tau/4`$ at both noise levels. Here is the existence argument.

Choose $`v`$ strictly between $`t(q_-)`$ and $`1/2`$ with $`R_i\lt C(v)`$. For a random binary generator with independent fair entries, the image of each nonzero message difference is uniform. Conditional on any noise word of weight at most $`vb`$, the probability that some competing word is as close as the sent word, or closer, is at most

```math
(2^a-1)\,2^{-b(1-h_2(v))}.
```

This uses the binary ball volume bound and a union bound. The noise tail beyond $`vb`$ decays exponentially at either crossover. The chance of a nontrivial kernel is at most $`(2^a-1)2^{-b}`$. Taking expectations of the sum of these three failure terms gives one full-rank code good at both levels. Decode by subtracting a minimum-weight error of the observed syndrome, breaking ties in a fixed order. Translation by any codeword leaves the syndrome unchanged, so the block error is uniform over messages.

Group the $`m`$ outer encoded bits into blocks of $`a`$, zero-pad the last and apply the inner code. Then $`n=b\lceil m/a\rceil`$. For large enough fixed $`b`$, the dimension supports $`k=\lfloor Rn\rfloor`$. Set surplus outer input coordinates to zero. Independent flips give independent inner failures conditional on the transmitted word. Except with exponentially small probability at most a fraction $`\tau/2`$ of inner blocks fail, by Hoeffding. Even allowing all $`a`$ bits wrong per failed block gives at most $`\tau m`$ bad outer bits for large $`m`$. The outer decoder then succeeds. The exponential rate can be small because $`b`$ is fixed but possibly large.

The inner lookup tables have constant depth at fixed $`b`$. After outer correction, a linear left inverse can be evaluated by balanced XOR trees. Taking a specified parity of the result costs another logarithmic depth. The composed circuit has the required depth and polynomial size.

For a worst-case lower bound at every sufficiently large budget one needs available lengths within a constant factor. The following direct expander argument gives them and makes the local-depth input explicit.

## A length check by random matchings

Pick small $`\eta\gt0`$ with $`1-2\eta\gt R_o`$ and $`d_0\gt0`$ with $`h_2(d_0)\lt\eta`$ and $`d_0\lt1/2`$. For sufficiently large fixed degree $`d`$ a binary local code of length $`d`$ with at most $`\lfloor\eta d\rfloor`$ checks and distance at least $`d_0d`$ exists. A random check matrix excludes all nonzero words of smaller weight with positive probability by the same ball count. Take $`s=d_0d/2\gt4`$.

Use $`d`$ independent perfect matchings between two sets of $`l`$ vertices. Parallel edges are distinct coordinates. Put a bit on every edge and impose the local code at every vertex, giving $`m=ld`$ bits and rate at least $`1-2\eta`$ by counting checks.

There is a constant $`\gamma\gt0`$ such that for some matchings, any $`x\le\gamma l`$ vertices on either side have fewer than $`y=\lceil x/2\rceil`$ opposite vertices with at least $`s`$ incident edges from that set, for every positive $`x`$. For fixed sets, select the requisite slots among the $`dy`$ at the opposite vertices. Each matching samples without replacement, so the probability of hitting the chosen set in every selected slot is at most $`(x/l)^{sy}`$. A union bound over sets and slots is at most

```math
\binom{l}{x}\binom{l}{y}2^{dy}(x/l)^{sy}
\le [2^{d+1}e^3(x/l)^{s-3}]^y.
```

Here $`x\le 2y`$ and $`y\ge x/2`$. Choose $`\gamma`$ so the bracket is at most $`1/16`$. Summing over sizes and both orientations costs at most $`4\sum_{y\ge1}16^{-y}=4/15`$. This proves existence for every large $`l`$.

Replace every incident word on the left by a nearest local codeword, then on the right, alternating. Fewer than $`s`$ errors at a vertex force the correct replacement. Starting with at most $`\gamma d_0m/2`$ edge errors, at most $`\gamma l`$ left vertices can fail the first pass. After each pass all residual errors touch a failed vertex on that side. The chosen property at least halves their number on the next pass. After logarithmically many passes no errors remain. This proves the needed outer claim directly with $`\tau=\gamma d_0/2`$. The construction uses the alternating local-decoding principle described by [Zémor](../references/README.md).

## Preparing a biased message from pure inputs

The [record theorem](record.md) selects a nonzero public mask $`h`$. One X fault on a zero wire supplies a bit $`b_0`$ with mean sign $`\beta=e^{-2\lambda}`$. This is the only rate that will vary. Complete $`h`$ to an invertible matrix of rows. Use its inverse to map $`b_0`$ and $`k-1`$ uniform bits to a message $`U`$ with $`h\cdot U=b_0`$. Its ideal mass is

```math
\Pr[U=u]=2^{-k}(1+\beta\chi_h(u)).
```

A perfectly fair X fault would require an infinite rate. We instead approximate the uniform bits to exponentially small total variation using **finite** rates and no accessible copy of the randomness.

Write $`m'=k-1`$. On that many zero wires use $`D`$ rounds of independent X flips with fixed probability $`s_0\in(0,1/2)`$ and interleaved invertible CNOT circuits. Arrange the final vector as the binary sum of $`A_i E_i`$ over rounds, with $`E_i`$ the fresh flip strings. For any prescribed invertible suffix matrices $`A_i`$, apply $`A_{i+1}^{-1}A_i`$ after round $`i\lt D`$ and $`A_D`$ after the last. The suffix products telescope.

Temporarily choose the matrices independently and uniformly among invertible matrices. At a nonzero mask the squared bias of one contribution is $`x^{|A_i^T a|}`$, with $`x=(1-2s_0)^2`$. The transformed mask is uniform on nonzero vectors. Its expected squared bias is

```math
\frac{(1+x)^{m'}-1}{2^{m'}-1}
\le \left(\frac{1+x}{2}\right)^{m'}.
```

Independence multiplies the contributions. The expected sum of squared nonconstant biases is bounded by

```math
2^{m'}\left(\frac{1+x}{2}\right)^{Dm'}.
```

Choose a constant $`D`$ with $`2((1+x)/2)^D\lt 1`$ and fix matrices no worse than average. Parseval for the density relative to uniform and Cauchy–Schwarz bound total variation by half the square root of this sum. The error is exponentially small since $`k/n`$ has a positive limit. The same approximation holds conditional on either value of $`b_0`$.

Complete the columns of $`G`$ to an invertible map on the data wires, padding the message by zeros. Binary elimination implements both changes of basis with polynomially many fixed CNOTs and swaps. The matrices and chosen bit are part of the known circuit. No efficient search for good matrices or masks is required by the existence claim.
