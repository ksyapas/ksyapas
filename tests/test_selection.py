import unittest
from calc.selection import statistic

class StatisticTests(unittest.TestCase):
    def test_example(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        for k, expected in [(1, 11), (4, 35), (9, 87)]:
            with self.subTest(k=k):
                values = original[:]
                self.assertEqual(
                    statistic(values, k, seed=1),
                    expected
                )
    def test_single(self):
        self.assertEqual(statistic([7], 1), 7)
    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(
            statistic(values, 2, seed=1),
            2
        )
    def test_invalid_rank(self):
        for k in [0, -1, 4, 1.5, True]:
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)
    def test_empty(self):
        with self.assertRaises(ValueError):
            statistic([], 1)
    def test_all_ranks(self):
        arrays = [
            [2, 1],
            [3, 1, 2],
            [5, -1, 2, 2],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [-5, -2, -8],
            [7, 7, 7, 7]
        ]
        for original in arrays:
            expected = sorted(original)
            for seed in [1, 2, 3]:
                for k in range(1, len(original) + 1):
                    with self.subTest(
                        original=original,
                        k=k,
                        seed=seed
                    ):
                        values = original[:]
                        result = statistic(values, k, seed)
                        self.assertEqual(
                            result,
                            expected[k - 1]
                        )
                        self.assertEqual(
                            sorted(values),
                            expected
                        )
if __name__ == "__main__":
    unittest.main()