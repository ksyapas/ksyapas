import unittest
from calc.arrays import shuffle

class ShuffleTests(unittest.TestCase):

    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]

        result = shuffle(values, seed=1)

        self.assertIsNone(result)

        self.assertEqual(
            sorted(values),
            sorted(original)
        )

        self.assertEqual(
            len(values),
            len(original)
        )

    def test_empty(self):
        values = []

        self.assertIsNone(shuffle(values))
        self.assertEqual(values, [])

    def test_single(self):
        values = [7]

        self.assertIsNone(shuffle(values))
        self.assertEqual(values, [7])

    def test_equal_values(self):
        values = [5, 5, 5, 5]

        shuffle(values, seed=1)

        self.assertEqual(values, [5, 5, 5, 5])

    def test_same_seed(self):
        original = [1, 2, 3, 4, 5]

        first = original[:]
        second = original[:]

        shuffle(first, seed=1)
        shuffle(second, seed=1)

        self.assertEqual(first, second)

if __name__ == "__main__":
    unittest.main()