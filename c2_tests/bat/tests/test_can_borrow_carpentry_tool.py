import unittest
from src import business_logic as logic

class TestCanBorrowCarpentryTool(unittest.TestCase):
    # --- can_borrow_carpentry_tool tests ---
    # --- Valid borrowing conditions ---
    def test_can_borrow_carpentry_tool_valid_short_loan_adult_with_training_and_no_fees(self):
        result = logic.can_borrow_carpentry_tool(25, 7, 0, True)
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
