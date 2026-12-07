"""Exact certificates for maximal-batch retrieval after fixed flagged losses."""

import unittest
from fractions import Fraction
from itertools import combinations
from math import comb, prod


def character(label, mask):
    return (-1) ** ((label & mask).bit_count() % 2)


def layout_class_sizes(probes, losses):
    counts = [probes // (2**losses)] * (2**losses)
    for index in range(losses):
        basis = 1 << index
        population = sum(count for label, count in enumerate(counts) if label & basis)
        counts[basis] += 1 - population % 2
    counts[0] += probes - sum(counts)
    return counts


def surviving_labels(sizes, losses):
    counts = sizes.copy()
    for index in range(losses):
        counts[1 << index] -= 1
    return [label for label, count in enumerate(counts) for _ in range(count)]


def mean_sign(survivors, negatives, charge):
    start = max(0, charge - (survivors - negatives))
    stop = min(charge, negatives)
    signed_count = sum((-1)**j * comb(negatives, j)
                       * comb(survivors-negatives, charge-j)
                       for j in range(start, stop+1))
    return Fraction(signed_count, comb(survivors, charge))


def charge_profile(probes, losses):
    survivors = probes-losses
    low, high = losses//2, (losses+1)//2
    targets = [Fraction(2*losses, probes)**max(low-q, q-high, 0)
               for q in range(losses+1)]
    weights = [max(targets[q]/comb(survivors, m-q)
                   for q in range(losses+1) if 0 <= m-q <= survivors)
               for m in range(probes+1)]
    normalizer = sum(comb(probes, m)*value for m, value in enumerate(weights))
    return targets, weights, normalizer


def invert(matrix):
    """Gauss–Jordan inversion of a small rational Gram matrix."""
    size = len(matrix)
    rows = [list(row) + [Fraction(i == j) for j in range(size)]
            for i, row in enumerate(matrix)]
    for j in range(size):
        pivot = next(i for i in range(j, size) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        scale = rows[j][j]
        rows[j] = [x/scale for x in rows[j]]
        for i in range(size):
            if i != j:
                scale = rows[i][j]
                rows[i] = [x-scale*y for x, y in zip(rows[i], rows[j])]
    return [row[size:] for row in rows]


class FixedLossMaximalBatchTest(unittest.TestCase):
    def certificate(self, probes, losses):
        survivors = probes - losses
        sizes = layout_class_sizes(probes, losses)
        self.assertGreaterEqual(min(sizes), 0)
        good = Fraction(prod(sizes[1 << i] for i in range(losses)), comb(probes, losses))
        self.assertGreater(good, 0)
        labels = surviving_labels(sizes, losses)
        negative_sites = [sum(character(label, mask) == -1 for label in labels)
                          for mask in range(2**losses)]
        self.assertTrue(all(count % 2 == 0 for count in negative_sites))
        targets, weights, normalizer = charge_profile(probes, losses)
        self.assertEqual(weights[:losses+1], targets)
        self.assertEqual(weights, weights[::-1])
        filter_multiple = Fraction(1)
        worst_gram_bound = Fraction(1)
        for charge in range(1, survivors):
            lower = 1 - sum(abs(mean_sign(survivors, d, charge)) for d in negative_sites[1:])
            worst_gram_bound = min(worst_gram_bound, lower)
            inverse_cost = Fraction(0)
            for q, target in enumerate(targets):
                diagonal = comb(survivors, charge)*weights[charge+q]
                self.assertGreaterEqual(diagonal, target)
                inverse_cost += comb(losses, q)*target/diagonal
            filter_multiple = min(filter_multiple, lower/inverse_cost)
        self.assertGreater(filter_multiple, 0)
        hidden_mass = sum(comb(losses, q)*target for q, target in enumerate(targets))
        probability = good*filter_multiple*hidden_mass/normalizer
        upper = sum(Fraction(comb(losses, q), max(comb(probes, q), comb(probes, losses-q)))
                    for q in range(losses+1))
        if losses == 2:
            harmonic = sum(Fraction(1, m) for m in range(1, probes))
            upper = min(upper, Fraction(2, comb(probes, 2)) + 1/((probes-1)*harmonic))
        self.assertLessEqual(probability, upper)
        self.assertGreater(probability, Fraction(1, 2**survivors))
        return good, worst_gram_bound, probability

    def test_sixteen_probe_separation(self):
        self.assertEqual(self.certificate(16, 2),
                         (Fraction(5, 24), Fraction(4, 7), Fraction(90200, 78898617)))

    def test_fixed_loss_certificates_and_unequal_class_sizes(self):
        for probes, losses in [(17, 2), (32, 3), (37, 3), (131, 4)]:
            with self.subTest(probes=probes, losses=losses):
                self.certificate(probes, losses)

    def test_explicit_hidden_branch_directions_and_common_response(self):
        probes, losses = 16, 2
        sizes = layout_class_sizes(probes, losses)
        labels = surviving_labels(sizes, losses)
        survivors = len(labels)
        hidden = range(2**losses)
        negatives = [sum(character(label, b) == -1 for label in labels) for b in hidden]
        for charge in range(survivors+1):
            # Build the actual Gram before comparison with the coefficient formula.
            signed_sums = [0 for _ in hidden]
            for occupied in combinations(labels, charge):
                mask = 0
                for label in occupied:
                    mask ^= label
                for b in hidden:
                    signed_sums[b] += character(mask, b)
            actual = [Fraction(value, comb(survivors, charge)) for value in signed_sums]
            self.assertEqual(actual, [mean_sign(survivors, d, charge) for d in negatives])
            if charge in (0, survivors):
                self.assertEqual(actual, [1]*len(hidden))
                continue
            gram = [[actual[a ^ b] for b in hidden] for a in hidden]
            inverse = invert(gram)
            # The normalized dual row synthesizes any prescribed hidden-string
            # responses. Check each basis coefficient to cover the exact square-root
            # response and its normalization on every data-charge sector.
            for a in hidden:
                for b in hidden:
                    self.assertEqual(sum(inverse[a][c]*gram[c][b] for c in hidden),
                                     int(a == b))

    def test_fixed_pair_layout_frequency(self):
        sizes = layout_class_sizes(16, 2)
        labels = [label for label, count in enumerate(sizes) for _ in range(count)]
        good_pairs = sum({a, b} == {1, 2} for a, b in combinations(labels, 2))
        self.assertEqual(Fraction(good_pairs, comb(16, 2)), Fraction(5, 24))


if __name__ == "__main__":
    unittest.main()
