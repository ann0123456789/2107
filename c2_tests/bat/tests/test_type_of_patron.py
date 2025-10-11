import unittest
from src import business_logic as logic

class TestTypeOfPatron(unittest.TestCase):

# --- type_of_patron tests ---
    # ERROR branch
    def test_type_of_patron_error(self):
        result = logic.type_of_patron(-1)
        self.assertEqual(result, "ERROR", "Age < 0 should return 'ERROR'")

    # Minor branch
    def test_type_of_patron_minor(self):
        result = logic.type_of_patron(10)
        self.assertEqual(result, "Minor", "Age 0-17 should return 'Minor'")

    # Adult branch
    def test_type_of_patron_adult(self):
        result = logic.type_of_patron(30)
        self.assertEqual(result, "Adult", "Age 18-89 should return 'Adult'")

    # Elderly branch
    def test_type_of_patron_elderly(self):
        result = logic.type_of_patron(95)
        self.assertEqual(result, "Elderly", "Age 90+ should return 'Elderly'")