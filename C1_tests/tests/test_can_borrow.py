'''
The method you are testing is:
    can_borrow(item_type, patron_age, length_of_loan, outstanding_fees, gardening_training, carpentry_training)

The data type of each parameter is:
- item_type: string
- patron_age: integer
- length_of_loan: integer
- outstanding_fees: float
- gardening_training: boolean
- carpentry_training: boolean

You can assume that the can_borrow method is already imported into this python module,
so you can call "can_borrow" directly.

Author: Lim Sweet Ann
Student ID: 34599576
'''

import unittest

from src.can_borrow import Borrow

"""
Unit tests for the Borrow.can_borrow method.

Tests are designed to verify whether patrons are allowed to borrow items
from the library according to the Anything Anytime Library (AAL) rules 
using pairwise test cases developed in P4 task.

Each test checks if the can_borrow method returns True or False as expected.
"""
class TestCanBorrow(unittest.TestCase):
    def setUp(self):
        self.borrow = Borrow()

    def test_under_18_with_fees_carpentry_denied(self):
        self.assertFalse(self.borrow.can_borrow("CarpentryTool", 17, 2, 5.0, True, False), "Failed: Under 18 with fees should be denied for CarpentryTool")

    def test_under_18_no_gardening_training_denied(self):
        self.assertFalse(self.borrow.can_borrow("GardeningTool", 16, 14, 0.0, False, True), "Failed: Under 18 without gardening training should be denied for GardeningTool")

    def test_age_90_above_book_with_fees_allowed(self):
        self.assertTrue(self.borrow.can_borrow("Book", 90, 7, 5.0, True, True), "Failed: Age 90+ with fees should be allowed for Book")

    def test_adult_book_no_fees_allowed(self):
        self.assertTrue(self.borrow.can_borrow("Book", 30, 7, 0.0, False, False), "Failed: Adult with no fees should be allowed for Book")

    def test_age_90_above_book_no_fees_allowed(self):
        self.assertTrue(self.borrow.can_borrow("Book", 91, 14, 0.0, True, False), "Failed: Age 90+ with no fees should be allowed for Book")

    def test_adult_carpentry_with_fees_denied(self):
        self.assertFalse(self.borrow.can_borrow("CarpentryTool", 40, 2, 10.0, False, True), "Failed: Adult with fees should be denied for CarpentryTool")

    def test_age_90_above_carpentry_denied(self):
        self.assertFalse(self.borrow.can_borrow("CarpentryTool", 92, 14, 0.0, False, True), "Failed: Age 90+ should be denied for CarpentryTool")

    def test_age_90_above_book_short_loan_allowed(self):
        self.assertTrue(self.borrow.can_borrow("Book", 90, 2, 0.0, True, True), "Failed: Age 90+ with short loan should be allowed for Book")

    def test_under_18_carpentry_with_training_denied(self):
        self.assertFalse(self.borrow.can_borrow("CarpentryTool", 15, 7, 0.0, True, True), "Failed: Under 18 with training should be denied for CarpentryTool")

    def test_age_90_above_gardening_with_fees_denied(self):
        self.assertFalse(self.borrow.can_borrow("GardeningTool", 91, 7, 5.0, True, False), "Failed: Age 90+ with fees should be denied for GardeningTool")

    def test_adult_gardening_with_fees_denied(self):
        self.assertFalse(self.borrow.can_borrow("GardeningTool", 55, 14, 10.0, True, False), "Failed: Adult with fees should be denied for GardeningTool")

    def test_under_18_gardening_no_training_denied(self):
        self.assertFalse(self.borrow.can_borrow("GardeningTool", 16, 2, 5.0, False, False), "Failed: Under 18 without training should be denied for GardeningTool")

    def test_under_18_book_no_fees_allowed(self):
        self.assertTrue(self.borrow.can_borrow("Book", 17, 7, 0.0, True, True), "Failed: Under 18 with no fees should be allowed for Book")

    

    

    
    



