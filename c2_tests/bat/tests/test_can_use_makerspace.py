import unittest
from src import business_logic as logic

class TestCanUseMakerspace(unittest.TestCase):
     # --- can_use_makerspace tests ---
    # --- Valid usage conditions ---
    def test_can_use_makerspace_adult_with_training_and_no_fees(self):
        result = logic.can_use_makerspace(25, 0, True)
        self.assertTrue(result, "Adult with training and no fees should be allowed to use the makerspace.")

    # --- Underage patrons ---
    def test_cannot_use_makerspace_if_underage_with_training_and_no_fees(self):
        result = logic.can_use_makerspace(17, 0, True)
        self.assertFalse(result, "Underage patron should not be allowed even with training and no fees.")

    def test_cannot_use_makerspace_if_underage_without_training(self):
        result = logic.can_use_makerspace(15, 0, False)
        self.assertFalse(result, "Underage patron without training should not be allowed to use the makerspace.")

    # --- Fees prevent use ---
    def test_cannot_use_makerspace_with_small_fee(self):
        result = logic.can_use_makerspace(25, 0.01, True)
        self.assertFalse(result, "Adult with any outstanding fees should not be allowed to use the makerspace.")

    def test_cannot_use_makerspace_with_large_fee(self):
        result = logic.can_use_makerspace(35, 50, True)
        self.assertFalse(result, "Adult with large outstanding fees should not be allowed to use the makerspace.")

    # --- Missing training prevents use ---
    def test_cannot_use_makerspace_without_training(self):
        result = logic.can_use_makerspace(30, 0, False)
        self.assertFalse(result, "Adult without makerspace training should not be allowed to use the makerspace.")

    # --- Negative input validation ---
    def test_cannot_use_makerspace_negative_age(self):
        result = logic.can_use_makerspace(-5, 0, True)
        self.assertFalse(result, "Negative age should not be accepted.")

    def test_cannot_use_makerspace_negative_fees(self):
        result = logic.can_use_makerspace(25, -10, True)
        self.assertFalse(result, "Negative fees value should not be accepted.")
