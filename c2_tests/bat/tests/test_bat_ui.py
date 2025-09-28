import unittest
from unittest.mock import patch
from src.bat_ui import BatUI


class TestMainMenu(unittest.TestCase):
    def setUp(self):
        self.ui = BatUI(None)

    def test_get_current_screen_main_menu(self):
        self.ui._current_screen = self.ui._main_menu
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU",
                         "Main menu should map to MAIN MENU string")

    @patch("builtins.input", side_effect=["1"])
    def test_choice_1_goes_to_loan_item(self, mock_input):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM",
                         "Choosing 1 should go to LOAN ITEM screen")

    @patch("builtins.input", side_effect=["2"])
    def test_choice_2_goes_to_return_item(self, mock_input):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "RETURN ITEM",
                         "Choosing 2 should go to RETURN ITEM screen")

    @patch("builtins.input", side_effect=["3"])
    def test_choice_3_goes_to_search_for_patron(self, mock_input):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON",
                         "Choosing 3 should go to SEARCH FOR PATRON screen")

    @patch("builtins.input", side_effect=["4"])
    def test_choice_4_goes_to_register_patron(self, mock_input):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "REGISTER PATRON",
                         "Choosing 4 should go to REGISTER PATRON screen")

    @patch("builtins.input", side_effect=["5"])
    def test_choice_5_goes_to_access_makerspace(self, mock_input):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE",
                         "Choosing 5 should go to ACCESS MAKERSPACE screen")

    @patch("builtins.input", side_effect=["6"])
    def test_choice_6_goes_to_quit(self, mock_input):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "QUIT",
                         "Choosing 6 should go to QUIT screen")

    @patch("builtins.input", side_effect=["0", "7", "10", "-2", "3"])
    def test_invalid_number_then_valid_number(self, mock_input):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON",
                         "After invalid numbers, choosing 3 should go to SEARCH FOR PATRON screen")

    @patch("builtins.input", side_effect=["hello", "3.14", "two", "5"])
    def test_string_then_valid_number(self, mock_input):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE",
                         "After string inputs, choosing 5 should go to ACCESS MAKERSPACE screen")
    
   


   
    
    