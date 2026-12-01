import unittest
from src.algorithms import brute_force, divide_and_conquer, kadane


class TestAlgorithms(unittest.TestCase):

    def setUp(self):
        self.algorithms = [brute_force, divide_and_conquer, kadane]

    def test_normal_prices(self):
        for algorithm in self.algorithms:
            self.assertEqual(algorithm([10, 5, 8, 15, 12]), (10, 1, 3))

    def test_increasing_prices(self):
        for algorithm in self.algorithms:
            self.assertEqual(algorithm([1, 2, 3, 4, 5]), (4, 0, 4))

    def test_decreasing_prices(self):
        for algorithm in self.algorithms:
            self.assertEqual(algorithm([5, 4, 3, 2, 1]), (0, None, None))

    def test_empty_list(self):
        for algorithm in self.algorithms:
            self.assertEqual(algorithm([]), (0, None, None))

    def test_single_price(self):
        for algorithm in self.algorithms:
            self.assertEqual(algorithm([10]), (0, None, None))


if __name__ == "__main__":
    unittest.main()