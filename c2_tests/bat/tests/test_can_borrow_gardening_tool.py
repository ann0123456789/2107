import unittest
from src import business_logic as logic

class TestCanBorrowGardeningTool(unittest.TestCase):
    # --- can_borrow_gardening_tool tests ---
    # --- Valid borrowing conditions ---
    def test_can_borrow_gardening_tool_valid_short_loan_with_training_and_no_fees(self):
        result = logic.can_borrow_gardening_tool(25, 7, 0, True)
        self.assertTrue(result, "Patron with training, no fees, and short loan should be allowed to borrow.")

    def test_can_borrow_gardening_tool_valid_max_loan_with_training_and_no_fees(self):
        result = logic.can_borrow_gardening_tool(30, 28, 0, True)  # 4 weeks = 28 days
        self.assertTrue(result, "Patron with training, no fees, and exactly 4-week loan should be allowed.")

    # --- Fees prevent borrowing ---
    def test_cannot_borrow_gardening_tool_with_small_fee(self):
        result = logic.can_borrow_gardening_tool(25, 14, 0.01, True)
        self.assertFalse(result, "Patron with outstanding fees (even small) should not be allowed to borrow.")

    def test_cannot_borrow_gardening_tool_with_large_fee(self):
        result = logic.can_borrow_gardening_tool(40, 28, 5.0, True)
        self.assertFalse(result, "Patron with large outstanding fees should not be allowed to borrow.")

    # --- Missing training prevents borrowing ---
    def test_cannot_borrow_gardening_tool_without_training(self):
        result = logic.can_borrow_gardening_tool(22, 14, 0, False)
        self.assertFalse(result, "Patron without gardening tool training should not be allowed to borrow.")

    def test_cannot_borrow_gardening_tool_without_training_and_with_fees(self):
        result = logic.can_borrow_gardening_tool(22, 14, 10, False)
        self.assertFalse(result, "Patron without training and with fees should not be allowed to borrow.")

    # --- Loan too long ---
    def test_cannot_borrow_gardening_tool_if_loan_too_long(self):
        result = logic.can_borrow_gardening_tool(20, 29, 0, True)
        self.assertFalse(result, "Patron should not borrow a gardening tool for more than 4 weeks (28 days).")

    def test_cannot_borrow_gardening_tool_if_loan_extremely_long(self):
        result = logic.can_borrow_gardening_tool(18, 100, 0, True)
        self.assertFalse(result, "Patron should not borrow a gardening tool for excessively long loans.")

    # --- Negative input validation ---
    def test_cannot_borrow_gardening_tool_negative_age(self):
        result = logic.can_borrow_gardening_tool(-5, 10, 0, True)
        self.assertFalse(result, "Negative age should not be accepted.")

    def test_cannot_borrow_gardening_tool_negative_loan_length(self):
        result = logic.can_borrow_gardening_tool(25, -10, 0, True)
        self.assertFalse(result, "Negative loan length should not be accepted.")

    def test_cannot_borrow_gardening_tool_negative_fees(self):
        result = logic.can_borrow_gardening_tool(25, 14, -3, True)
        self.assertFalse(result, "Negative fees should not be accepted.")
    
    # Branch: Gardening tool
    def test_can_borrow_gardening_tool(self):
        result = logic.can_borrow("Gardening tool", 30, 10, 0, True, True)
        self.assertTrue(result, "Adult with training and no fees should be able to borrow a gardening tool")