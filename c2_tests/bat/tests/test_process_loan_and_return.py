import unittest
from src import business_logic as logic
from src.patron import Patron
from src.borrowable_item import BorrowableItem

class TestProcessLoanAndReturn(unittest.TestCase):
    def setUp(self):
        self.patron = Patron()
        self.patron._id = 1
        self.patron._name = "Alice"
        self.patron._loans = []
        self.patron._outstanding_fees = 0
        self.patron._gardening_tool_training = True
        self.patron._carpentry_tool_training = True

        self.book = BorrowableItem()
        self.book._id = 1
        self.book._name = "Book"
        self.book._on_loan = 1

        self.garden_tool = BorrowableItem()
        self.garden_tool._id = 2
        self.garden_tool._name = "Shovel"
        self.garden_tool._type = "Gardening tool"
        self.garden_tool._on_loan = 0
    
    # --- process_loan tests ---
    # --- Successful loan ---
    def test_successful_loan_adds_to_patron_loans(self):
        result = logic.process_loan(self.patron, self.book, 7)
        self.assertIn(self.book._id, self.patron._loans,
                      "After a successful loan, the item ID should be added to the patron's loans.")

    def test_successful_loan_increases_item_on_loan_count(self):
        before_count = self.book._on_loan
        logic.process_loan(self.patron, self.book, 7)
        self.assertEqual(self.book._on_loan, before_count + 1,
                         "Item's on-loan count should increase by one after successful loan.")

    def test_successful_loan_returns_true(self):
        result = logic.process_loan(self.patron, self.book, 7)
        self.assertTrue(result, "Successful loan should return True.")

    # --- Loan denied due to existing loan ---
    def test_cannot_loan_same_item_twice(self):
        self.patron._loans.append(self.book._id)
        result = logic.process_loan(self.patron, self.book, 7)
        self.assertFalse(result, "Should return False if patron already has this item on loan.")

    # --- Loan denied due to outstanding fees ---
    def test_cannot_loan_with_outstanding_fees(self):
        self.patron._outstanding_fees = 10.0
        result = logic.process_loan(self.patron, self.book, 7)
        self.assertFalse(result, "Should return False if patron has outstanding fees.")

    # --- Loan denied due to invalid length ---
    def test_cannot_loan_with_negative_length(self):
        result = logic.process_loan(self.patron, self.book, -3)
        self.assertFalse(result, "Should return False if loan length is negative.")

    def test_cannot_loan_with_zero_length(self):
        result = logic.process_loan(self.patron, self.book, 0)
        self.assertFalse(result, "Should return False if loan length is zero.")

    # --- Loan denied due to missing training (gardening tool) ---
    def test_cannot_loan_gardening_tool_without_training(self):
        self.patron._gardening_tool_training = False
        result = logic.process_loan(self.patron, self.garden_tool, 7)
        self.assertFalse(result, "Should return False if patron lacks gardening tool training.")

    # --- Graceful handling of invalid inputs ---
    def test_cannot_loan_invalid_item_object(self):
        result = logic.process_loan(self.patron, None, 7)
        self.assertFalse(result, "Should return False if item object is invalid (None).")

    def test_cannot_loan_invalid_patron_object(self):
        result = logic.process_loan(None, self.book, 7)
        self.assertFalse(result, "Should return False if patron object is invalid (None).")

    # --- process_return tests ---
    # --- Successful return ---
    def test_item_removed_from_patron_loans_after_return(self):
        logic.process_return(self.patron, self.book._id)
        self.assertNotIn(self.book._id, self.patron._loans,
                         "Returned item should be removed from patron's loans.")

    def test_item_on_loan_count_decreases_by_one_after_return(self):
        before_count = self.book._on_loan
        logic.process_return(self.patron, self.book._id)
        self.assertEqual(self.book._on_loan, before_count - 1,
                         "Item's on-loan count should decrease by one after return.")

    # --- Returning item not in patron's loans ---
    def test_return_item_not_in_loans_does_nothing(self):
        before_count = self.garden_tool._on_loan
        logic.process_return(self.patron, self.garden_tool._id)
        self.assertEqual(self.garden_tool._on_loan, before_count,
                         "Returning an unloaned item should not affect its on-loan count.")

    def test_return_item_not_in_loans_does_not_raise_error(self):
        try:
            logic.process_return(self.patron, 999)  # item ID not loaned
            no_exception = True
        except Exception:
            no_exception = False
        self.assertTrue(no_exception, "Returning a non-existent item should not raise an error.")

    # --- Patron with no loans ---
    def test_return_when_patron_has_no_loans(self):
        empty_patron = Patron()
        empty_patron._loans = []
        try:
            logic.process_return(empty_patron, self.book._id)
            no_exception = True
        except Exception:
            no_exception = False
        self.assertTrue(no_exception, "Returning when patron has no loans should not raise an error.")