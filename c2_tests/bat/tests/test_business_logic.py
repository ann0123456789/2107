import unittest
from datetime import date, timedelta
from src import business_logic as logic
from src.patron import Patron
from src.borrowable_item import BorrowableItem
from src.loan import Loan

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
        self.book._on_loan = 0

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
    # ERROR branch
    def test_calculate_discount_error(self):
        result = logic.calculate_discount(-1)
        self.assertEqual(result, "ERROR", "Age < 0 should return 'ERROR'")

    # under 50 branch
    def test_calculate_discount_under_50(self):
        result = logic.calculate_discount(25)
        self.assertEqual(result, 0, "Age under 50 should return 0% discount")

    # 50 to 64 branch
    def test_calculate_discount_50_to_64(self):
        result = logic.calculate_discount(55)
        self.assertEqual(result, 10, "Age 50-64 should return 10% discount")

    # 65 to 89 branch
    def test_calculate_discount_65_to_89(self):
        result = logic.calculate_discount(70)
        self.assertEqual(result, 15, "Age 65-89 should return 15% discount")

    # 90+ branch
    def test_calculate_discount_90_plus(self):
        result = logic.calculate_discount(95)
        self.assertEqual(result, 100, "Age 90+ should return 100% discount")

        

    # --- can_borrow_book tests ---
    # Branch: allowed to borrow
    def test_can_borrow_book_allowed(self):
        result = logic.can_borrow_book(30, 10, 0)
        self.assertTrue(result, "Patron with no fees and loan under 56 days should be allowed to borrow")

    # Branch: loan too long
    def test_can_borrow_book_too_long(self):
        result = logic.can_borrow_book(30, 60, 0)
        self.assertFalse(result, "Loan length >= 56 days should not be allowed")

    # Branch: fees owed after discount
    def test_can_borrow_book_fees_owed(self):
        result = logic.can_borrow_book(30, 10, 10)
        self.assertFalse(result, "Patron with outstanding fees should not be allowed to borrow")

    # Branch: fees owed with discount
    def test_can_borrow_book_fees_owed_with_discount(self):
        # Patron age 95 gets 100% discount, fees should be zero -> allowed
        result = logic.can_borrow_book(95, 10, 10)
        self.assertTrue(result, "Patron with fees but 100% age discount should be allowed to borrow")



    # --- can_borrow_gardening_tool tests ---
    # Branch: allowed to borrow
    def test_can_borrow_gardening_tool_allowed(self):
        result = logic.can_borrow_gardening_tool(30, 10, 0, True)
        self.assertTrue(result, "Patron with training, no fees, and loan <= 28 days should be allowed")

    # Branch: fees owed prevents borrowing
    def test_can_borrow_gardening_tool_fees_owed(self):
        result = logic.can_borrow_gardening_tool(30, 10, 10, True)
        self.assertFalse(result, "Patron with outstanding fees should not be allowed to borrow")

    # Branch: loan too long
    def test_can_borrow_gardening_tool_loan_too_long(self):
        result = logic.can_borrow_gardening_tool(30, 30, 0, True)
        self.assertFalse(result, "Loan length > 28 days should not be allowed")

    # Branch: no training prevents borrowing
    def test_can_borrow_gardening_tool_no_training(self):
        result = logic.can_borrow_gardening_tool(30, 10, 0, False)
        self.assertFalse(result, "Patron without gardening tool training should not be allowed to borrow")

    # Branch: fees owed with discount
    def test_can_borrow_gardening_tool_fees_with_discount(self):
        # Patron age 95 gets 100% discount, fees should be zero -> allowed
        result = logic.can_borrow_gardening_tool(95, 10, 10, True)
        self.assertTrue(result, "Patron with fees but 100% age discount should be allowed to borrow")



    # --- can_borrow_carpentry_tool tests ---
    # Branch: allowed to borrow
    def test_can_borrow_carpentry_tool_allowed(self):
        result = logic.can_borrow_carpentry_tool(30, 10, 0, True)
        self.assertTrue(result, "Adult patron with training, no fees, and loan <= 14 days should be allowed")

    # Branch: fees owed prevents borrowing
    def test_can_borrow_carpentry_tool_fees_owed(self):
        result = logic.can_borrow_carpentry_tool(30, 10, 10, True)
        self.assertFalse(result, "Patron with outstanding fees should not be allowed to borrow")

    # Branch: loan too long
    def test_can_borrow_carpentry_tool_loan_too_long(self):
        result = logic.can_borrow_carpentry_tool(30, 20, 0, True)
        self.assertFalse(result, "Loan length > 14 days should not be allowed")

    # Branch: patron too young
    def test_can_borrow_carpentry_tool_minor(self):
        result = logic.can_borrow_carpentry_tool(15, 10, 0, True)
        self.assertFalse(result, "Minor patron should not be allowed to borrow carpentry tool")

    # Branch: patron too old
    def test_can_borrow_carpentry_tool_elderly(self):
        result = logic.can_borrow_carpentry_tool(95, 10, 0, True)
        self.assertFalse(result, "Elderly patron should not be allowed to borrow carpentry tool")

    # Branch: missing training
    def test_can_borrow_carpentry_tool_no_training(self):
        result = logic.can_borrow_carpentry_tool(30, 10, 0, False)
        self.assertFalse(result, "Adult patron without carpentry training should not be allowed to borrow")



    # --- can_use_makerspace tests ---
    # Branch: allowed to use
    def test_can_use_makerspace_allowed(self):
        result = logic.can_use_makerspace(30, 0, True)
        self.assertTrue(result, "Adult patron with training and no fees should be allowed to use makerspace")

    # Branch: patron_age negative -> ERROR
    def test_can_use_makerspace_error_age(self):
        result = logic.can_use_makerspace(-5, 0, True)
        self.assertFalse(result, "Negative age should return False (ERROR)")

    # Branch: minor
    def test_can_use_makerspace_minor(self):
        result = logic.can_use_makerspace(15, 0, True)
        self.assertFalse(result, "Minor patron should not be allowed to use makerspace")

    # Branch: elderly
    def test_can_use_makerspace_elderly(self):
        result = logic.can_use_makerspace(95, 0, True)
        self.assertFalse(result, "Elderly patron should not be allowed to use makerspace")

    # Branch: fees owed
    def test_can_use_makerspace_fees_owed(self):
        result = logic.can_use_makerspace(30, 10, True)
        self.assertFalse(result, "Adult patron with fees owed should not be allowed to use makerspace")

    # Branch: no training
    def test_can_use_makerspace_no_training(self):
        result = logic.can_use_makerspace(30, 0, False)
        self.assertFalse(result, "Adult patron without makerspace training should not be allowed")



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
    # Statement & branch: successful loan
    def test_process_loan_success(self):
        result = logic.process_loan(self.patron, self.book, 10)
        self.assertTrue(result, "Loan should succeed for eligible patron with no fees")

    # Branch: loan denied due to fees owed
    def test_process_loan_fees_denied(self):
        self.patron._outstanding_fees = 5
        result = logic.process_loan(self.patron, self.book, 10)
        self.assertFalse(result, "Loan should be denied if patron owes fees")

    # Branch: loan denied due to age restriction (Carpentry tool for minor)
    def test_process_loan_age_denied(self):
        self.patron._age = 16
        self.garden_tool._type = "Carpentry tool"
        result = logic.process_loan(self.patron, self.garden_tool, 10)
        self.assertFalse(result, "Loan should be denied if patron is not adult for carpentry tool")

    # Branch: loan denied due to length exceeding max allowed
    def test_process_loan_length_denied(self):
        result = logic.process_loan(self.patron, self.book, 60)
        self.assertFalse(result, "Loan should be denied if requested loan length exceeds maximum")