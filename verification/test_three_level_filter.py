"""Exact two-gate retrieval with eight qutrits and two position flags."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from random import Random
import unittest


LEVELS = range(3)
HIDDEN = list(product(LEVELS, repeat=2))
INPUT = {m for m in product(range(1, 6), repeat=3) if sum(m) == 8}
KEEP = set(permutations((1, 2, 3))) | {(2, 2, 2)}
GAMMA = F(1, 4)


def counts(word):
    return tuple(word.count(i) for i in LEVELS)


def size(m):
    return factorial(sum(m)) // prod(factorial(v) for v in m)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def difference(a, b):
    return tuple(x-y for x, y in zip(a, b))


def merge(survivor, erased, positions):
    word = list(survivor)
    for index, letter in zip(positions, erased):
        word.insert(index, letter)
    return tuple(word)


def inverse(gram):
    n = len(gram)
    rows = [row + [F(i == j) for j in range(n)] for i, row in enumerate(gram)]
    for i in range(n):
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i])]
    return [row[n:] for row in rows]


class ThreeLevelFilterTests(unittest.TestCase):
    def check_block(self, columns):
        d = len(columns[0])
        gram = [[F(sum(x*y for x, y in zip(u, v)), d) for v in columns]
                for u in columns]
        # Positive Schur pivots certify G > gamma I, hence norm(B) <= 1.
        residual = [[x-GAMMA*(i == j) for j, x in enumerate(row)]
                    for i, row in enumerate(gram)]
        while residual:
            pivot = residual[0][0]
            self.assertGreater(pivot, 0)
            residual = [[x-row[0]*y/pivot for x, y in zip(row[1:], residual[0][1:])]
                        for row in residual[1:]]

        # For every possible input column v, the survivor-only operation first
        # forms all overlaps A^T v, then mixes them by G^-1. Omit sqrt(gamma).
        for flag, row in enumerate(inverse(gram)):
            for hidden, overlaps in enumerate(gram):
                response = sum(x*y for x, y in zip(row, overlaps))
                self.assertEqual(response, int(flag == hidden))
        return gram

    def test_survivor_only_filter(self):
        rng = Random(1)
        signs = {word: 1 if rng.random() < .5 else -1
                 for word in product(LEVELS, repeat=8)}
        self.assertEqual(len(INPUT), 18)
        survivors = {j: [s for s in product(LEVELS, repeat=6) if counts(s) == j]
                     for j in KEEP}
        for positions in combinations(range(8), 2):
            for j, words in survivors.items():
                self.assertEqual(len(words), size(j))
                columns = []
                for erased in HIDDEN:
                    self.assertIn(add(j, counts(erased)), INPUT)
                    columns.append([signs[merge(s, erased, positions)] for s in words])
                gram = self.check_block(columns)
                if positions == (0, 1) and j == (3, 1, 2):
                    # Equal counts, different strings. A transpose alone leaks.
                    self.assertEqual(gram[HIDDEN.index((0, 1))][HIDDEN.index((1, 0))],
                                     F(1, 3))

    def test_accepted_channel(self):
        # Once the first contraction flags the string, the remaining weights
        # depend only on its counts. All erasure positions give the same law.
        for pair in permutations(LEVELS, 2):
            data = list(product(pair, repeat=2))
            shifts = {difference(j, counts(data[0])) for j in KEEP}
            valid = [r for r in shifts if all(add(r, counts(w)) in KEEP for w in data)]
            self.assertEqual(len(valid), 1)
            shift = valid[0]
            charges = [add(shift, counts(w)) for w in data]
            total = F(0)
            for erased in HIDDEN:
                powers = [add(j, counts(erased)) for j in charges]
                masses = [F(size(j), len(INPUT)*size(m)) for j, m in zip(charges, powers)]
                common = min(masses)
                self.assertEqual(common, min(masses[0], masses[-1]))
                for a, w in enumerate(data):
                    # Nonnegative equalizer amplitudes. Compare their squares.
                    attenuation = common/masses[a]
                    self.assertLessEqual(attenuation, 1)
                    self.assertEqual(GAMMA*masses[a]*attenuation, GAMMA*common)
                    for b, v in enumerate(data):
                        # Every matrix unit, including the two weight-one labels.
                        self.assertEqual(difference(powers[a], powers[b]),
                                         difference(counts(w), counts(v)))
                total += GAMMA*common

            # Independently group the nine strings into six sampling outcomes.
            grouped = F(0)
            for q in set(map(counts, HIDDEN)):
                law = [F(prod(comb(u+v, v) for u, v in zip(j, q)), comb(8, 2))
                       for j in charges]
                grouped += GAMMA*min(law)/len(INPUT)
            self.assertEqual(grouped, total)
            self.assertEqual(total, F(1, 63))


if __name__ == '__main__':
    unittest.main()
