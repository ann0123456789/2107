import json
from src.employee import Employee
from src.business_logic import can_employ

class DataManager:
    """Handles storage and management of employee data."""

    def __init__(self, filepath="employees.json"):
        self.filepath = filepath
        self._employees = []
        self.load_employees()

    def load_employees(self):
        """Load employee data from a JSON file."""
        try:
            with open(self.filepath, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    for emp in data:
                        self._employees.append(Employee(**emp))
                else:
                    self._employees = []
        except (FileNotFoundError, json.JSONDecodeError):
            self._employees = []

    def save_employees(self):
        """Save employee data to a JSON file."""
        with open(self.filepath, "w") as f:
            json.dump([e.__dict__ for e in self._employees], f, indent=4)

    def save_payroll(self):
        """Placeholder for payroll saving (uses same file for now)."""
        self.save_employees()

    def employee_exists(self, name):
        """Check if employee with given name already exists."""
        return any(emp.name.lower() == name.lower() for emp in self._employees)

    def register_employee(self, name, age, contact, role, base_salary, hire_year):
        """Register a new employee if valid."""
        if not can_employ(age):
            print("❌ Employee must be at least 18 years old.")
            return None
        if self.employee_exists(name):
            print("⚠️ Employee with this name already exists.")
            return None

        new_emp = Employee(name, age, contact, role, base_salary, hire_year)
        self._employees.append(new_emp)
        print(f"✅ Employee {name} successfully registered.")
        return new_emp

    def get_employee_by_name(self, name):
        """Retrieve employee by name."""
        for emp in self._employees:
            if emp.name.lower() == name.lower():
                return emp
        return None

    def get_all_employees(self):
        """Return a list of all registered employees."""
        return self._employees
