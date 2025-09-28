import unittest
from src import search
from src.patron import Patron
from src.borrowable_item import BorrowableItem  

class TestSearchFunctions(unittest.TestCase):
    def setUp(self):
        self.patron1 = Patron()
        self.patron1._name = "Alice"
        self.patron1._age = 20
        
        self.patron2 = Patron()
        self.patron2._name = "Bob"
        self.patron2._age = 25
        
        self.patron3 = Patron()
        self.patron3._name = "Kelly"
        self.patron3._age = 30
        
        self.patrons = [self.patron1, self.patron2, self.patron3]

        # Borrowable items
        self.item1 = BorrowableItem()
        self.item1._id = 1
        self.item2 = BorrowableItem()
        self.item2._id = 2
        self.item3 = BorrowableItem()
        self.item3._id = 3
        
        self.items = [self.item1, self.item2, self.item3]

    # tests for find_patron_by_name
    def test_find_patron_by_name_found(self):
        result = search.find_patron_by_name("Alice", self.patrons)
        # Only one Alice exists, so check the first object
        self.assertEqual(result[0]._name, "Alice")

    def test_find_patron_by_name_not_found(self):
        result = search.find_patron_by_name("Charlie", self.patrons)
        self.assertEqual(result, [])

    # tests for find_patron_by_age
    def test_find_patron_by_age_found(self):
        result = search.find_patron_by_age(25, self.patrons)
        self.assertEqual(result[0]._age, 25)

    def test_find_patron_by_age_not_found(self):
        result = search.find_patron_by_age(99, self.patrons)
        self.assertEqual(result, [])

    # tests for find_patron_by_name_and_age
    def test_find_patron_by_name_and_age_found(self):
        result = search.find_patron_by_name_and_age("Alice", 20, self.patrons)
        self.assertEqual(result._name, "Alice")

    def test_find_patron_by_name_and_age_wrong_name(self):
        result = search.find_patron_by_name_and_age("Charlie", 20, self.patrons)
        self.assertIsNone(result)

    def test_find_patron_by_name_and_age_wrong_age(self):
        result = search.find_patron_by_name_and_age("Alice", 25, self.patrons)
        self.assertIsNone(result)

    def test_find_patron_by_name_and_age_case_insensitive(self):
        result = search.find_patron_by_name_and_age("alice", 20, self.patrons)
        self.assertEqual(result._name, "Alice")

    # tests for find_item_by_id
    def test_find_item_by_id_found(self):
        result = search.find_item_by_id(2, self.items)
        self.assertEqual(result._id, 2)

    def test_find_item_by_id_not_found(self):
        result = search.find_item_by_id(99, self.items)
        self.assertIsNone(result)