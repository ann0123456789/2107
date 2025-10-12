from datetime import datetime

class Employee:
    """Represents an employee in the payroll system."""

    def __init__(self, name, age, contact, role, base_salary, hire_date):
        self.name = name
        self.age = age
        self.contact = contact
        self.role = role
        self.base_salary = base_salary

        # Parse hire date string into a datetime object
        self.hire_date = datetime.strptime(hire_date, "%Y-%m-%d")

        # Automatically compute years of service
        self.years_of_service = self._calculate_years_of_service()

        self.performance_rating = "No rating"
        self.late_days = 0
        self.remaining_leave = 30
        self.penalties = 0
        self.bonuses = 0

    def _calculate_years_of_service(self):
        """Compute how many full years the employee has worked."""
        today = datetime.now()
        years = today.year - self.hire_date.year

        # If today’s date is before the hire anniversary this year, subtract one
        if (today.month, today.day) < (self.hire_date.month, self.hire_date.day):
            years -= 1
        return years

    def __str__(self):
        return (
            f"{self.name} ({self.role}, Age: {self.age}, "
            f"Base Salary: ${self.base_salary:.2f}, Years of Service: {self.years_of_service})"
        )
