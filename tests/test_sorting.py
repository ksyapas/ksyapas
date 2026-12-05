import unittest
from calc.sorting import METHODS

class SortingTests(unittest.TestCase):

    def test_all_sortings(self):
        arrays = [
            [5, 2, 8, 1, 2],
            [7],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [-5, 0, 3, -2],
            [4, 4, 4, 4],
            [-100, 100, 0]
        ]

        for method, function in METHODS.items():

            for descending in [False, True]:

                for original in arrays:

                    with self.subTest(
                        method=method,
                        descending=descending,
                        original=original
                    ):
                        values = original[:]

                        expected = sorted(
                            original,
                            reverse=descending
                        )

                        result = function(
                            values,
                            descending
                        )

                        self.assertEqual(values, expected)

                        self.assertIsNone(result)

if __name__ == "__main__":
    unittest.main()