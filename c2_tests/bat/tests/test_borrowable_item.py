import unittest
from src.borrowable_item import BorrowableItem

class TestBorrowableItem(unittest.TestCase):

    def setUp(self):
        self.item = BorrowableItem()
        self.sample_record = {
            "item_id": "202",
            "item_name": "Novel",
            "item_type": "Book",
            "year": "2015",
            "number_owned": "10",
            "on_loan": "3"
        }


    def test_init_sets_default_values(self):
        expected = {
            "_id": "NO DATA LOADED",
            "_name": "NO DATA LOADED",
            "_type": "NO DATA LOADED",
            "_year": "NO DATA LOADED",
            "_number_owned": "NO DATA LOADED",
            "_on_loan": "NO DATA LOADED",
        }
        actual = {
            "_id": self.item._id,
            "_name": self.item._name,
            "_type": self.item._type,
            "_year": self.item._year,
            "_number_owned": self.item._number_owned,
            "_on_loan": self.item._on_loan,
        }
        self.assertEqual(actual, expected, 
                         "BorrowableItem.__init__ should initialise all attributes to 'NO DATA LOADED'")


    def test_load_data_sets_all_fields(self):
        self.item.load_data(self.sample_record)
        self.assertEqual(
            (self.item._id, self.item._name, self.item._type,
             self.item._year, self.item._number_owned, self.item._on_loan),
            (202, "Novel", "Book", 2015, 10, 3),
            "BorrowableItem.load_data should correctly parse and assign all fields")


    def test_str_before_load_data(self):
        result = str(self.item)
        expected = (
            "Item NO DATA LOADED: NO DATA LOADED (NO DATA LOADED)\n"
            "Year: NO DATA LOADED\n"
            "NO DATA LOADED/NO DATA LOADED on loan"
        )
        self.assertEqual(result, expected, 
                         "__str__ should return formatted string using default values when no data loaded")


    def test_str_after_load_data(self):
        self.item.load_data(self.sample_record)
        result = str(self.item)
        expected = (
            "Item 202: Novel (Book)\n"
            "Year: 2015\n"
            "3/10 on loan"
        )
        self.assertEqual(result, expected, 
                         "__str__ should return formatted string with loaded data")

