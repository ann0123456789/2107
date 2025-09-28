import unittest
from unittest.mock import patch
from src.bat import Bat

class TestBat(unittest.TestCase):

    @patch("builtins.print")  
    @patch("builtins.input", side_effect=["6"])  
    def test_run_executes_and_quits(self, mock_input, mock_print):
        bat = Bat()
        bat.run()
        self.assertGreaterEqual(
            mock_input.call_count,
            1,
            "Expected 'input()' to be called at least once during Bat.run(), "
            "but it was not called as expected."
        )
