import unittest
from src import business_logic as logic

class TestCanBorrowBook(unittest.TestCase):
    
    # --- can_borrow_book tests ---
    """Tests for can_borrow_book(patron_age, length_of_loan, outstanding_fees)."""

    # --- Valid borrowing conditions ---
    def test_can_borrow_book_valid_short_loan(self):
        result = logic.can_borrow_book(25, 7, 0)
        self.assertTrue(result, "Patron with no fees and short loan should be allowed to borrow.")

    def test_can_borrow_book_valid_max_loan(self):
        result = logic.can_borrow_book(30, 56, 0)  
        self.assertTrue(result, "Patron with no fees and exactly 8-week loan should be allowed.")

    # --- Fees prevent borrowing ---
    def test_cannot_borrow_book_with_small_fee(self):
        result = logic.can_borrow_book(25, 14, 0.01)
        self.assertFalse(result, "Patron with outstanding fees (even small) should not be allowed.")

    def test_cannot_borrow_book_with_large_fee(self):
        result = logic.can_borrow_book(40, 56, 5.0)
        self.assertFalse(result, "Patron with large outstanding fees should not be allowed.")

    # --- Loan too long ---
    def test_cannot_borrow_book_if_loan_too_long(self):
        result = logic.can_borrow_book(20, 57, 0)
        self.assertFalse(result, "Patron should not borrow for more than 8 weeks.")

    def test_cannot_borrow_book_if_loan_extremely_long(self):
        result = logic.can_borrow_book(18, 100, 0)
        self.assertFalse(result, "Patron should not borrow for excessively long loans.")

    # --- Negative input cases ---
    def test_cannot_borrow_book_negative_age(self):
        result = logic.can_borrow_book(-1, 30, 0)
        self.assertFalse(result, "Negative age should not be accepted.")

    def test_cannot_borrow_book_negative_loan_length(self):
        result = logic.can_borrow_book(25, -10, 0)
        self.assertFalse(result, "Negative loan length should not be accepted.")

    def test_cannot_borrow_book_negative_fees(self):
        result = logic.can_borrow_book(25, 30, -5)
        self.assertFalse(result, "Negative fees value should not be accepted.")

    # Branch: Book
    def test_can_borrow_book(self):
        result = logic.can_borrow("Book", 30, 10, 0, True, True)
        self.assertTrue(result, "Adult with no fees should be able to borrow a book")
    
    # Branch: invalid type
    def test_can_borrow_invalid_type(self):
        result = logic.can_borrow("Laptop", 30, 10, 0, True, True)
        self.assertFalse(result, "Invalid item type should return False")
