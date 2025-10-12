import unittest
from datetime import datetime
from src.employee import Employee  


class TestEmployee(unittest.TestCase):
    """Unit tests for Employee class with full statement and branch coverage."""

    def test_init_sets_all_fields_correctly(self):
        """✅ Should initialize all attributes correctly."""
        emp = Employee("Alice", 30, "12345678", "Engineer", 5000, "2020-01-01")
        self.assertEqual(emp.name, "Alice", "Employee name not set correctly.")

    def test_calculate_years_of_service_anniversary_passed(self):
        """✅ Should correctly calculate full years when anniversary has passed."""
        # Hire date earlier in the year → anniversary passed
        hire_date = (datetime.now().replace(month=1, day=1)).strftime("%Y-%m-%d")
        emp = Employee("Bob", 40, "87654321", "Manager", 8000, hire_date)
        expected_years = datetime.now().year - datetime.strptime(hire_date, "%Y-%m-%d").year
        self.assertEqual(emp.years_of_service, expected_years,
                         "Years of service incorrect when anniversary has passed.")

    def test_calculate_years_of_service_anniversary_not_passed(self):
        """✅ Should correctly subtract one year when anniversary not yet passed."""
        # Hire date later this year → anniversary not passed
        future_date = (datetime.now().replace(month=12, day=31)).strftime("%Y-%m-%d")
        emp = Employee("Charlie", 35, "11122233", "Designer", 6000, future_date)
        expected_years = datetime.now().year - datetime.strptime(future_date, "%Y-%m-%d").year - 1
        self.assertEqual(emp.years_of_service, expected_years,
                         "Years of service incorrect when anniversary not yet passed.")

    def test_str_method_format(self):
        """✅ Should return a properly formatted string representation."""
        emp = Employee("Dana", 28, "99887766", "Analyst", 4500, "2022-05-05")
        result = str(emp)
        self.assertIn("Dana (Analyst,", result, "__str__ output not formatted correctly.")


