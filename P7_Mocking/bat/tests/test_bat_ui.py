import unittest 
from unittest import mock

from src.bat_ui import BatUI

class TestMainMenu(unittest.TestCase):
    def setUp(self):
        self.ui = BatUI(None) 

    @mock.patch('src.user_input.read_integer_range')
    def test_choice_1_goes_to_loan_item(self, mock_read):
        mock_read.return_value = 1
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM", 
                         "Choosing 1 should go to LOAN ITEM screen")

    @mock.patch('src.user_input.read_integer_range')
    def test_choice_2_goes_to_return_item(self, mock_read):
        mock_read.return_value = 2
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "RETURN ITEM", 
                         "Choosing 2 should go to RETURN ITEM screen")
    
    @mock.patch('src.user_input.read_integer_range')
    def test_choice_3_goes_to_search_for_patron(self, mock_read):
        mock_read.return_value = 3
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON", 
                         "Choosing 3 should go to SEARCH FOR PATRON screen")
    
    @mock.patch('src.user_input.read_integer_range')
    def test_choice_4_goes_to_register_patron(self, mock_read):
        mock_read.return_value = 4
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "REGISTER PATRON", 
                         "Choosing 4 should go to REGISTER PATRON screen")

    @mock.patch('src.user_input.read_integer_range')
    def test_choice_5_goes_to_access_makerspace(self, mock_read):
        mock_read.return_value = 5
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE", 
                         "Choosing 5 should go to ACCESS MAKERSPACE screen")
        
    @mock.patch('src.user_input.read_integer_range')
    def test_choice_6_goes_to_quit(self, mock_read):
        mock_read.return_value = 6
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "QUIT", 
                         "Choosing 6 should go to QUIT screen")
        

    # ---------------invalid tests---------------------

    @mock.patch('src.user_input.read_integer')
    def test_negative_number(self, mock_read):
        mock_read.side_effect = [-1, 3]  
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON", 
                         "After entering a negative number, choosing 3 should go to SEARCH FOR PATRON screen")

    @mock.patch('src.user_input.read_integer')
    def test_large_number(self, mock_read):
        mock_read.side_effect = [9999999, 3]
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON", 
                         "After entering a negative number, choosing 3 should go to SEARCH FOR PATRON screen")

    @mock.patch('src.user_input.read_string')
    def test_string_input(self, mock_read):
        mock_read.side_effect = ['hello', '5']
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE", 
                         "After entering a string, choosing 5 should go to ACCESS MAKERSPACE screen")

    @mock.patch('src.user_input.read_integer')
    def test_multiple_invalid_then_valid(self, mock_read):
        mock_read.side_effect = [-1, 0, 7, 5]  
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE", 
                         "After entering invalid inputs, choosing 5 should go to ACCESS MAKERSPACE screen")
