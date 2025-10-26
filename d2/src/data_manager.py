import json
from src.employee import Employee
from src.business_logic import can_employ
from datetime import datetime

"""
Author: Lim Sweet Ann
"""

class DataManager:
    """Handles storage, retrieval, and registration of employee data."""

    def __init__(self, filepath="d2\employees.json"):
        """
        Initialize a DataManager instance and load existing employee data.

        Args:
            filepath (str, optional): Path to the employee JSON file.
                Defaults to "employees.json".
        """
        self.filepath = filepath
        self._employees = []
        self.load_employees()

    def load_employees(self):
        """
        Load employee records from the JSON file.

        Reads the JSON file specified by `self.filepath` and reconstructs
        each employee as an `Employee` object. If the file is missing or
        contains invalid JSON, initializes an empty employee list.

        Returns:
            None
        """
        try:
            with open(self.filepath, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    for emp in data:
                        # convert string date back to datetime if needed
                        if "hire_date" in emp and isinstance(emp["hire_date"], str):
                            try:
                                emp["hire_date"] = datetime.fromisoformat(emp["hire_date"])
                            except ValueError:
                                pass

                        # ✅ keep only the fields the constructor needs
                        allowed_keys = ["name", "age", "contact", "role", "base_salary", "hire_date"]
                        filtered = {k: emp[k] for k in allowed_keys if k in emp}

                        employee = Employee(**filtered)

                        # ✅ restore any extra attributes manually
                        for key, value in emp.items():
                            if key not in allowed_keys:
                                setattr(employee, key, value)

                        self._employees.append(employee)
                else:
                    self._employees = []
        except (FileNotFoundError, json.JSONDecodeError):
            self._employees = []

    def save_employees(self):
        """
        Save all employee data to the JSON file.
        Converts datetime objects to strings for JSON compatibility.
        """
        serializable_data = []
        for e in self._employees:
            emp_dict = e.__dict__.copy()
            # Convert datetime to string if needed
            for key, value in emp_dict.items():
                if hasattr(value, "isoformat"):  # checks if it's a datetime/date
                    emp_dict[key] = value.isoformat()
            serializable_data.append(emp_dict)

        with open(self.filepath, "w") as f:
            json.dump(serializable_data, f, indent=4)


    def save_payroll(self):
        """
        Save payroll information to storage.

        Currently, this method uses the same file and structure as
        `save_employees()` but serves as a placeholder for future
        payroll-specific exports.

        Returns:
            None
        """
        self.save_employees()

    def employee_exists(self, name):
        """
        Check if an employee already exists by name.

        Args:
            name (str): The employee’s full name to check.

        Returns:
            bool: True if an employee with the given name exists,
                otherwise False.
        """
        return any(emp.name.lower() == name.lower() for emp in self._employees)

    def register_employee(self, name, age, contact, role, base_salary, hire_year):
        """
        Register a new employee if valid and not already existing.

        Validates the employee’s age and checks for duplicate names
        before creating a new `Employee` object.

        Args:
            name (str): Full name of the employee.
            age (int): Employee’s age (must be ≥ 18).
            contact (str): Contact number or email.
            role (str): Job title or role.
            base_salary (float): Monthly or annual base salary.
            hire_year (str): Hire date in 'YYYY-MM-DD' format.

        Returns:
            Employee | None: The newly registered `Employee` object if
            successful, or None if validation fails.
        """
        if not can_employ(age):
            print("❌ Employee must be at least 18 years old.")
            return None
        if self.employee_exists(name):
            print("⚠️  Employee with this name already exists.")
            return None

        new_emp = Employee(name, age, contact, role, base_salary, hire_year)
        self._employees.append(new_emp)
        self.save_employees()
        print(f"✅ Employee {name} successfully registered.")
        return new_emp

    def get_employee_by_name(self, name):
        """
        Retrieve an employee object by name.

        Args:
            name (str): The name of the employee to search for.

        Returns:
            Employee | None: The matching `Employee` object if found,
            otherwise None.
        """
        for emp in self._employees:
            if emp.name.lower() == name.lower():
                return emp
        return None

    def get_all_employees(self):
        """
        Retrieve all registered employees.

        Returns:
            list[Employee]: A list of all `Employee` objects currently stored.
        """
        return self._employees
    
    def update_employee(self, updated_emp):
        """
        Update an existing employee and save changes to JSON.
        """
        for i, emp in enumerate(self._employees):
            if emp.name.lower() == updated_emp.name.lower():
                self._employees[i] = updated_emp
                self.save_employees()
                print(f"💾 Employee {emp.name}'s data updated successfully.")
                return True
        print("⚠️ Employee not found. Update failed.")
        return False
