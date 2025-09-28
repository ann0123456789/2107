import unittest
from datetime import datetime
from src.borrowable_item import BorrowableItem
from src.loan import Loan
from src.patron import Patron


class TestPatron(unittest.TestCase):

    def setUp(self):
        self.patron = Patron()

        self.sample_data_true = {
            "patron_id": "1",
            "name": "Alice",
            "age": "30",
            "outstanding_fees": "12.5",
            "gardening_tool_training": 1,
            "carpentry_tool_training": 1,
            "makerspace_training": 1,
            "loans": []
        }
        self.sample_data_false = {
            "patron_id": "2",
            "name": "Bob",
            "age": "45",
            "outstanding_fees": "0.0",
            "gardening_tool_training": 0,
            "carpentry_tool_training": 0,
            "makerspace_training": 0,
            "loans": []
        }

        self.item = BorrowableItem()
        self.item._id = 101
        self.item._name = "Hammer"
        self.item._type = "Carpentry tool"
        self.item._year = 2020
        self.item._number_owned = 5
        self.item._on_loan = 1

        self.other_item = BorrowableItem()
        self.other_item._id = 202
        self.other_item._name = "Shovel"
        self.other_item._type = "Gardening tool"
        self.other_item._year = 2019
        self.other_item._number_owned = 3
        self.other_item._on_loan = 0

        self.catalogue = [self.item, self.other_item]

        self.loan1 = Loan(self.item, datetime(2025, 1, 1))
        self.loan2 = Loan(self.item, datetime(2025, 2, 1))

    # --- init tests ---
    def test_init_id_default(self):
        self.assertEqual(self.patron._id, "NO DATA LOADED",
                         "Patron ID should be 'NO DATA LOADED' by default")

    def test_init_name_default(self):
        self.assertEqual(self.patron._name, "NO DATA LOADED",
                         "Patron name should be 'NO DATA LOADED' by default")

    def test_init_age_default(self):
        self.assertEqual(self.patron._age, "NO DATA LOADED",
                         "Patron age should be 'NO DATA LOADED' by default")

    def test_init_outstanding_fees_default(self):
        self.assertEqual(self.patron._outstanding_fees, "NO DATA LOADED",
                         "Outstanding fees should be 'NO DATA LOADED' by default")

    def test_init_trainings_default(self):
        self.assertEqual(
            (self.patron._gardening_tool_training,
             self.patron._carpentry_tool_training,
             self.patron._makerspace_training),
            ("NO DATA LOADED", "NO DATA LOADED", "NO DATA LOADED"),
            "Training flags should be 'NO DATA LOADED' by default"
        )

    def test_init_loans_default(self):
        self.assertEqual(self.patron._loans, [],
                         "Loans should be empty list by default")

    # --- load_data tests ---
    def test_load_data_sets_id_true(self):
        self.patron.load_data(self.sample_data_true, self.catalogue)
        self.assertEqual(self.patron._id, 1,
                         "Patron ID not set correctly when loading JSON with true values")

    def test_load_data_sets_name_true(self):
        self.patron.load_data(self.sample_data_true, self.catalogue)
        self.assertEqual(self.patron._name, "Alice",
                         "Patron name not set correctly when loading JSON with true values")

    def test_load_data_sets_age_true(self):
        self.patron.load_data(self.sample_data_true, self.catalogue)
        self.assertEqual(self.patron._age, 30,
                         "Patron age not set correctly when loading JSON with true values")

    def test_load_data_sets_outstanding_fees_true(self):
        self.patron.load_data(self.sample_data_true, self.catalogue)
        self.assertEqual(self.patron._outstanding_fees, 12.5,
                         "Outstanding fees not set correctly when loading JSON with true values")

    def test_load_data_sets_booleans_true(self):
        self.patron.load_data(self.sample_data_true, self.catalogue)
        self.assertEqual(
            (self.patron._gardening_tool_training,
             self.patron._carpentry_tool_training,
             self.patron._makerspace_training),
            (True, True, True),
            "Training flags not set correctly when loading JSON with true values"
        )

    def test_load_data_sets_booleans_false(self):
        self.patron.load_data(self.sample_data_false, self.catalogue)
        self.assertEqual(
            (self.patron._gardening_tool_training,
             self.patron._carpentry_tool_training,
             self.patron._makerspace_training),
            (False, False, False),
            "Training flags not set correctly when loading JSON with false values"
        )

    # --- load_loans tests ---
    def test_load_loans_item_found(self):
        loans_json = [{"item": "101", "due": "01/01/2025"}]
        loans = self.patron.load_loans(loans_json, self.catalogue)
        self.assertEqual(loans[0]._item._id, 101,
                         "load_loans should find item and create Loan with correct ID")

    def test_load_loans_item_not_found(self):
        loans_json = [{"item": "999", "due": "01/01/2025"}]
        loans = self.patron.load_loans(loans_json, self.catalogue)
        self.assertEqual(loans, [],
                         "load_loans should return empty list when item not found")

    def test_load_loans_empty_input(self):
        loans = self.patron.load_loans([], self.catalogue)
        self.assertEqual(loans, [],
                         "load_loans should return empty list when given empty JSON")

    # --- find_loan tests ---
    def test_find_loan_item_found(self):
        self.patron._loans = [self.loan1]
        self.assertEqual(self.patron.find_loan(101), self.loan1,
                         "find_loan should return the correct Loan when item exists")

    def test_find_loan_item_not_found(self):
        self.patron._loans = [self.loan1]
        self.assertIsNone(self.patron.find_loan(999),
                          "find_loan should return None when item not in loans")

    def test_find_loan_empty_loans(self):
        self.patron._loans = []
        self.assertIsNone(self.patron.find_loan(101),
                          "find_loan should return None when patron has no loans")

    # --- set_new_patron_data ---
    def test_set_new_patron_data_sets_values(self):
        self.patron.set_new_patron_data(10, "Charlie", 22)
        self.assertEqual((self.patron._id, self.patron._name, self.patron._age),
                         (10, "Charlie", 22),
                         "set_new_patron_data should correctly set id, name, age")

    # --- __str__ tests ---
    def test_str_no_training_no_loans(self):
        self.patron.set_new_patron_data(1, "Alice", 25)
        self.patron._outstanding_fees = 5.0
        self.patron._loans = []
        result = str(self.patron)
        self.assertIn("Completed training: NONE", result,
                      "__str__ should include 'Completed training: NONE' when no training done")

    def test_str_with_gardening_training(self):
        self.patron.set_new_patron_data(2, "Bob", 30)
        self.patron._gardening_tool_training = True
        result = str(self.patron)
        self.assertIn(" - gardening tools", result,
                      "__str__ should include gardening training when completed")

    def test_str_with_carpentry_training_only(self):
        self.patron.set_new_patron_data(3, "Eve", 28)
        self.patron._carpentry_tool_training = True
        result = str(self.patron)
        self.assertIn(" - carpentry tools", result,
                      "__str__ should include carpentry training when completed")

    def test_str_with_all_trainings_and_one_loan(self):
        self.patron.set_new_patron_data(4, "Charlie", 40)
        self.patron._gardening_tool_training = True
        self.patron._carpentry_tool_training = True
        self.patron._makerspace_training = True
        self.patron._loans = [self.loan1]
        result = str(self.patron)
        self.assertIn("1 active loan:", result,
                      "__str__ should include '1 active loan:' when patron has one loan")

    def test_str_with_multiple_loans(self):
        self.patron.set_new_patron_data(5, "Diana", 35)
        self.patron._loans = [self.loan1, self.loan2]
        result = str(self.patron)
        self.assertIn("2 active loans:", result,
                      "__str__ should include '2 active loans:' when patron has multiple loans")
