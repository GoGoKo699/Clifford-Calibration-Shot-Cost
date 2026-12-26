"""Enumerate both conditional laws for two repetition triples, h = 11."""

from fractions import Fraction as Q
from itertools import product
import unittest


WORDS = range(64)
P = Q(1, 8)


def encode(u):
    return 7 * (u & 1) + 56 * (u >> 1)


def character(mask, word):
    return (-1) ** ((mask & word).bit_count() % 2)


def decoded_sign(word):
    lo, hi = word & 7, word >> 3
    return 1 if (lo.bit_count() >= 2) == (hi.bit_count() >= 2) else -1


def weights(rate):
    """Numerators of iid six-bit flip probabilities over a common denominator."""
    a, b = rate.as_integer_ratio()
    return [a**w * (b - a)**(6 - w) for w in map(int.bit_count, WORDS)]


def conditional_laws(q):
    """Table indexed by b, y, z with b fixed to the parity of U."""
    mass = [[[0] * 64 for _ in WORDS] for _ in range(2)]
    wf, wn = weights(P), weights(q)
    for u, f, n in product(range(4), WORDS, WORDS):
        b = u.bit_count() % 2
        y = encode(u) ^ f
        z = y ^ n
        mass[b][y][z] += wf[f] * wn[n]
    # Exactly two equiprobable messages in each hyperplane.
    denominator = 2 * (P.denominator * q.denominator)**6
    return mass, denominator


def output_tv(mass, denominator, r):
    """Push each law forward to (r·Y, Z) before taking absolute values."""
    delta = [[0] * 64 for _ in range(2)]
    for y in WORDS:
        row = delta[(r & y).bit_count() % 2]
        for z in WORDS:
            row[z] += mass[0][y][z] - mass[1][y][z]
    return Q(sum(abs(x) for row in delta for x in row), 2 * denominator)


def majority_bias(rate):
    error = 3 * rate**2 * (1 - rate) + rate**3
    return (1 - 2 * error)**2


class FullOutput(unittest.TestCase):
    def test_conditional_distances_and_work(self):
        work = Q(13689, 16384)
        self.assertEqual(majority_bias(P), work)
        for q in (Q(1, 4), Q(0)):
            with self.subTest(q=q):
                mass, denominator = conditional_laws(q)
                terminal = Q(301401, 1048576) if q else work
                self.assertEqual(majority_bias(P + q - 2 * P * q), terminal)
                for b, law in enumerate(mass):
                    self.assertEqual(sum(map(sum, law)), denominator)
                    for index, bias in enumerate((work, terminal)):
                        observed = sum(
                            law[y][z] * decoded_sign((y, z)[index])
                            for y, z in product(WORDS, repeat=2)
                        )
                        self.assertEqual(Q(observed, denominator), (-1)**b * bias)
                    if not q:
                        self.assertTrue(all(law[y][z] == 0 for y, z in
                                            product(WORDS, repeat=2) if y != z))

                tv = [output_tv(mass, denominator, r) for r in WORDS]
                self.assertEqual(tv[0], terminal)
                self.assertEqual(max(tv), Q(9, 16) if q else work)
                winners = {r for r in WORDS if tv[r] == max(tv)}
                expected = {i | j for i in (1, 2, 4) for j in (8, 16, 32)}
                self.assertEqual(winners, expected if q else set(WORDS))

    def test_signed_transition_contraction(self):
        # Sum out the intermediate flip at a fixed input and terminal word.
        # Taking absolute values earlier would erase the cancellation.
        for q in (Q(1, 4), Q(0)):
            wf, wn = weights(P), weights(q)
            denominator = (P.denominator * q.denominator)**6
            for r in WORDS:
                l1 = sum(abs(sum(character(r, f) * wf[f] * wn[w ^ f]
                                 for f in WORDS)) for w in WORDS)
                self.assertEqual(Q(l1, denominator),
                                 (1 - 2 * min(P, q))**r.bit_count())


if __name__ == "__main__":
    unittest.main()
