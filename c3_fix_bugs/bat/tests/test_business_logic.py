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

    import unittest
from src import business_logic as logic

class TestCanBorrowCarpentryTool(unittest.TestCase):
    # --- can_borrow_carpentry_tool tests ---
    # --- Valid borrowing conditions ---
    def test_can_borrow_carpentry_tool_valid_short_loan_adult_with_training_and_no_fees(self):
        result = logic.can_borrow_carpentry_tool(25, 7, 0, True)
        self.assertTrue(result, "Adult with training, no fees, and short loan should be allowed to borrow.")

    def test_can_borrow_carpentry_tool_valid_short_loan_adult_with_training_and_no_fees(self):
        result = logic.can_borrow_carpentry_tool(18, 7, 0, True)
        self.assertTrue(result, "Adult with training, no fees, and short loan should be allowed to borrow.")

    def test_can_borrow_carpentry_tool_valid_max_loan_adult_with_training_and_no_fees(self):
        result = logic.can_borrow_carpentry_tool(30, 14, 0, True)  # 2 weeks = 14 days
        self.assertTrue(result, "Adult with training, no fees, and exactly 2-week loan should be allowed.")

    # --- Underage patrons ---
    def test_cannot_borrow_carpentry_tool_if_underage_with_training_and_no_fees(self):
        result = logic.can_borrow_carpentry_tool(17, 7, 0, True)
        self.assertFalse(result, "Underage patron (below 18) should not be allowed even with training and no fees.")

    def test_cannot_borrow_carpentry_tool_if_underage_without_training(self):
        result = logic.can_borrow_carpentry_tool(16, 7, 0, False)
        self.assertFalse(result, "Underage patron without training should not be allowed to borrow.")

    # --- Fees prevent borrowing ---
    def test_cannot_borrow_carpentry_tool_with_small_fee(self):
        result = logic.can_borrow_carpentry_tool(25, 7, 0.01, True)
        self.assertFalse(result, "Adult with any outstanding fees should not be allowed to borrow.")

    def test_cannot_borrow_carpentry_tool_with_large_fee(self):
        result = logic.can_borrow_carpentry_tool(40, 14, 10.0, True)
        self.assertFalse(result, "Adult with large outstanding fees should not be allowed to borrow.")

    # --- Missing training prevents borrowing ---
    def test_cannot_borrow_carpentry_tool_without_training(self):
        result = logic.can_borrow_carpentry_tool(25, 7, 0, False)
        self.assertFalse(result, "Adult without carpentry tool training should not be allowed to borrow.")

    # --- Loan too long ---
    def test_cannot_borrow_carpentry_tool_if_loan_too_long(self):
        result = logic.can_borrow_carpentry_tool(20, 15, 0, True)
        self.assertFalse(result, "Patron should not borrow carpentry tool for more than 2 weeks (14 days).")

    def test_cannot_borrow_carpentry_tool_if_loan_extremely_long(self):
        result = logic.can_borrow_carpentry_tool(30, 100, 0, True)
        self.assertFalse(result, "Patron should not borrow carpentry tool for excessively long loans.")

    # --- Negative input validation ---
    def test_cannot_borrow_carpentry_tool_negative_age(self):
        result = logic.can_borrow_carpentry_tool(-5, 10, 0, True)
        self.assertFalse(result, "Negative age should not be accepted.")

    def test_cannot_borrow_carpentry_tool_negative_loan_length(self):
        result = logic.can_borrow_carpentry_tool(25, -10, 0, True)
        self.assertFalse(result, "Negative loan length should not be accepted.")

    def test_cannot_borrow_carpentry_tool_negative_fees(self):
        result = logic.can_borrow_carpentry_tool(25, 7, -3, True)
        self.assertFalse(result, "Negative fees value should not be accepted.")
    
    # Branch: Carpentry tool
    def test_can_borrow_carpentry_tool(self):
        result = logic.can_borrow("Carpentry tool", 30, 10, 0, True, True)
        self.assertTrue(result, "Adult with training and no fees should be able to borrow a carpentry tool")
