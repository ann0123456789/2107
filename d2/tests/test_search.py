import unittest
import d2.src.search_functions as search_functions  # adjust import if needed


class DummyEmployee:
    """Simple dummy Employee class for testing."""
    def __init__(self, name, role):
        self.name = name
        self.role = role


class TestSearch(unittest.TestCase):
    """Test find_employee_by_name and find_employee_by_role."""

    def setUp(self):
        self.employees = [
            DummyEmployee("Alice", "Engineer"),
            DummyEmployee("Bob", "Manager")
        ]

    # --- Tests for find_employee_by_name ---
    def test_find_employee_by_name_found(self):
        """Covers branch: match found."""
        result = search_functions.find_employee_by_name("alice", self.employees)
        self.assertEqual(result.name, "Alice", "Expected to find employee 'Alice'.")

    def test_find_employee_by_name_not_found(self):
        """Covers branch: no match found."""
        result = search_functions.find_employee_by_name("Charlie", self.employees)
        self.assertIsNone(result, "Expected None when employee name not found.")

    # --- Tests for find_employee_by_role ---
    def test_find_employee_by_role_found(self):
        """Covers branch: matching role found."""
        result = search_functions.find_employee_by_role("engineer", self.employees)
        self.assertEqual(len(result), 1, "Expected one employee with role 'Engineer'.")

    def test_find_employee_by_role_not_found(self):
        """Covers branch: no matching role found."""
        result = search_functions.find_employee_by_role("technician", self.employees)
        self.assertEqual(len(result), 0, "Expected no employees with role 'technician'.")
