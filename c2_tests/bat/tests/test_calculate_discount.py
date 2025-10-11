import unittest
from src import business_logic as logic

class TestCalculateDiscount(unittest.TestCase):
    # --- calculate_discount tests ---
    # --- Invalid input ---
    def test_invalid_negative_age(self):
        result = logic.calculate_discount(-1)
        self.assertEqual(result, "ERROR", "Negative age should return 'ERROR'.")

    # --- No discount (<50) ---
    def test_age_0_no_discount(self):
        result = logic.calculate_discount(0)
        self.assertEqual(result, 0, "Age 0 should receive 0% discount.")

    def test_age_25_no_discount(self):
        result = logic.calculate_discount(25)
        self.assertEqual(result, 0, "Age 25 should receive 0% discount.")

    def test_age_49_no_discount(self):
        result = logic.calculate_discount(49)
        self.assertEqual(result, 0, "Age 49 should receive 0% discount (below 50).")

    # --- 10% discount (50 ≤ age < 65) ---
    def test_age_50_gets_10_percent_discount(self):
        result = logic.calculate_discount(50)
        self.assertEqual(result, 10, "Age 50 should receive 10% discount.")

    def test_age_60_gets_10_percent_discount(self):
        result = logic.calculate_discount(60)
        self.assertEqual(result, 10, "Age 60 should receive 10% discount.")

    def test_age_64_gets_10_percent_discount(self):
        result = logic.calculate_discount(64)
        self.assertEqual(result, 10, "Age 64 should receive 10% discount (under 65).")

    # --- 15% discount (65 ≤ age < 90) ---
    def test_age_65_gets_15_percent_discount(self):
        result = logic.calculate_discount(65)
        self.assertEqual(result, 15, "Age 65 should receive 15% discount.")

    def test_age_75_gets_15_percent_discount(self):
        result = logic.calculate_discount(75)
        self.assertEqual(result, 15, "Age 75 should receive 15% discount.")

    def test_age_89_gets_15_percent_discount(self):
        result = logic.calculate_discount(89)
        self.assertEqual(result, 15, "Age 89 should receive 15% discount (under 90).")

    # --- 100% discount (≥90) ---
    def test_age_90_gets_100_percent_discount(self):
        result = logic.calculate_discount(90)
        self.assertEqual(result, 100, "Age 90 should receive 100% discount.")

    def test_age_100_gets_100_percent_discount(self):
        result = logic.calculate_discount(100)
        self.assertEqual(result, 100, "Age 100 should receive 100% discount.")