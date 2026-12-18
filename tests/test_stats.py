import unittest

from src.stats import average, median, percentage


class TestStats(unittest.TestCase):
    def test_average_basic(self):
        self.assertEqual(average([10, 20, 30]), 20.0)

    def test_median_odd_and_even(self):
        self.assertEqual(median([3, 1, 2]), 2)
        self.assertEqual(median([4, 1, 3, 2]), 2.5)

    def test_percentage_basic(self):
        self.assertEqual(percentage(25, 100), 25.0)


if __name__ == "__main__":
    unittest.main()
