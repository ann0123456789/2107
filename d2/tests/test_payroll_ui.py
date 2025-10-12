import unittest
from unittest.mock import patch
from src.payroll_ui import PayrollUI


class TestMainMenu(unittest.TestCase):
    """Unit tests for PayrollUI main menu navigation."""
    
    def setUp(self):
        self.ui = PayrollUI(None)

    def test_get_current_screen_main_menu(self):
        """✅ MAIN MENU should map correctly."""
        self.ui._current_screen = self.ui._main_menu
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU",
                         "Main menu should map to MAIN MENU string")

    @patch("src.payroll_ui.user_input.read_integer_range", side_effect=[1])
    def test_choice_1_goes_to_register_employee(self, mock_input):
        """✅ Choosing 1 should go to REGISTER EMPLOYEE screen."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "REGISTER EMPLOYEE",
                         "Choosing 1 should go to REGISTER EMPLOYEE screen")

    @patch("src.payroll_ui.user_input.read_integer_range", side_effect=[2])
    def test_choice_2_goes_to_record_performance(self, mock_input):
        """✅ Choosing 2 should go to RECORD PERFORMANCE screen."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "RECORD PERFORMANCE",
                         "Choosing 2 should go to RECORD PERFORMANCE screen")

    @patch("src.payroll_ui.user_input.read_integer_range", side_effect=[3])
    def test_choice_3_goes_to_calculate_salary(self, mock_input):
        """✅ Choosing 3 should go to CALCULATE SALARY screen."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "CALCULATE SALARY",
                         "Choosing 3 should go to CALCULATE SALARY screen")

    @patch("src.payroll_ui.user_input.read_integer_range", side_effect=[4])
    def test_choice_4_goes_to_manage_annual_leave(self, mock_input):
        """✅ Choosing 4 should go to MANAGE ANNUAL LEAVE screen."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "MANAGE ANNUAL LEAVE",
                         "Choosing 4 should go to MANAGE ANNUAL LEAVE screen")

    @patch("src.payroll_ui.user_input.read_integer_range", side_effect=[5])
    def test_choice_5_goes_to_search_employee(self, mock_input):
        """✅ Choosing 5 should go to SEARCH EMPLOYEE screen."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH EMPLOYEE",
                         "Choosing 5 should go to SEARCH EMPLOYEE screen")

    @patch("src.payroll_ui.user_input.read_integer_range", side_effect=[6])
    def test_choice_6_goes_to_quit(self, mock_input):
        """✅ Choosing 6 should go to QUIT screen."""
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "QUIT",
                         "Choosing 6 should go to QUIT screen")
