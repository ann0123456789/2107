import unittest
import json
import os
from unittest.mock import patch
from d2.src.data_manager import DataManager  


class DummyEmployee:
    """A simple dummy class to simulate Employee objects."""
    def __init__(self, name, age, contact, role, base_salary, hire_year):
        self.name = name
        self.age = age
        self.contact = contact
        self.role = role
        self.base_salary = base_salary
        self.hire_year = hire_year

    def __dict__(self):
        return {
            "name": self.name,
            "age": self.age,
            "contact": self.contact,
            "role": self.role,
            "base_salary": self.base_salary,
            "hire_year": self.hire_year,
        }


class TestDataManager(unittest.TestCase):
    """Test all branches of DataManager with one assert per test and clear messages."""

    def setUp(self):
        self.temp_file = "temp_employees.json"
        if os.path.exists(self.temp_file):
            os.remove(self.temp_file)

    def tearDown(self):
        if os.path.exists(self.temp_file):
            os.remove(self.temp_file)

    # ---- load_employees ----
    def test_load_employees_file_not_found(self):
        dm = DataManager(filepath="missing.json")
        self.assertEqual(dm._employees, [], "Expected empty list when file not found.")

    def test_load_employees_invalid_json(self):
        with open(self.temp_file, "w") as f:
            f.write("invalid json")
        dm = DataManager(filepath=self.temp_file)
        self.assertEqual(dm._employees, [], "Expected empty list when JSON is invalid.")

    @patch("src.data_mgmt.Employee", side_effect=lambda **k: DummyEmployee(**k))
    def test_load_employees_valid_list(self, mock_emp):
        data = [{"name": "Ann", "age": 30, "contact": "123", "role": "HR", "base_salary": 5000, "hire_year": 2020}]
        with open(self.temp_file, "w") as f:
            json.dump(data, f)
        dm = DataManager(filepath=self.temp_file)
        self.assertEqual(len(dm._employees), 1, "Expected one employee loaded from valid JSON list.")

    @patch("src.data_mgmt.Employee", side_effect=lambda **k: DummyEmployee(**k))
    def test_load_employees_invalid_structure(self, mock_emp):
        with open(self.temp_file, "w") as f:
            json.dump({"not": "alist"}, f)
        dm = DataManager(filepath=self.temp_file)
        self.assertEqual(dm._employees, [], "Expected empty list when JSON root is not a list.")

    # ---- save_payroll ----
    @patch.object(DataManager, "save_employees")
    def test_save_payroll_calls_save_employees(self, mock_save):
        dm = DataManager(filepath=self.temp_file)
        dm.save_payroll()
        self.assertTrue(mock_save.called, "Expected save_employees to be called by save_payroll.")

    # ---- employee_exists ----
    def test_employee_exists_true(self):
        dm = DataManager(filepath=self.temp_file)
        dm._employees = [DummyEmployee("Ann", 30, "123", "HR", 5000, 2020)]
        self.assertTrue(dm.employee_exists("ann"), "Expected True when employee name exists (case-insensitive).")

    def test_employee_exists_false(self):
        dm = DataManager(filepath=self.temp_file)
        dm._employees = [DummyEmployee("Bob", 30, "123", "HR", 5000, 2020)]
        self.assertFalse(dm.employee_exists("Alice"), "Expected False when employee name not found.")

    # ---- register_employee ----
    @patch("src.data_mgmt.can_employ", return_value=False)
    def test_register_employee_too_young(self, mock_can):
        dm = DataManager(filepath=self.temp_file)
        result = dm.register_employee("Ann", 16, "123", "HR", 5000, 2020)
        self.assertIsNone(result, "Expected None when employee is under 18.")

    @patch("src.data_mgmt.can_employ", return_value=True)
    def test_register_employee_already_exists(self, mock_can):
        dm = DataManager(filepath=self.temp_file)
        dm._employees = [DummyEmployee("Ann", 30, "123", "HR", 5000, 2020)]
        result = dm.register_employee("Ann", 30, "123", "HR", 5000, 2020)
        self.assertIsNone(result, "Expected None when employee name already exists.")

    @patch("src.data_mgmt.can_employ", return_value=True)
    @patch("src.data_mgmt.Employee", side_effect=lambda *a, **k: DummyEmployee(*a, **k))
    def test_register_employee_successful(self, mock_emp, mock_can):
        dm = DataManager(filepath=self.temp_file)
        result = dm.register_employee("Alice", 25, "123", "Engineer", 4000, 2021)
        self.assertIsNotNone(result, "Expected valid Employee object when registration is successful.")

    # ---- get_employee_by_name ----
    def test_get_employee_by_name_found(self):
        dm = DataManager(filepath=self.temp_file)
        dm._employees = [DummyEmployee("Alice", 25, "123", "Engineer", 4000, 2021)]
        result = dm.get_employee_by_name("alice")
        self.assertEqual(result.name, "Alice", "Expected to find employee 'Alice'.")

    def test_get_employee_by_name_not_found(self):
        dm = DataManager(filepath=self.temp_file)
        dm._employees = [DummyEmployee("Bob", 25, "123", "Engineer", 4000, 2021)]
        result = dm.get_employee_by_name("Charlie")
        self.assertIsNone(result, "Expected None when employee not found.")

    # ---- get_all_employees ----
    def test_get_all_employees_returns_list(self):
        dm = DataManager(filepath=self.temp_file)
        dm._employees = [DummyEmployee("Ann", 25, "123", "Engineer", 4000, 2021)]
        result = dm.get_all_employees()
        self.assertEqual(len(result), 1, "Expected list containing one employee.")

