"""Work-qubit propagation, independent rotations and Walsh estimation."""

import cmath
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, pi, sqrt
import unittest


INPUTS = range(4)  # f is the low bit and g is the high bit.
IDENTITY = (1, 0, 0, 1)
X = (0, 1, 1, 0)
H = tuple(v / sqrt(2) for v in (1, 1, 1, -1))


def multiply(a, b):
    return tuple(sum(a[2*i + k] * b[2*k + j] for k in (0, 1))
                 for i, j in product(range(2), repeat=2))


def circuit(x, angles):
    """Return the row-major work unitary with rotation angles in time order."""
    u = H
    for angle, bit in zip(angles, (2, 1, 2, 1), strict=True):
        # diag(1, exp(iθ)) agrees with Rz(θ) up to a global phase.
        u = multiply((1, 0, 0, cmath.exp(1j * angle)), u)
        if x & bit:
            u = multiply(X, u)
    return multiply(H, u)


def dagger(u):
    a, b, c, d = u
    return tuple(entry.conjugate() for entry in (a, c, b, d))


def and_gate(f, g):
    t = (1, 0, 0, cmath.exp(1j * pi / 4))
    b = multiply(multiply(t, g), dagger(t))
    commutator = multiply(multiply(f, b), multiply(dagger(f), dagger(b)))
    return multiply(multiply(H, commutator), H)


def negate(f):
    return multiply(X, f)


def or_gate(f, g):
    return negate(and_gate(negate(f), negate(g)))


def majority(a, b, c):
    return or_gate(and_gate(a, b), and_gate(c, or_gate(a, b)))


def z_mean(u):
    return abs(u[0])**2 - abs(u[2])**2


def character(mask, x):
    return (-1)**((mask & x).bit_count() % 2)


def walsh(values):
    size = len(values)
    return tuple(Q(sum(character(a, x) * v for x, v in enumerate(values)), size)
                 for a in range(size))


def axis_image(gate, axis):
    """A signed permutation lists the images of +X, +Y, +Z in that order."""
    return (1 if axis > 0 else -1) * gate[abs(axis) - 1]


def cliffords():
    generators = [(3, -2, 1), (2, -1, 3)]  # H and S
    seen = {(1, 2, 3)}
    pending = list(seen)
    while pending:
        axes = pending.pop()
        for gate in generators:
            new = tuple(axis_image(gate, a) for a in axes)
            if new not in seen:
                pending.append(new)
                seen.add(new)
    return seen


class WorkQubit(unittest.TestCase):
    def test_and_unitary(self):
        for x in INPUTS:
            u = circuit(x, (-pi/4, pi/4, -pi/4, pi/4))
            expected = tuple(1j * v for v in X) if x == 3 else IDENTITY
            for entry, ref in zip(u, expected):
                self.assertLess(abs(entry - ref), 1e-12)

    def test_composed_decoder(self):
        for y in range(64):
            bits = [X if y & (1 << i) else IDENTITY for i in range(6)]
            work = multiply(majority(*bits[:3]), majority(*bits[3:]))
            parity = ((y & 7).bit_count() >= 2) ^ ((y >> 3).bit_count() >= 2)
            self.assertLess(abs(z_mean(work) - (-1)**parity), 1e-12)

    def test_arbitrary_clifford_substitutions(self):
        # Count paths sharing the same four signed axes only once per step.
        # All branches use the same substitution at a given slot.
        gates = cliffords()
        self.assertEqual(len(gates), 24)
        states = Counter({(1, 1, 1, 1): 1})  # H|0⟩ has axis +X.
        for control in (2, 1, 2, 1):
            updated = Counter()
            for state, count in states.items():
                for gate in gates:
                    branch = tuple(axis_image(gate, a) for a in state)
                    after_x = tuple(-a if x & control and abs(a) != 1 else a
                                    for x, a in enumerate(branch))
                    updated[after_x] += count
            states = updated
        self.assertEqual(sum(states.values()), 24**4)
        for axes in states:
            out = tuple(axis_image((3, -2, 1), a) for a in axes)  # final H
            self.assertEqual(len(set(map(abs, out))), 1)
            self.assertTrue(any(all(a == out[0] * character(mask, x)
                                    for x, a in enumerate(out)) for mask in INPUTS))

    def test_grid_witnesses_and_estimator(self):
        # Recover the witnesses from numerical matrix products on the Rz grid.
        witnesses = {}
        for grid in product(INPUTS, repeat=4):
            angles = tuple(j * pi/2 for j in grid)
            raw = [z_mean(circuit(x, angles)) for x in INPUTS]
            self.assertTrue(all(abs(v - round(v)) < 1e-12 for v in raw))
            values = tuple(map(round, raw))
            if values == (0,) * 4:
                continue
            coeff = walsh(values)
            self.assertEqual(sum(map(abs, coeff)), 1)
            mask, = [a for a, c in enumerate(coeff) if c]
            self.assertEqual(abs(coeff[mask]), 1)
            witnesses[mask, coeff[mask]] = values

        target = tuple(round(z_mean(circuit(x, (-pi/4, pi/4, -pi/4, pi/4))))
                       for x in INPUTS)
        coeff = walsh(target)
        self.assertEqual(coeff, (Q(1, 2),) * 3 + (Q(-1, 2),))
        scale = sum(map(abs, coeff[1:]))
        self.assertEqual(scale, Q(3, 2))
        self.assertEqual(set(witnesses), set(product(INPUTS, (-1, 1))))

        # Independent form from the commuting Pauli rotations in the estimator.
        # In half-turn units of pi/2 the conditional X expectation is periodic.
        def response(gates, x):
            turns = sum(j * character(a, x) for a, j in enumerate(gates))
            return (1, 0, -1, 0)[turns % 4]

        self.assertEqual([sum(j * character(a, x)
                              for a, j in enumerate((1, -1, -1, 1))) for x in INPUTS],
                         [0, 0, 0, 4])  # units of pi/4
        hist = Counter(tuple(response(grid, x) for x in INPUTS)
                       for grid in product(INPUTS, repeat=4))
        self.assertEqual(hist.pop((0,)*4), 128)
        self.assertEqual(hist, Counter({v: 16 for v in witnesses.values()}))
        # The optimal signed contrast strictly exceeds any grid contrast.
        def gap(values):
            return Q(abs(sum(v*d for v, d in zip(values, (2, 2, 2, -6)))), 16)
        self.assertEqual(gap(target), Q(3, 4))
        self.assertEqual(max(map(gap, hist)), Q(1, 2))

        # A product law and a correlated empirical law on 00, 01, 10, 11.
        for counts, expected in (((21, 3, 7, 1), Q(15, 16)),
                                 ((9, 3, 2, 2), Q(3, 4))):
            probabilities = [Q(n, sum(counts)) for n in counts]
            truth = sum(p * v for p, v in zip(probabilities, target))
            self.assertEqual(truth, expected)
            for signs in product((-1, 1), repeat=3):
                law = Counter()
                for a, sign in enumerate(signs, start=1):
                    pick = abs(coeff[a]) / scale
                    for p, outcome in zip(probabilities, witnesses[a, sign]):
                        value = coeff[0] + scale * (1 if coeff[a] > 0 else -1) * sign * outcome
                        law[value] += pick * p
                self.assertEqual(set(law), {-1, 2})
                self.assertEqual(sum(law.values()), 1)
                self.assertEqual(sum(v * p for v, p in law.items()), truth)

            # Exact finite-shot average over independent trials.
            n = 32
            mass = [comb(n, k) * law[2]**k * law[-1]**(n-k) for k in range(n+1)]
            self.assertEqual(sum(mass), 1)
            means = [Q(3*k - n, n) for k in range(n+1)]
            self.assertEqual(sum(v * p for v, p in zip(means, mass)), truth)
            mse = sum((v - truth)**2 * p for v, p in zip(means, mass))
            self.assertEqual(mse, (scale**2 - (truth - coeff[0])**2) / n)


if __name__ == "__main__":
    unittest.main()
