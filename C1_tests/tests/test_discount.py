'''
The method you are testing is:
    calculate_discount(age)

The data type of each parameter is:
- age: integer

You can assume that the calculate_discount method is already imported into this python module,
so you can call "calculate_discount" directly.

Author: Lim Sweet Ann
Student ID: 34599576
'''

import unittest

from src.discount import Discount

"""
Unit tests for the Discount.calculate_discount method.

Tests verify that the discount calculation follows the Anything Anytime Library (AAL) rules.

Each test checks a specific age boundary or representative value
to ensure correct discount percentage is returned.

The tests are designed using equivalence partitioning and boundary value analysis developed
in P4 task.
"""
class TestDiscount(unittest.TestCase):
    def setUp(self):
        self.discount = Discount()

    def test_age_25_no_discount(self):
        self.assertEqual(self.discount.calculate_discount(25), 0,
            "Failed: Age 25 should have 0% discount")

    def test_age_50_no_discount(self):
        self.assertEqual(self.discount.calculate_discount(50), 0,
            "Failed: Age 50 should have 0% discount")

    # flipping point
    def test_age_51_discount_10(self):
        self.assertEqual(self.discount.calculate_discount(51), 10,
            "Failed: Age 51 should have 10% discount")

    def test_age_52_discount_10(self):
        self.assertEqual(self.discount.calculate_discount(52), 10,
            "Failed: Age 52 should have 10% discount")

    def test_age_57_discount_10(self):
        self.assertEqual(self.discount.calculate_discount(57), 10,
            "Failed: Age 57 should have 10% discount")

    def test_age_64_discount_10(self):
        self.assertEqual(self.discount.calculate_discount(64), 10,
            "Failed: Age 64 should have 10% discount")

    # flipping point
    def test_age_65_discount_15(self):
        self.assertEqual(self.discount.calculate_discount(65), 15,
            "Failed: Age 65 should have 15% discount")

    def test_age_66_discount_15(self):
        self.assertEqual(self.discount.calculate_discount(66), 15,
            "Failed: Age 66 should have 15% discount")

    def test_age_70_discount_15(self):
        self.assertEqual(self.discount.calculate_discount(70), 15,
            "Failed: Age 70 should have 15% discount")

    def test_age_89_discount_15(self):
        self.assertEqual(self.discount.calculate_discount(89), 15,
            "Failed: Age 89 should have 15% discount")

    # flipping point
    def test_age_90_discount_100(self):
        self.assertEqual(self.discount.calculate_discount(90), 100,
            "Failed: Age 90 should have 100% discount")
        
    def test_age_91_discount_100(self):
        self.assertEqual(self.discount.calculate_discount(91), 100,
            "Failed: Age 91 should have 100% discount")

    def test_age_95_discount_100(self):
        self.assertEqual(self.discount.calculate_discount(95), 100,
            "Failed: Age 95 should have 100% discount")
