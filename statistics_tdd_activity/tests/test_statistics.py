import unittest

from src.statistics import *

class TestStatistics(unittest.TestCase):
    def setUp(self):
        self.stat = Statistics()

    # test for sum method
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
        self.assertIsNone(self.stat.sum(data))

    # test for mean method
    def test_mean_two_positive_numbers(self):
        data = [1, 2]
        self.assertEqual(self.stat.mean(data), 1.5)
    
    def test_mean_positive_and_negative(self):
        data = [1, -2]
        self.assertEqual(self.stat.mean(data), -0.5)
    
    def test_mean_two_negative_numbers(self):
        data = [-1, -2]
        self.assertEqual(self.stat.mean(data), -1.5)
    
    def test_mean_positive_numbers(self):
        data = [1, 2, 3, 4]
        self.assertEqual(self.stat.mean(data), 2.5)

    def test_mean_with_negatives(self):
        data = [1, -2, 3, -4]
        self.assertEqual(self.stat.mean(data), -0.5)
    
    def test_mean_empty_list(self):
        data = []
        self.assertIsNone(self.stat.mean(data))
    
    # test for minimum method
    def test_minimum_two_positive_numbers(self):
        data = [1, 2]
        self.assertEqual(self.stat.minimum(data), 1)
    
    def test_minimum_positive_and_negative(self):
        data = [1, -2]
        self.assertEqual(self.stat.minimum(data), -2)
    
    def test_minimum_two_negative_numbers(self):
        data = [-1, -2]
        self.assertEqual(self.stat.minimum(data), -2)
    
    def test_minimum_positive_numbers(self):
        data = [1, 2, 3, 4]
        self.assertEqual(self.stat.minimum(data), 1)
    
    def test_minimum_with_negatives(self):
        data = [1, -2, 3, -4]
        self.assertEqual(self.stat.minimum(data), -4)

    def test_minimum_empty_list(self):
        data = []
        self.assertIsNone(self.stat.minimum(data))
    
    # test for maximum method
    def test_maximum_two_positive_numbers(self):
        data = [1, 2]
        self.assertEqual(self.stat.maximum(data), 2)
    
    def test_maximum_positive_and_negative(self):
        data = [1, -2]
        self.assertEqual(self.stat.maximum(data), 1)
    
    def test_maximum_two_negative_numbers(self):
        data = [-1, -2]
        self.assertEqual(self.stat.maximum(data), -1)
    
    def test_maximum_positive_numbers(self):
        data = [1, 2, 3, 4]
        self.assertEqual(self.stat.maximum(data), 4)
    
    def test_maximum_with_negatives(self):
        data = [1, -2, 3, -4]
        self.assertEqual(self.stat.maximum(data), 3)
    
    def test_maximum_empty_list(self):
        data = []
        self.assertIsNone(self.stat.maximum(data))   