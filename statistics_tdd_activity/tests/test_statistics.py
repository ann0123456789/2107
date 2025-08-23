import unittest

from src.statistics import *

class TestStatistics(unittest.TestCase):
    def setUp(self):
        self.stat = Statistics()

    def test_sum_two_positive_numbers(self):
        data = [1, 2]
        self.assertEqual(self.stat.sum(data), 3)

    def test_sum_positive_and_negative(self):
        data = [1, -2]
        self.assertEqual(self.stat.sum(data), -1)

    def test_sum_two_negative_numbers(self):
        data = [-1, -2]
        self.assertEqual(self.stat.sum(data), -3)

    def test_sum_positive_numbers(self):
        data = [1, 2, 3, 4]
        self.assertEqual(self.stat.sum(data), 10)

    def test_sum_with_negatives(self):
        data = [1, -2, 3, -4]
        self.assertEqual(self.stat.sum(data), -2)

    def test_sum_empty_list(self):
        data = []
        self.assertEqual(self.stat.sum(data), 0)