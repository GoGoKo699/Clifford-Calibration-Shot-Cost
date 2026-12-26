# Finite checks

Run the six tests from the [repository root](../README.md) with Python 3.10 or later. They use only the standard library and require no input files.

```sh
python3 -B -m unittest discover -s verification -v
```

## Full output from two repetition triples

[The output tests](test_output.py) repeat each of two message bits three times. Set h = 11 and p = 1/8. For each b, the two messages with parity b are equiprobable. The tests enumerate every message and both six-bit flip strings F and N, with Y = GU ⊕ F and Z = Y ⊕ N. They compute the two conditional distributions of (Z, r·Y) for all 64 masks r using integer counts and rational probabilities.

Each TV distance compares b = 0 with b = 1. The work sign is the product of the two majority signs decoded from Y. Its conditional mean for b = 1 is the negative of the value shown.

| Terminal q | TV of Z | Maximum TV of (Z, r·Y) | Maximizing masks | Mean work sign at b = 0 |
| --- | --- | --- | --- | --- |
| 1/4 | 301401/1048576 | 9/16 | One bit from each triple, 9 total | 13689/16384 |
| 0 | 13689/16384 | 13689/16384 | All 64 | 13689/16384 |

At q = 0 the final record reveals Y, so the work sign can be reconstructed exactly. A separate check sums the signed flip probabilities at each terminal error word before taking absolute values. The resulting ℓ₁ norm is (1 − 2 min(p,q)) raised to the Hamming weight of r.

## Work qubit and character estimator

[The circuit tests](test_circuit.py) verify the AND commutator as a matrix and compare the nested majority decoder with its Boolean value on all 64 words. Complex matrix comparisons use tolerance 10⁻¹². Exact signed Pauli permutations cover all 24⁴ independent one-qubit Clifford substitutions in a single AND. Equal intermediate states are grouped with their multiplicities. Each final axis is independent of the input and its sign is a signed Walsh character.

For both the AND commutator and the [commuting rotations](../science/estimator.md), all 4⁴ grid points are evaluated. The commuting circuit gives 128 zero responses and 16 copies of each of the eight signed characters. Its two contrast laws give a maximum grid gap of 1/2 and a target gap of 3/4. The target response (1, 1, 1, −1) has Walsh coefficients (1, 1, 1, −1)/2 in mask order 00, 01, 10, 11. With constant term 1/2 and nonconstant norm 3/2, one corrected estimate is either −1 or 2. Both witness signs are tested for each nonconstant mask.

The frequency tables (21, 3, 7, 1) and (9, 3, 2, 2) give target means 15/16 and 3/4. The first is a product law and the second is a correlated empirical law. Exact enumeration checks the mean for every witness sign choice and the mean and variance of a 32-shot average.

These checks exercise finite identities. Establishing an asymptotic sample bound also requires the coding and probability arguments in the [analysis](../README.md).
