import unittest
from unittest.mock import patch
from datetime import datetime, timedelta
import d2.src.validate_user_input as validate_user_input  # adjust path if needed


class TestUserInput(unittest.TestCase):

    # ---------- is_int ----------
    def test_is_int_true(self):
        self.assertTrue(validate_user_input.is_int("123"))

    def test_is_int_false(self):
        self.assertFalse(validate_user_input.is_int("abc"))

    # ---------- is_float ----------
    def test_is_float_true(self):
        self.assertTrue(validate_user_input.is_float("3.14"))

    def test_is_float_false(self):
        self.assertFalse(validate_user_input.is_float("pi"))

    # ---------- read_string ----------
    @patch("builtins.input", side_effect=["", "hello"])
    @patch("builtins.print")
    def test_read_string_retry(self, mock_print, mock_input):
        result = validate_user_input.read_string("Enter:")
        self.assertEqual(result, "hello")
        mock_print.assert_called_with("Please enter a valid input.")

    @patch("builtins.input", return_value="test")
    def test_read_string_valid(self, mock_input):
        self.assertEqual(validate_user_input.read_string("Enter:"), "test")

    # ---------- read_integer ----------
    @patch("builtins.input", side_effect=["abc", "10"])
    @patch("builtins.print")
    def test_read_integer_invalid_then_valid(self, mock_print, mock_input):
        self.assertEqual(validate_user_input.read_integer("Enter:"), 10)
        mock_print.assert_called_with("Please enter a whole number.")

    @patch("builtins.input", return_value="42")
    def test_read_integer_valid(self, mock_input):
        self.assertEqual(validate_user_input.read_integer("Enter:"), 42)

    # ---------- read_float ----------
    @patch("builtins.input", side_effect=["abc", "2.71"])
    @patch("builtins.print")
    def test_read_float_invalid_then_valid(self, mock_print, mock_input):
        self.assertEqual(validate_user_input.read_float("Enter:"), 2.71)
        mock_print.assert_called_with("Please enter a decimal number.")

    @patch("builtins.input", return_value="3.14")
    def test_read_float_valid(self, mock_input):
        self.assertEqual(validate_user_input.read_float("Enter:"), 3.14)

    # ---------- read_integer_range ----------
    @patch("builtins.input", side_effect=["50", "10"])
    @patch("builtins.print")
    def test_read_integer_range_out_of_range(self, mock_print, mock_input):
        result = validate_user_input.read_integer_range("Enter:", 5, 20)
        self.assertEqual(result, 10)
        mock_print.assert_called_with("Please enter a value between 5 and 20")

    @patch("builtins.input", return_value="15")
    def test_read_integer_range_valid(self, mock_input):
        self.assertEqual(validate_user_input.read_integer_range("Enter:", 5, 20), 15)

    # ---------- read_float_range ----------
    @patch("builtins.input", side_effect=["50.5", "10.5"])
    @patch("builtins.print")
    def test_read_float_range_out_of_range(self, mock_print, mock_input):
        result = validate_user_input.read_float_range("Enter:", 5.0, 20.0)
        self.assertEqual(result, 10.5)
        mock_print.assert_called_with("Please enter a value between 5.0 and 20.0")

    @patch("builtins.input", return_value="12.5")
    def test_read_float_range_valid(self, mock_input):
        self.assertEqual(validate_user_input.read_float_range("Enter:", 5.0, 20.0), 12.5)

    # ---------- read_bool ----------
    @patch("builtins.input", side_effect=["maybe", "y"])
    @patch("builtins.print")
    def test_read_bool_invalid_then_valid(self, mock_print, mock_input):
        self.assertEqual(validate_user_input.read_bool("Confirm?"), "y")
        mock_print.assert_called_with("Please enter 'y' or 'n'")

    @patch("builtins.input", return_value="N")
    def test_read_bool_valid_uppercase(self, mock_input):
        self.assertEqual(validate_user_input.read_bool("Confirm?"), "n")

    # ---------- read_contact_num ----------
    @patch("builtins.input", side_effect=["abc", "12345", "0123456789"])
    @patch("builtins.print")
    def test_read_contact_num_invalid_then_valid(self, mock_print, mock_input):
        self.assertEqual(validate_user_input.read_contact_num("Enter:"), "0123456789")
        mock_print.assert_called_with("Please enter a valid contact number with at least 10 digits.")

    @patch("builtins.input", return_value="0987654321")
    def test_read_contact_num_valid(self, mock_input):
        self.assertEqual(validate_user_input.read_contact_num("Enter:"), "0987654321")

    # ---------- read_date ----------
    @patch("builtins.input", side_effect=["2020-05-15"])
    def test_read_date_valid(self, mock_input):
        self.assertEqual(validate_user_input.read_date("Enter:"), "2020-05-15")

    @patch("builtins.input", side_effect=["15-05-2020", "2020-05-15"])
    @patch("builtins.print")
    def test_read_date_invalid_then_valid(self, mock_print, mock_input):
        result = validate_user_input.read_date("Enter:")
        self.assertEqual(result, "2020-05-15")
        mock_print.assert_called_with("❌ Invalid date format! Please use YYYY-MM-DD (e.g., 2020-05-15).")

    @patch("builtins.input")
    @patch("builtins.print")
    def test_read_date_future_date(self, mock_print, mock_input):
        future_date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        mock_input.side_effect = [future_date, "2020-01-01"]
        result = validate_user_input.read_date("Enter:")
        self.assertEqual(result, "2020-01-01")
        mock_print.assert_called_with("❌ Date cannot be in the future. Please enter a valid past date.")


