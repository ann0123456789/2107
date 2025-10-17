from datetime import datetime

"""
Author: Lim Sweet Ann
"""

class Employee:
    """Represents an employee in the payroll system."""

    def __init__(self, name, age, contact, role, base_salary, hire_date):
        """
        Initialize a new Employee instance.

        Args:
            name (str): Full name of the employee.
            age (int): Age of the employee.
            contact (str): Contact information (phone/email).
            role (str): Job title or role of the employee.
            base_salary (float): Employee's base salary.
            hire_date (str | datetime): Hire date in 'YYYY-MM-DD' format or datetime object.
        """
        self.name = name
        self.age = age
        self.contact = contact
        self.role = role
        self.base_salary = base_salary

        # ✅ Handle both string and datetime
        if isinstance(hire_date, str):
            self.hire_date = datetime.strptime(hire_date, "%Y-%m-%d")
        else:
            self.hire_date = hire_date

        # Automatically compute years of service
        self.years_of_service = self._calculate_years_of_service()

        self.performance_rating = "No rating"
        self.late_days = 0
        self.remaining_leave = 30
        self.penalties = 0
        self.bonuses = 0

    def _calculate_years_of_service(self):
        """
        Calculate the number of full years the employee has worked.

        Returns:
            int: Number of full years of service based on hire date.
        """
        today = datetime.now()
        years = today.year - self.hire_date.year

        # Subtract one if today is before the hire anniversary this year
        if (today.month, today.day) < (self.hire_date.month, self.hire_date.day):
            years -= 1
        return years

    def __str__(self):
        """
        Return a human-readable string representation of the employee.

        Returns:
            str: Formatted string containing name, role, age, base salary, and years of service.
        """
        return (
            f"{self.name} ({self.role}, Age: {self.age}, "
            f"Base Salary: ${self.base_salary:.2f}, Years of Service: {self.years_of_service})"
        )
