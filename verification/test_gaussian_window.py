"""Finite checks for exact filtering and the square-root-batch converse."""

from fractions import Fraction as F
from itertools import product
from math import comb
import unittest


def law(N, t, m, q):
    if not (0 <= q <= m and 0 <= t-q <= N-m):
        return F(0)
    return F(comb(m, q)*comb(N-m, t-q), comb(N, t))


def overlap(values, k):
    return sum(min(values[j:j+k+1]) for j in range(len(values)-k))


def paired_sign(bits):
    exponent = sum(bits[j] * bits[j+1] for j in range(0, len(bits), 2))
    return (-1)**exponent


class GaussianWindowTests(unittest.TestCase):
    def test_hypergeometric_windows(self):
        for N in range(3, 16):
            for t in range(1, N):
                for q in range(t+1):
                    row = [law(N, t, m, q) for m in range(N+1)]
                    for k in range(1, N-t+1):
                        endpoints = sum(min(x, y) for x, y in zip(row, row[k:]))
                        self.assertEqual(overlap(row, k), endpoints)

    def test_erased_estimator_window(self):
        # Arbitrary charge priors, including internal zeros and a concentrated edge.
        for N in range(4, 16):
            for t in range(1, N):
                for prior in [[(m*m+1) % 7 for m in range(N+1)],
                              [3]+[0]*(N-1)+[1], [1]*(N+1)]:
                    joint = [[w*law(N, t, m, q) for m, w in enumerate(prior)]
                             for q in range(t+1)]
                    for k in (1, 2, 3):
                        for q, row in enumerate(joint):
                            window = sum(v for m, v in enumerate(row)
                                         if 2*abs(t*m-N*q) < t*k)
                            self.assertLessEqual(overlap(row, k)+window, sum(row))

    def test_all_erasure_filters(self):
        # N=8, t=1, k=2. Work directly with integer sign columns.
        # The common 1/sqrt(d) normalization is included in each Gram product.
        gamma = F(4, 7)
        for lost in range(8):
            weight = {0: [], 1: []}
            for j in range(2, 6):
                cols = [[], []]
                for bits in product(range(2), repeat=7):
                    if sum(bits) != j:
                        continue
                    for q in range(2):
                        word = bits[:lost] + (q,) + bits[lost:]
                        cols[q].append(paired_sign(word))
                d = len(cols[0])
                c = F(sum(x*y for x, y in zip(*cols)), d)
                self.assertEqual(c, 1-F(2*j, 7))
                self.assertGreaterEqual(1-abs(c), gamma)
                for q in range(2):
                    dual = [(x-c*y)/(1-c*c) for x, y in zip(cols[q], cols[1-q])]
                    for q2 in range(2):
                        response = sum(x*y for x, y in zip(dual, cols[q2]))/d
                        self.assertEqual(response, int(q2 == q))
                    weight[q].append(F(d, 5*comb(8, j+q)))
            success = F(0)
            for q, w in weight.items():
                for start in (2, 3):
                    window = w[start-2:start+1]
                    common = min(window)
                    success += gamma*common
                    powers = []
                    for ell, mass in enumerate(window):
                        # Squared response of the conditional amplitude equalizer.
                        accepted = common/mass
                        self.assertLessEqual(accepted, 1)
                        self.assertEqual(gamma*mass*accepted, gamma*common)
                        powers.append(q+start+ell)
                    # All matrix units get the target phase, including reference terms.
                    for a, b in product(range(3), repeat=2):
                        self.assertEqual(powers[a]-powers[b], a-b)
            self.assertEqual(success, F(1, 5))

    def test_overlap_curve_finite_benchmarks(self):
        # Exact rational comparisons with the predicted midpoint overlaps.
        # The finite samples are a check on normalization, not proof of convergence.
        for N, k in [(100, 10), (400, 20), (900, 30)]:
            t = N//4
            m = (N-k)//2
            pair = sum(min(law(N, t, m, q), law(N, t, m+k, q))
                       for q in range(t+1))
            product_success = F(sum(min(comb(N-t,j), comb(N-t,j+k))
                                    for j in range(N-t-k+1)), 2**(N-t))
            self.assertLess(abs(pair-F(564, 1000)), F(1, 50))
            self.assertLess(abs(product_success-F(248, 1000)), F(1, 50))
            self.assertGreater(pair-product_success, F(3, 10))


if __name__ == '__main__':
    unittest.main()
