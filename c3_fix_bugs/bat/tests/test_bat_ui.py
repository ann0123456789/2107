import unittest
from unittest.mock import patch

from src.bat_ui import BatUI

# Dummy data manager for tests
class DummyDataManager:
    def __init__(self):
        self._patron_data = []

# Dummy patron and loan classes for testing
class DummyItem:
    def __init__(self, _id):
        self._id = _id

class DummyLoan:
    def __init__(self, _item):
        self._item = _item

class DummyPatron:
    def __init__(self, name, age, loans=None):
        self._name = name
        self._age = age
        self._loans = loans or []

class TestReturnItemMenu(unittest.TestCase):
    def setUp(self):
        self.ui = BatUI(DummyDataManager())

    @patch("builtins.input", side_effect=["Alice", "30"])
    @patch("src.bat_ui.search.find_patron_by_name_and_age", return_value=None)
    def test_return_item_patron_not_found(self, mock_search, mock_input):
        """Patron does not exist in the system"""
        result = self.ui._return_item()
        self.assertEqual(result, self.ui._main_menu)

    @patch("builtins.input", side_effect=["Bob", "40"])
    @patch("src.bat_ui.search.find_patron_by_name_and_age")
    def test_return_item_no_loans(self, mock_search, mock_input):
        """Patron exists but has no loans"""
        mock_search.return_value = DummyPatron("Bob", 40, [])
        result = self.ui._return_item()
        self.assertEqual(result, self.ui._main_menu)

    @patch("builtins.input", side_effect=["Carol", "35", "99", "1"])
    @patch("src.bat_ui.search.find_patron_by_name_and_age")
    @patch("src.bat_ui.logic.process_return")
    def test_return_item_invalid_item_id_then_valid(self, mock_process_return, mock_search, mock_input):
        """Patron enters invalid item ID first, then correct one"""
        loans = [DummyLoan(DummyItem(1))]
        mock_search.return_value = DummyPatron("Carol", 35, loans)
        result = self.ui._return_item()
        mock_process_return.assert_called_once_with(mock_search.return_value, 1)
        self.assertEqual(result, self.ui._main_menu)

    @patch("builtins.input", side_effect=["Dave", "28", "1"])
    @patch("src.bat_ui.search.find_patron_by_name_and_age")
    @patch("src.bat_ui.logic.process_return")
    def test_return_item_successful(self, mock_process_return, mock_search, mock_input):
        """Patron exists and has one active loan"""
        loans = [DummyLoan(DummyItem(1))]
        mock_search.return_value = DummyPatron("Dave", 28, loans)
        result = self.ui._return_item()
        mock_process_return.assert_called_once_with(mock_search.return_value, 1)
        self.assertEqual(result, self.ui._main_menu)
