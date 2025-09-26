import unittest
from unittest.mock import patch
from src import user_input

class TestUserInput(unittest.TestCase):
    # tests for is_int
    def test_is_int_true(self):
        self.assertTrue(user_input.is_int("5"))

    def test_is_int_false(self):
        self.assertFalse(user_input.is_int("abc"))

    # tests for is_float
    def test_is_float_true(self):
        self.assertTrue(user_input.is_float("3.14"))

    def test_is_float_false(self):
        self.assertFalse(user_input.is_float("hello"))

    # tests for read_string
    @patch("builtins.input", return_value="hello")
    def test_read_string(self, mock_input):
        self.assertEqual(user_input.read_string("Enter:"), "hello")

    # tests for read_integer
    @patch("builtins.input", return_value="42")
    def test_read_integer_valid(self, mock_input):
        self.assertEqual(user_input.read_integer("Enter:"), 42)

    @patch("builtins.input", side_effect=["abc", "10"])
    def test_read_integer_invalid_then_valid(self, mock_input):
        self.assertEqual(user_input.read_integer("Enter:"), 10)

    # tests for read_float
    @patch("builtins.input", return_value="2.71")
    def test_read_float_valid(self, mock_input):
        self.assertEqual(user_input.read_float("Enter:"), 2.71)

    @patch("builtins.input", side_effect=["hello", "3.5"])
    def test_read_float_invalid_then_valid(self, mock_input):
        self.assertEqual(user_input.read_float("Enter:"), 3.5)

    # tests for read_integer_range
    @patch("builtins.input", return_value="7")
    def test_read_integer_range_valid(self, mock_input):
        self.assertEqual(user_input.read_integer_range("Enter:", 1, 10), 7)

    @patch("builtins.input", side_effect=["0", "5"])
    def test_read_integer_range_out_of_range_then_valid(self, mock_input):
        self.assertEqual(user_input.read_integer_range("Enter:", 1, 10), 5)

    # tests for read_float_range
    @patch("builtins.input", return_value="3.3")
    def test_read_float_range_valid(self, mock_input):
        self.assertEqual(user_input.read_float_range("Enter:", 1.0, 5.0), 3.3)

    @patch("builtins.input", side_effect=["0.0", "2.5"])
    def test_read_float_range_out_of_range_then_valid(self, mock_input):
        self.assertEqual(user_input.read_float_range("Enter:", 1.0, 5.0), 2.5)

    # tests for read_bool
    @patch("builtins.input", return_value="n")
    def test_read_bool_valid(self, mock_input):
        self.assertEqual(user_input.read_bool("Enter:"), "n")

    @patch("builtins.input", side_effect=["x", "Y"])
    def test_read_bool_invalid_then_valid(self, mock_input):
        self.assertEqual(user_input.read_bool("Enter:"), "y")

    