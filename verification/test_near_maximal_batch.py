"""Exact finite checks for near-maximal phase retrieval after one erasure."""

from fractions import Fraction
from itertools import product
from math import comb
from unittest import TestCase

from test_charge_profiles import independent_probe_weights, window_overlap
from test_maximal_batch import graph_branch_counts, graph_overlap, weight_profile


def truncated_profile(probe_count, cutoff):
    if cutoff == 0:
        return weight_profile(probe_count)
    masses = tuple(
        Fraction(probe_count**2, charge * (probe_count - charge))
        if cutoff <= charge <= probe_count - cutoff else Fraction(0)
        for charge in range(probe_count + 1)
    )
    total = sum(masses)
    return tuple(mass / total for mass in masses), total


def accepted_phase_terms(responses, shifts, data_weight, other_weight, scale):
    """Collect the Fourier coefficients of one accepted data matrix unit."""
    terms = {}
    left = {(shift, bit): responses[shift + data_weight][bit] for shift in shifts
            for bit in (0, 1)}
    right = {(shift, bit): responses[shift + other_weight][bit] for shift in shifts
             for bit in (0, 1)}
    # Shift labels are measured/discarded and erased bits are a mixture.
    for shift, bit in left.keys() & right.keys():
        coherence = sum(a * b for a, b in zip(left[shift, bit], right[shift, bit]))
        power = (shift + data_weight) - (shift + other_weight)
        terms[power] = terms.get(power, Fraction(0)) + scale * coherence
    return terms


class NearMaximalBatchTests(TestCase):
    def test_every_site_and_data_weight_coherence(self):
        cases = ((6, 1, 0), (8, 1, 0), (8, 3, 1), (9, 3, 1))
        for probe_count, slack, cutoff in cases:
            survivors = probe_count - 1
            data_count = survivors - slack
            shifts = range(cutoff, slack - cutoff + 1)
            weights, total = truncated_profile(probe_count, cutoff)
            rho = max(abs(graph_overlap(probe_count, charge))
                      for charge in range(1, survivors))
            scale = (1 - rho) / total
            probability = 2 * len(shifts) * scale

            for erased_site in range(probe_count):
                counts = graph_branch_counts(probe_count, erased_site)
                responses = {}
                for charge in range(cutoff, survivors - cutoff + 1):
                    with self.subTest(
                        probe_count=probe_count, cutoff=cutoff,
                        erased_site=erased_site, charge=charge
                    ):
                        positive, negative = counts[charge]
                        count = comb(survivors, charge)
                        overlap = Fraction(positive - negative, count)
                        self.assertEqual(overlap, graph_overlap(probe_count, charge))
                        alpha = count * weights[charge] / comb(probe_count, charge)
                        beta = count * weights[charge + 1] / comb(probe_count, charge + 1)
                        if charge in (0, survivors):
                            self.assertEqual((positive, negative), (1, 0))
                            self.assertEqual(alpha, beta)
                            self.assertGreaterEqual(alpha, scale)
                            responses[charge] = ((Fraction(1),), (Fraction(1),))
                            continue

                        self.assertEqual(alpha, Fraction(probe_count, charge) / total)
                        self.assertEqual(beta, Fraction(probe_count, survivors - charge) / total)
                        self.assertGreater(positive, 0)
                        self.assertGreater(negative, 0)
                        if cutoff:
                            # The diagonal entries and determinant of G - scale I.
                            self.assertGreaterEqual(alpha, scale)
                            self.assertGreaterEqual(beta, scale)
                            self.assertGreaterEqual(
                                (alpha - scale) * (beta - scale),
                                overlap**2 * alpha * beta,
                            )
                        else:
                            # This diagonal lower bound on G dominates scale J.
                            self.assertLessEqual(
                                scale * (1 / alpha + 1 / beta), 1 - abs(overlap)
                            )

                        # Divide the two dual rows by their respective original
                        # branch amplitudes and remove the common sqrt(scale).
                        # Summing within each sign class gives the response to
                        # each actual branch as an exact rational coefficient.
                        dual_plus = (Fraction(1, 2 * positive),) * 2
                        dual_minus = (Fraction(1, 2 * negative), Fraction(-1, 2 * negative))
                        zero = tuple(positive * a + negative * b
                                     for a, b in zip(dual_plus, dual_minus))
                        one = tuple(positive * a - negative * b
                                    for a, b in zip(dual_plus, dual_minus))
                        self.assertEqual(zero, (1, 0))
                        self.assertEqual(one, (0, 1))
                        responses[charge] = (zero, one) if cutoff else ((sum(zero),), (sum(one),))

                for left, right in product(range(data_count + 1), repeat=2):
                    terms = accepted_phase_terms(responses, shifts, left, right, scale)
                    self.assertEqual(terms, {left - right: probability})
            if (probe_count, slack) == (8, 1):
                self.assertEqual(probability, Fraction(30, 383))
                # Compare with the squared product-probe ceiling, exactly.
                self.assertGreater(probability**2, Fraction(2 * survivors, 4**(survivors - 1)))

    def test_eight_probe_revealed_bit_primal_and_dual(self):
        probe_count = 8
        data_count = 6
        mass = tuple(Fraction(x, 100) for x in (3, 24, 12, 8, 6, 8, 12, 24, 3))
        self.assertEqual(sum(mass), 1)
        exposed_branch = (
            tuple(mass[charge] * Fraction(probe_count - charge, probe_count)
                  for charge in range(probe_count)),
            tuple(mass[charge + 1] * Fraction(charge + 1, probe_count)
                  for charge in range(probe_count)),
        )
        lower = sum(min(branch[shift:shift + data_count + 1])
                    for branch in exposed_branch for shift in (0, 1))
        self.assertEqual(lower, Fraction(3, 25))

        # Each list assigns a probability distribution to the constraints for
        # one shift and erased bit. Their weighted sum is the upper bound.
        dual = {
            (0, 0): ((0, 3), (4, 3), (5, 7), (6, 12)),
            (0, 1): ((0, 24), (2, 1)),
            (1, 0): ((5, 1), (7, 24)),
            (1, 1): ((1, 12), (2, 7), (3, 3), (7, 3)),
        }
        coefficient = [Fraction(0)] * (probe_count + 1)
        for (shift, bit), terms in dual.items():
            self.assertEqual(sum(value for _, value in terms), 25)
            for charge, value in terms:
                self.assertIn(charge, range(shift, shift + data_count + 1))
                multiplicity = (charge + 1) if bit else (probe_count - charge)
                coefficient[charge + bit] += Fraction(value * multiplicity, 25 * probe_count)
        self.assertEqual(coefficient, [Fraction(3, 25)] * (probe_count + 1))

    def test_product_upper_bound_with_biased_and_fair_inputs(self):
        for survivors in range(3, 18):
            fair = independent_probe_weights([Fraction(1, 2)] * survivors)
            biased = independent_probe_weights(
                [Fraction(1 + (site % 4), 5) for site in range(survivors)]
            )
            for slack in range(survivors):
                with self.subTest(survivors=survivors, slack=slack):
                    data_count = survivors - slack
                    self.assertGreaterEqual(
                        window_overlap(fair, data_count), Fraction(1, 2**survivors)
                    )
                    bound = Fraction(
                        sum(comb(survivors, j) for j in range(slack + 1)), 2**data_count
                    )
                    for weights in (fair, biased):
                        self.assertLessEqual(window_overlap(weights, data_count), bound)
