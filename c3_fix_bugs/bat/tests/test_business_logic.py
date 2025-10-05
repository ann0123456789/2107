import unittest
from src import business_logic as logic
from src.patron import Patron
from src.borrowable_item import BorrowableItem

class TestBusinessLogic(unittest.TestCase):
    def setUp(self):
        self.patron = Patron()
        self.patron._id = 1
        self.patron._name = "Alice"
        self.patron._age = 30
        self.patron._outstanding_fees = 0
        self.patron._loans = []
        self.patron._gardening_tool_training = True
        self.patron._carpentry_tool_training = True

        self.book = BorrowableItem()
        self.book._id = 1
        self.book._name = "Book"
        self.book._type = "Book"
        self.book._on_loan = 1  
        self.patron._loans.append(self.book._id)

        self.garden_tool = BorrowableItem()
        self.garden_tool._id = 2
        self.garden_tool._name = "Shovel"
        self.garden_tool._type = "Gardening tool"
        self.garden_tool._on_loan = 0


    # --- type_of_patron tests ---
    # ERROR branch
    def test_type_of_patron_error(self):
        result = logic.type_of_patron(-1)
        self.assertEqual(result, "ERROR", "Age < 0 should return 'ERROR'")

    # Minor branch
    def test_type_of_patron_minor(self):
        result = logic.type_of_patron(10)
        self.assertEqual(result, "Minor", "Age 0-17 should return 'Minor'")

    # Adult branch
    def test_type_of_patron_adult(self):
        result = logic.type_of_patron(30)
        self.assertEqual(result, "Adult", "Age 18-89 should return 'Adult'")

    # Elderly branch
    def test_type_of_patron_elderly(self):
        result = logic.type_of_patron(95)
        self.assertEqual(result, "Elderly", "Age 90+ should return 'Elderly'")

    

    # --- calculate_discount tests ---
    # --- Invalid input ---
    def test_invalid_negative_age(self):
        result = logic.calculate_discount(-1)
        self.assertEqual(result, "ERROR", "Negative age should return 'ERROR'.")

    # --- No discount (<50) ---
    def test_age_0_no_discount(self):
        result = logic.calculate_discount(0)
        self.assertEqual(result, 0, "Age 0 should receive 0% discount.")

    def test_age_25_no_discount(self):
        result = logic.calculate_discount(25)
        self.assertEqual(result, 0, "Age 25 should receive 0% discount.")

    def test_age_49_no_discount(self):
        result = logic.calculate_discount(49)
        self.assertEqual(result, 0, "Age 49 should receive 0% discount (below 50).")

    # --- 10% discount (50 ≤ age < 65) ---
    def test_age_50_gets_10_percent_discount(self):
        result = logic.calculate_discount(50)
        self.assertEqual(result, 10, "Age 50 should receive 10% discount.")

    def test_age_60_gets_10_percent_discount(self):
        result = logic.calculate_discount(60)
        self.assertEqual(result, 10, "Age 60 should receive 10% discount.")

    def test_age_64_gets_10_percent_discount(self):
        result = logic.calculate_discount(64)
        self.assertEqual(result, 10, "Age 64 should receive 10% discount (under 65).")

    # --- 15% discount (65 ≤ age < 90) ---
    def test_age_65_gets_15_percent_discount(self):
        result = logic.calculate_discount(65)
        self.assertEqual(result, 15, "Age 65 should receive 15% discount.")

    def test_age_75_gets_15_percent_discount(self):
        result = logic.calculate_discount(75)
        self.assertEqual(result, 15, "Age 75 should receive 15% discount.")

    def test_age_89_gets_15_percent_discount(self):
        result = logic.calculate_discount(89)
        self.assertEqual(result, 15, "Age 89 should receive 15% discount (under 90).")

    # --- 100% discount (≥90) ---
    def test_age_90_gets_100_percent_discount(self):
        result = logic.calculate_discount(90)
        self.assertEqual(result, 100, "Age 90 should receive 100% discount.")

    def test_age_100_gets_100_percent_discount(self):
        result = logic.calculate_discount(100)
        self.assertEqual(result, 100, "Age 100 should receive 100% discount.")

        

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




    # --- can_use_makerspace tests ---
    # --- Valid usage conditions ---
    def test_can_use_makerspace_adult_with_training_and_no_fees(self):
        result = logic.can_use_makerspace(25, 0, True)
        self.assertTrue(result, "Adult with training and no fees should be allowed to use the makerspace.")

    # --- Underage patrons ---
    def test_cannot_use_makerspace_if_underage_with_training_and_no_fees(self):
        result = logic.can_use_makerspace(17, 0, True)
        self.assertFalse(result, "Underage patron should not be allowed even with training and no fees.")

    def test_cannot_use_makerspace_if_underage_without_training(self):
        result = logic.can_use_makerspace(15, 0, False)
        self.assertFalse(result, "Underage patron without training should not be allowed to use the makerspace.")

    # --- Fees prevent use ---
    def test_cannot_use_makerspace_with_small_fee(self):
        result = logic.can_use_makerspace(25, 0.01, True)
        self.assertFalse(result, "Adult with any outstanding fees should not be allowed to use the makerspace.")

    def test_cannot_use_makerspace_with_large_fee(self):
        result = logic.can_use_makerspace(35, 50, True)
        self.assertFalse(result, "Adult with large outstanding fees should not be allowed to use the makerspace.")

    # --- Missing training prevents use ---
    def test_cannot_use_makerspace_without_training(self):
        result = logic.can_use_makerspace(30, 0, False)
        self.assertFalse(result, "Adult without makerspace training should not be allowed to use the makerspace.")

    # --- Negative input validation ---
    def test_cannot_use_makerspace_negative_age(self):
        result = logic.can_use_makerspace(-5, 0, True)
        self.assertFalse(result, "Negative age should not be accepted.")

    def test_cannot_use_makerspace_negative_fees(self):
        result = logic.can_use_makerspace(25, -10, True)
        self.assertFalse(result, "Negative fees value should not be accepted.")



    # --- can_borrow tests ---
    # Branch: Book
    def test_can_borrow_book(self):
        result = logic.can_borrow("Book", 30, 10, 0, True, True)
        self.assertTrue(result, "Adult with no fees should be able to borrow a book")

    # Branch: Gardening tool
    def test_can_borrow_gardening_tool(self):
        result = logic.can_borrow("Gardening tool", 30, 10, 0, True, True)
        self.assertTrue(result, "Adult with training and no fees should be able to borrow a gardening tool")

    # Branch: Carpentry tool
    def test_can_borrow_carpentry_tool(self):
        result = logic.can_borrow("Carpentry tool", 30, 10, 0, True, True)
        self.assertTrue(result, "Adult with training and no fees should be able to borrow a carpentry tool")

    # Branch: invalid type
    def test_can_borrow_invalid_type(self):
        result = logic.can_borrow("Laptop", 30, 10, 0, True, True)
        self.assertFalse(result, "Invalid item type should return False")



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