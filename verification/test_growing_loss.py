"""Exact checks of full-batch retrieval with ordinary queried labels."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb
import unittest


def label_list(n, t):
    """Return labels as integers, using a bits including leading zeros."""
    if t == 2:
        return 2, [0] + [1 if j % 2 else 2 for j in range(1, n)] + [3]
    a = n.bit_length()
    chosen = {(1 << j) - 1 for j in range(a + 1)}
    if n >= 32:
        chosen.update(x for x in range(1 << a) if x.bit_count() in (1, a - 1))
    for x in range(1 << a):
        if len(chosen) == n + 1:
            break
        chosen.add(x)
    return a, sorted(chosen, key=lambda x: (x.bit_count(), x))


def parameters(N, t):
    n = N - t
    a, labels = label_list(n, t)
    b = n - a
    h = t // 2
    weights = [j - x.bit_count() for j, x in enumerate(labels)]
    normalization = sum(Fraction(comb(N - a, h + k), comb(b, k)) for k in weights)
    layout = Fraction(comb(n, a), comb(N, a))
    return normalization, layout * comb(t, h) / normalization


def strings(width, weight):
    for sites in combinations(range(width), weight):
        yield sum(1 << i for i in sites)


def basis_program(N, t):
    """Expand raw probe strings. Entries are unnormalized squared amplitudes."""
    n = N - t
    a, labels = label_list(n, t)
    program = {}
    for ell, x in enumerate(labels):
        k = ell - x.bit_count()
        for y in strings(N - a, t // 2 + k):
            # Nonnegative amplitudes. Placing the t lost positions first in
            # the symmetric Dicke register covers every usable placement.
            key = x, y >> t, y % (1 << t)
            assert key not in program
            program[key] = Fraction(1, comb(n - a, k))
    return program


def project(N, t, program, ell):
    """Read the row on every actual basis vector and retain its phase power."""
    n = N - t
    a, labels = label_list(n, t)
    x = labels[ell]
    survivors = set(strings(n - a, ell - x.bit_count()))
    matched = defaultdict(list)
    for (label, y, lost), square in program.items():
        if label == x and y in survivors:
            power = label.bit_count() + y.bit_count() + lost.bit_count()
            matched[lost, power].append(square)
    response = {}
    for key, squares in matched.items():
        # Equal positive amplitudes add coherently before squaring.
        assert len(set(squares)) == 1
        response[key] = len(squares)**2 * squares[0] / len(survivors)
    return response


class GrowingLoss(unittest.TestCase):
    def test_basis_and_reference_coherences(self):
        for N in range(4, 13):
            for t in range(1, N):
                n, h = N - t, t // 2
                with self.subTest(N=N, t=t):
                    program = basis_program(N, t)
                    Z, p = parameters(N, t)
                    self.assertEqual(sum(program.values()), Z)
                    rows = [project(N, t, program, ell) for ell in range(n + 1)]
                    for ell, row in enumerate(rows):
                        expected = {(q, ell + h): 1 for q in strings(t, h)}
                        self.assertEqual(row, expected)
                    # A fixed erased set and all possible layouts, including
                    # rejected ones. Compare the resulting probability to p.
                    layouts = list(strings(N, label_list(n, t)[0]))
                    forbidden = (1 << t) - 1
                    accepted = sum((x & forbidden) == 0 for x in layouts)
                    exact = Fraction(accepted, len(layouts)) * sum(rows[0].values()) / Z
                    self.assertEqual(exact, p)

    def test_each_flag_layout_count(self):
        for N in range(4, 10):
            for t in range(2, N):
                a, _ = label_list(N - t, t)
                layouts = list(strings(N, a))
                for erased in strings(N, t):
                    good = sum((x & erased) == 0 for x in layouts)
                    self.assertEqual(good, comb(N - t, a))

    def test_two_loss_harmonic_formula(self):
        H = Fraction(0)
        for N in range(4, 150):
            B = N - 2
            H += Fraction(1, B - 1)
            Z, p = parameters(N, 2)
            self.assertEqual(Z, 2 * (B - 1) * H + 2 * B)
            self.assertLessEqual(p, Fraction(2, comb(N, 2)) + 1 / ((N - 1) * (H + Fraction(1, B) + Fraction(1, B + 1))))
        self.assertEqual(parameters(5, 2)[1], Fraction(1, 20))
        self.assertEqual(parameters(16, 2)[1], Fraction(21021, 1534073))

    def test_normalization_and_endpoint_bounds(self):
        for n in [*range(1, 66), 100, 127, 128, 129, 255, 256, 512]:
            for t in [3, 4, 5, 6, 9, 20, 61, 110, 257]:
                N, h, u = n + t, t // 2, (t + 1) // 2
                a, labels = label_list(n, t)
                self.assertEqual(len(set(labels)), n + 1)
                b = n - a
                R = [Fraction(comb(N - a, h + k), comb(b, k)) for k in range(b + 1)]
                for k in range(b // 2 + 1):
                    self.assertLessEqual(R[k], R[b - k])
                    self.assertLessEqual(R[b - k] * (k + 1) * (k + 2), 8 * R[b])
                Z, p = parameters(N, t)
                self.assertLessEqual(Z, 32 * R[b])
                L = Fraction(comb(n, a), comb(N - u, a))
                r = [Fraction(comb(t, q), comb(N, q)) for q in range(t + 1)]
                self.assertGreaterEqual(p, L * r[u] / 32)
                self.assertLessEqual(p, 2 * r[u])
                for q in range(t + 1):
                    self.assertLessEqual(r[q] * r[t - q], r[h] * r[u])
                for achieved in (p, Fraction(1, 2**n)):
                    self.assertLessEqual(achieved**2, r[h] * r[u])

    def test_count_extreme_events_from_site_sets(self):
        # Fix the original occupied sites. Enumerate possible erasures.
        for N in range(4, 11):
            for t in range(1, N):
                for m in range(N + 1):
                    ones = (1 << m) - 1
                    records = Counter()
                    for erased in strings(N, t):
                        q = (ones & erased).bit_count()
                        records[q, m - q] += 1
                    for q in range(t + 1):
                        for endpoint, minority in [(0, q), (N - t, t - q)]:
                            observed = Fraction(records[q, endpoint], comb(N, t))
                            expected = Fraction(comb(t, minority), comb(N, minority))
                            self.assertEqual(observed, expected if m == q + endpoint else 0)


if __name__ == "__main__":
    unittest.main()
