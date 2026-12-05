import unittest
from calc.arrays import binary_search

class SearchTests(unittest.TestCase):

    def test_found(self):
        values = [1, 3, 5, 7, 9]
        target = 5

        index = binary_search(values, target)

        self.assertIsNotNone(index)
        self.assertEqual(values[index], target)

    def test_not_found(self):
        values = [1, 3, 5, 7, 9]

        self.assertIsNone(
            binary_search(values, 4)
        )

    def test_first_element(self):
        values = [1, 3, 5]

        self.assertEqual(
            binary_search(values, 1),
            0
        )

    def test_duplicates(self):
        values = [1, 2, 2, 2, 5]

        index = binary_search(values, 2)

        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

if __name__ == "__main__":
    unittest.main()