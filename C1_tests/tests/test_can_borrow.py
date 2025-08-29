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

    def test_carpentry_under_18_with_fees_and_training(self):
        self.assertFalse(self.borrow.can_borrow("carpentry", 17, 7, 5.00, True, True))

    def test_book_age_90_plus_no_fees(self):
        self.assertTrue(self.borrow.can_borrow("book", 90, 12, 0.00, False, False))

    def test_book_adult_no_fees(self):
        self.assertTrue(self.borrow.can_borrow("book", 25, 1, 0.00, True, True))

    def test_gardening_adult_with_fees_and_training(self):
        self.assertFalse(self.borrow.can_borrow("gardening", 30, 13, 10.00, True, False))
    
    def test_gardening_under_18_no_training(self):
        self.assertFalse(self.borrow.can_borrow("gardening", 16, 6, 0.00, False, False))

    def test_book_adult_with_fees(self):
        self.assertFalse(self.borrow.can_borrow("book", 35, 5, 12.00, False, True))
    
    def test_carpentry_senior_without_training(self):
        self.assertFalse(self.borrow.can_borrow("carpentry", 70, 1, 0.00, False, False))

    def test_gardening_mid_age_no_gardening_training(self):
        self.assertFalse(self.borrow.can_borrow("gardening", 55, 14, 0.00, False, True))

    def test_carpentry_90_plus_with_fees_and_training(self):
        self.assertFalse(self.borrow.can_borrow("carpentry", 91, 2, 10.00, True, True))

    def test_gardening_mid_age_with_fees_and_training(self):
        self.assertFalse(self.borrow.can_borrow("gardening", 60, 1, 15.00, True, False))
    
    def test_carpentry_adult_with_fees_and_training(self):
        self.assertFalse(self.borrow.can_borrow("carpentry", 40, 11, 10.00, False, True))

    def test_gardening_90_plus_without_training(self):
        self.assertFalse(self.borrow.can_borrow("gardening", 92, 4, 0.00, False, False))

    def test_book_under_18_with_fees(self):
        self.assertFalse(self.borrow.can_borrow("book", 15, 1, 5.00, False, True))
    
    def test_gardening_senior_with_fees_and_training(self):
        self.assertFalse(self.borrow.can_borrow("gardening", 75, 5, 20.00, True, True))

    def test_book_senior_with_fees(self):
        self.assertFalse(self.borrow.can_borrow("book", 68, 12, 5.00, False, False))

    def test_book_mid_age_no_fees(self):
        self.assertTrue(self.borrow.can_borrow("book", 55, 6, 0.00, False, False))

    def test_carpentry_mid_age_no_carpentry_training(self):
        self.assertFalse(self.borrow.can_borrow("carpentry", 60, 6, 0.00, True, False))
    
    def test_book_under_18_no_fees(self):
        self.assertTrue(self.borrow.can_borrow("book", 16, 14, 0.00, False, False))


    

    
    



