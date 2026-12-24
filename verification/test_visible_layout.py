"""Exact visible-layout tests using only the Python standard library."""

from fractions import Fraction as Q
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
import unittest


def prefix_support(N, t):
    """Site 0 is the low bit. Enumerate strings by their actual distance."""
    centers = [(1 << j) - 1 for j in range(N + 1)]
    return {x for x in range(1 << N)
            if min((x ^ y).bit_count() for y in centers) <= t}


def count_bounds(N, t):
    """Bounds for n >= t+2."""
    outer = 2 * sum(comb(N, j) for j in range(t + 1))
    gaps = N - 2*t - 1
    return (Q(2**t, outer + gaps * comb(N, t)),
            Q(2**t, outer + gaps * 2**t))


def subset_cost(x, t):
    """Cost from explicit products and the least endpoint over all losses."""
    numerator = sum(prod(row) for j in range(t+1) for row in combinations(x, j))
    denominator = min(prod(1 + v for v in row) for row in combinations(x, t))
    return numerator / denominator


class VisibleLayout(unittest.TestCase):
    def test_preparation_recurrence(self):
        for N in range(1, 10):
            for t in range(N):
                @cache
                def count(j, ones, peak):
                    if j == N:
                        return int(ones - peak <= t)
                    return (count(j+1, ones, peak)
                            + count(j+1, ones+1, max(peak, 2*ones+1-j)))

                support = prefix_support(N, t)
                self.assertEqual(count(0, 0, 0), len(support))
                for word in support:
                    ones = peak = 0
                    probability = Q(1)
                    for j in range(N):
                        parent = count(j, ones, peak)
                        ones += (word >> j) & 1
                        peak = max(peak, 2*ones-j-1)
                        probability *= Q(count(j+1, ones, peak), parent)
                    self.assertEqual(probability, Q(1, len(support)))

    def test_all_prefix_filters(self):
        checks = 0
        for N in range(1, 11):
            for t in range(N):
                n = N - t
                support = prefix_support(N, t)
                p = Q(2**t, len(support))
                self.assertEqual(p > Q(1, 2**n), n >= t + 2)
                if n >= t + 2:
                    lo, hi = count_bounds(N, t)
                    self.assertEqual(p, lo)
                    self.assertLessEqual(p, hi)
                    for w in range(t+1, n):
                        self.assertEqual(sum(x.bit_count() == w for x in support),
                                         comb(N, t))
                else:
                    self.assertEqual(p, Q(1, 2**n))
                for lost in combinations(range(N), t):
                    survivors = [j for j in range(N) if j not in lost]
                    for bits in product((0, 1), repeat=t):
                        erased = sum(bit << j for bit, j in zip(bits, lost))
                        for ell in range(n + 1):
                            selected = sum(1 << i for i in survivors[:ell])
                            x = selected | erased
                            self.assertIn(x, support)
                            self.assertEqual(x.bit_count() - ell, sum(bits))
                            checks += 1
        self.assertEqual(checks, 367009)

    def test_adjacent_layers_need_an_interior_charge(self):
        # At N=3,t=1 the two extreme amplitude rows can be collinear
        # even though the interior row span misses their common ray.
        def det(r, s):
            return r[0]*s[1] - r[1]*s[0]

        for c in (1, 2):
            data = [1 if x.bit_count() < 2 else c for x in range(8)]
            rows = [(data[i], data[i+4]) for i in range(4)]
            self.assertEqual(det(rows[0], rows[3]), 0)
            self.assertEqual(rows[1], rows[2])
            self.assertEqual(det(rows[0], rows[1]), c-1)

    def test_outer_and_middle_costs(self):
        # Independent endpoint enumeration. Reciprocal odds count holes.
        for N in range(4, 10):
            for t in range(1, (N-2)//2+1):
                coefficients = [Q(comb(N, j), comb(t, j)) for j in range(t+1)]
                first = [b-a for a, b in zip(coefficients, coefficients[1:])]
                self.assertTrue(all(d >= 0 for d in first))
                self.assertEqual(first, sorted(first))
                lo, hi = count_bounds(N, t)
                for odds in combinations_with_replacement((Q(1, 3), Q(1), Q(2)), N):
                    required = subset_cost(odds, t) + subset_cost([1/v for v in odds], t)
                    required += N - 2*t - 1
                    self.assertGreaterEqual(required, 1/hi)
                    if all(v == 1 for v in odds):
                        self.assertEqual(required, 1/hi)
                self.assertLessEqual(hi / lo, 1 + Q(N-2*t-1, 2))

    def test_four_call_optimum(self):
        support = {x for x in range(16) if x.bit_count() != 2} | {3, 12}
        self.assertEqual(len(support), 12)
        for lost in range(4):
            mate = lost ^ 1
            all_live = 15 ^ (1 << lost)
            rows = [0, 1 << mate, all_live ^ (1 << mate), all_live]
            powers = []
            for bit in (0, 1):
                strings = [y | (bit << lost) for y in rows]
                self.assertTrue(set(strings) <= support)
                powers.append([x.bit_count() for x in strings])
            # Every matrix unit sees precisely its intended phase difference.
            for i, j in product(range(4), repeat=2):
                self.assertEqual([w[i]-w[j] for w in powers], [i-j, i-j])
            # At weight two the selected lost-one and lost-zero preimages
            # have to be charged to distinct cells, one for each hidden bit.
            preimages = {rows[1] | (1 << lost), rows[2]}
            self.assertEqual(preimages, {3, 12})
        p = Q(2, len(support))
        self.assertEqual(p, Q(1, 6))
        self.assertEqual(count_bounds(4, 1), (Q(1, 7), p))
        self.assertEqual(Q(2, len(prefix_support(4, 1))), Q(1, 7))
        self.assertEqual(subset_cost([Q(1)]*4, 1) * 2 + 1, 1/p)

    def test_near_half_loss_squeeze(self):
        # n-t grows as N^(1/4). Check the finite upper/lower squeeze
        # using exact tail counts and the omitted central layers.
        previous = None
        for root in (2, 4, 6, 8):
            N = root**4
            t = (N - root)//2
            n = N - t
            low, high = count_bounds(N, t)
            missing = sum(comb(N, j) for j in range(t+1, n))
            self.assertLessEqual(missing, (n-t-1)*comb(N, N//2))
            scale = 2**n
            self.assertGreater(low * scale, 1)
            self.assertLessEqual(low, high)
            self.assertLessEqual(high * scale, Q(2**N, 2**N - missing))
            if previous is not None:
                self.assertLess(high * scale, previous)
            previous = high * scale


if __name__ == "__main__":
    unittest.main()
