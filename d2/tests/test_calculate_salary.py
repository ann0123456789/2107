import unittest
import src.business_logic as logic

class TestSalaryCalculation(unittest.TestCase):

    def test_salary_no_negative_TC06(self):
        """Base salary = 1000, Penalties = 200, Bonuses = 0 → Salary = 800"""
        self.assertEqual(logic.calculate_salary(1000, 200, 0), 800, 
                         "Salary should be 800")

    def test_salary_no_negative_TC07(self):
        """Base salary = 1000, Penalties = 999, Bonuses = 0 → Salary = 1"""
        self.assertEqual(logic.calculate_salary(1000, 999, 0), 1, 
                         "Salary should be 1")

    def test_salary_no_negative_TC08(self):
        """Base salary = 1000, Penalties = 1000, Bonuses = 0 → Salary = 0"""
        self.assertEqual(logic.calculate_salary(1000, 1000, 0), 0, 
                         "Salary should be 0")

    def test_salary_no_negative_TC09(self):
        """Base salary = 1000, Penalties = 1001, Bonuses = 0 → Salary = 0"""
        self.assertEqual(logic.calculate_salary(1000, 1001, 0), 0, 
                         "Salary should not be negative, expected 0")

    def test_salary_no_negative_TC10(self):
        """Base salary = 800, Penalties = 1000, Bonuses = 0 → Salary = 0"""
        self.assertEqual(logic.calculate_salary(800, 1000, 0), 0, 
                         "Salary should not be negative, expected 0")
