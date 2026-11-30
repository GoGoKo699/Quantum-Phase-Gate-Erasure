"""Exact checks of the flagged graph probe and decoder at maximal batch size."""

from fractions import Fraction
from itertools import product
from math import comb
from unittest import TestCase

from test_charge_profiles import independent_probe_weights, window_overlap


def weight_profile(probe_count):
    endpoint = Fraction(probe_count, probe_count - 1)
    masses = (endpoint,) + tuple(
        Fraction(probe_count**2, charge * (probe_count - charge))
        for charge in range(1, probe_count)
    ) + (endpoint,)
    total = sum(masses)
    return tuple(mass / total for mass in masses), total


def graph_overlap(probe_count, charge):
    degree = 2 * (probe_count // 4)
    survivors = probe_count - 1
    signed_count = sum(
        (-1)**neighbor_weight * comb(degree, neighbor_weight)
        * comb(survivors - degree, charge - neighbor_weight)
        for neighbor_weight in range(
            max(0, charge - (survivors - degree)), min(degree, charge) + 1
        )
    )
    return Fraction(signed_count, comb(survivors, charge))


def graph_branch_counts(probe_count, erased_site):
    # Enumerate the original phased basis strings. Divide the branch phase for
    # erased bit one by the phase for erased bit zero at fixed survivors.
    half_degree = probe_count // 4
    edges = tuple(
        (left, right)
        for left in range(probe_count)
        for right in range(left + 1, probe_count)
        if min(right - left, probe_count - right + left) <= half_degree
    )
    counts = [[0, 0] for _ in range(probe_count)]
    for survivors in product((0, 1), repeat=probe_count - 1):
        pre = survivors[:erased_site]
        post = survivors[erased_site:]
        full_zero = pre + (0,) + post
        full_one = pre + (1,) + post
        sign_difference = sum(
            full_one[left] * full_one[right] - full_zero[left] * full_zero[right]
            for left, right in edges
        ) % 2
        counts[sum(survivors)][sign_difference] += 1
    return counts


class MaximalBatchTests(TestCase):
    def test_exact_overlap_bound_and_probability_interval(self):
        for probe_count in range(4, 102):
            rho = max(
                abs(graph_overlap(probe_count, charge))
                for charge in range(1, probe_count - 1)
            )
            half = probe_count // 2
            bound = Fraction(1, half)
            if probe_count % 2 and half % 2:
                bound = max(bound, Fraction(2, half + 1))
            _, total = weight_profile(probe_count)
            harmonic_total = 2 + sum(
                Fraction(probe_count, min(charge, probe_count - charge))
                for charge in range(1, probe_count)
            )
            with self.subTest(probe_count=probe_count):
                harmonic = sum(
                    Fraction(1, charge) for charge in range(1, probe_count)
                )
                self.assertEqual(
                    total, 2 * probe_count * harmonic + Fraction(2 * probe_count, probe_count - 1)
                )
                self.assertLessEqual(rho, bound)
                self.assertLess(rho, 1)
                self.assertLessEqual(2 * (1 - rho) / total, 2 / harmonic_total)

    def test_every_physical_flag_and_data_coherence_at_small_sizes(self):
        for probe_count in range(4, 10):
            weights, total = weight_profile(probe_count)
            rho = max(
                abs(graph_overlap(probe_count, charge))
                for charge in range(1, probe_count - 1)
            )
            target_probability = (1 - rho) / total
            survivors = probe_count - 1
            for erased_site in range(probe_count):
                branches = {}
                counts = graph_branch_counts(probe_count, erased_site)
                for charge, (positive, negative) in enumerate(counts):
                    with self.subTest(
                        probe_count=probe_count, erased_site=erased_site, charge=charge
                    ):
                        count = comb(survivors, charge)
                        self.assertEqual(positive + negative, count)
                        overlap = Fraction(positive - negative, count)
                        self.assertEqual(overlap, graph_overlap(probe_count, charge))
                        zero = weights[charge] / comb(probe_count, charge)
                        one = weights[charge + 1] / comb(probe_count, charge + 1)
                        if charge in (0, survivors):
                            self.assertEqual((positive, negative), (1, 0))
                            self.assertEqual(zero, one)
                            self.assertLessEqual(target_probability, zero)
                            branches[charge] = (Fraction(1), Fraction(1))
                            continue

                        # Expand the physical filter on each parity class as
                        # sqrt(target_probability) * (r/sqrt(zero)+s/sqrt(one)).
                        # Integer sign sums recover the response coefficients.
                        plus_zero = plus_one = Fraction(1, 2 * positive)
                        minus_zero = Fraction(1, 2 * negative)
                        minus_one = -minus_zero
                        zero_response = (positive * plus_zero + negative * minus_zero,
                                         positive * plus_one + negative * minus_one)
                        one_response = (positive * plus_zero - negative * minus_zero,
                                        positive * plus_one - negative * minus_one)
                        self.assertEqual(zero_response[1], 0)
                        self.assertEqual(one_response[0], 0)

                        # Check trace nonincrease using the rational lower
                        # bound on the Gram matrix, avoiding irrational overlap
                        # factors in the exact norm of the minimum-norm row.
                        alpha, beta = count * zero, count * one
                        self.assertEqual(alpha, Fraction(probe_count, charge) / total)
                        self.assertEqual(beta, Fraction(probe_count, survivors - charge) / total)
                        self.assertLessEqual(
                            target_probability * (1 / alpha + 1 / beta),
                            1 - abs(overlap),
                        )
                        branches[charge] = (zero_response[0], one_response[1])
                joint_data = {
                    ("0" * survivors, 0): 1,
                    ("1" * survivors, 1): -1,
                    ("01" + "0" * (survivors - 2), 0): 2,
                    ("10" + "0" * (survivors - 2), 1): 3,
                }
                accepted = {}
                expected = {}
                for (left, right) in product(joint_data, repeat=2):
                    left_data, _ = left
                    right_data, _ = right
                    coeff = joint_data[left] * joint_data[right]
                    data_power = left_data.count("1") - right_data.count("1")
                    expected[left, right, data_power] = 2 * target_probability * coeff
                    for left_charge, right_charge in product(branches, repeat=2):
                        if left_charge != left_data.count("1") or right_charge != right_data.count("1"):
                            continue
                        branch_overlap = sum(
                            a * b for a, b in zip(branches[left_charge], branches[right_charge])
                        )
                        accepted[left, right, left_charge - right_charge] = (
                            target_probability * coeff * branch_overlap
                        )
                self.assertEqual(accepted, expected)

    def test_product_probe_frontier(self):
        for survivors in range(1, 12):
            fair = independent_probe_weights([Fraction(1, 2)] * survivors)
            self.assertEqual(window_overlap(fair, survivors), Fraction(1, 2**survivors))
            biased = independent_probe_weights([Fraction(1, 3)] * survivors)
            self.assertLess(window_overlap(biased, survivors), Fraction(1, 2**survivors))

    def test_eight_probe_separation(self):
        _, total = weight_profile(8)
        rho = max(abs(graph_overlap(8, charge)) for charge in range(1, 7))
        self.assertEqual(2 * (1 - rho) / total, Fraction(15, 383))
        self.assertGreater(Fraction(15, 383), Fraction(1, 128))
