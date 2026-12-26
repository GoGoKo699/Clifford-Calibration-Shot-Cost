# What survives in the complete record?

[Science guide](README.md) · [Circuit implementation](decoder.md) · [Worked example](boundary.md)

A decoder receives a noisy word $`Y`$. It can save one bit before a second round of flips. How much does it matter whether the saved bit is a parity or an arbitrary function? The distinction persists even when the observer also gets the whole word after the second round.

## A simultaneous bound

Use binary arithmetic. Let $`U`$ be uniform on $`k`$ bits and $`G`$ a fixed injective binary matrix with $`n`$ rows. Independently draw strings $`F,N`$ of independent bits at respective flip probabilities $`p,q\in(0,1/2)`$. Set

```math
Y=GU+F,\qquad Z=Y+N,\qquad t=p+q-2pq .
```

Write $`C(t)=1-h_2(t)`$ in bits, with $`h_2`$ binary entropy. Suppose $`k/n\to R\gt C(t)`$. For all sufficiently large lengths there is a single nonzero $`h`$ such that for **every** mask $`r`$, the total variation distance between the two laws of

```math
(Z,r\cdot Y)\quad\text{given}\quad h\cdot U=0\ \text{or}\ 1
```

is at most $`\exp(-c n)`$ for a fixed $`c\gt0`$. The mask may use knowledge of $`h`$ and the code. It is fixed before this sample is drawn. The result does not assume the observer uses a linear decision rule.

For a sign $`\chi_v(x)=(-1)^{v\cdot x}`$ define the signed mass

```math
T_r(z)=\mathbb E[\chi_h(U)\chi_r(Y)\,\mathbf 1_{\{Z=z\}}].
```

For a fixed parity outcome $`j`$ the signed mass with just the factor $`\chi_h(U)`$ and the extra condition $`r\cdot Y=j`$ is $`(T_0(z)+(-1)^jT_r(z))/2`$. Because the two message classes have probability one half, the sum of its absolute values over $`z,j`$ equals the conditional total variation distance. It suffices to bound $`\|T_0\|_1+\|T_r\|_1`$.

## Long parities lose contrast

Fix the message first. Each selected position of the mask contributes a signed transition for the net noise $`F_i+N_i`$. The two entries are the differences between the probabilities of the two ways to reach that net noise.

| Net flip | Positive contribution | Negative contribution |
|---|---|---|
| 0 | $`(1-p)(1-q)`$ | $`pq`$ |
| 1 | $`(1-p)q`$ | $`p(1-q)`$ |

Translation by the codeword and multiplication by its parity preserve the absolute sum. A position outside the mask contributes an ordinary probability vector. Tensoring and then averaging the message gives

```math
\|T_r\|_1 \le (1-p-q+|p-q|)^{|r|}
             = (1-2\min(p,q))^{|r|}.
```

Thus masks of weight at least $`\alpha n`$ for any fixed positive $`\alpha`$ give exponentially small signed mass. Conditioning on the final record has been included in this calculation.

## Short parities share one hidden bit

Choose $`0\lt\alpha\lt 1/2`$ and $`\xi\gt0`$ with

```math
h_2(\alpha)+\xi \lt R-C(t).
```

Keep only net errors $`w=F+N`$ with probability at most $`2^{-n(h_2(t)-\xi)}`$. This discards mass exponentially small in $`n`$. Indeed, the normalized negative log probability is an average of independent bounded variables with mean $`h_2(t)`$. Apply Hoeffding's inequality. Do not renormalize the retained law.

Let $`a_r(u,z)`$ be the retained mass at $`(u,z)`$ weighted by $`\chi_r(Y)`$. Its absolute sum is at most one. For each pair there is just one possible net error $`z+Gu`$, so

```math
|a_r(u,z)|\le 2^{-k-n(h_2(t)-\xi)}.
```

Average over a uniform trial $`h`$, including zero. For the truncated signed vector $`T'_r(z)=\sum_u\chi_h(u)a_r(u,z)`$, Cauchy–Schwarz over outputs and orthogonality over messages give

```math
\begin{aligned}
\mathbb E_h\|T'_r\|_1^2
&\le 2^n\sum_z\mathbb E_h |T'_r(z)|^2\\
&=2^n\sum_{u,z}|a_r(u,z)|^2\\
&\le 2^{n-k-n(h_2(t)-\xi)} .
\end{aligned}
```

Sum this bound over at most $`2^{nh_2(\alpha)}`$ short masks, including zero. The expectation of the sum is exponentially small. Fix a choice whose sum is no larger than this average. It cannot be $`h=0`$, since the zero mask would retain nearly unit mass. Each short mask now has exponentially small norm. Restore the discarded mass **after** selecting the common bit. The same tail bound applies to each mask without a factor counting masks. Combining both weight ranges proves the assertion.

## Why the order matters

The output includes $`Z`$ in either case. A lower bound for an observer who sees only $`r\cdot Y`$ would miss information in the correlations between those two records. Conversely, allowing the observer to see $`Y`$ before selecting a function would give access to a decoder. [The circuit](decoder.md) enforces the actual order and explains why quantum measurements on several outputs respect the bound.
