"""
Author: Lim Sweet Ann
"""

def can_employ(age):
    """
    Check if a person is eligible for employment based on age.

    Args:
        age (int): The age of the individual.

    Returns:
        bool: True if the person is 18 or older, otherwise False.
    """
    return age >= 18


def calculate_salary(base_salary, penalties, bonuses):
    """
    Calculate the final salary after applying penalties and bonuses.

    Args:
        base_salary (float): The employee's base salary.
        penalties (float): Total deductions due to penalties.
        bonuses (float): Total additional bonuses.

    Returns:
        float: Final calculated salary, ensuring it is not negative.
    """
    salary = base_salary + bonuses - penalties
    return max(salary, 0)


def calculate_loyalty_bonus(base_salary, years_of_service):
    """
    Calculate loyalty bonus based on years of service.

    Loyalty bonus increases with service duration:
        - <1 year: 0%
        - 1–3 years: 5%
        - 3–5 years: 10%
        - 5–10 years: 15%
        - >10 years: 20%

    Args:
        base_salary (float): The employee’s base salary.
        years_of_service (int): Number of years the employee has served.

    Returns:
        float: The calculated loyalty bonus amount.
    """
    if years_of_service < 1:
        rate = 0
    elif 1 <= years_of_service < 3:
        rate = 0.05
    elif 3 <= years_of_service < 5:
        rate = 0.10
    elif 5 <= years_of_service <= 10:
        rate = 0.15
    else:  # >10 years
        rate = 0.20
    return base_salary * rate


def approve_leave(employee, requested_days):
    """
    Approve or reject an employee's leave request.

    Args:
        employee (object): Employee object containing remaining leave.
        requested_days (int): Number of leave days requested.

    Returns:
        bool: True if leave is approved and deducted, False otherwise.
    """
    if requested_days <= employee.remaining_leave:
        employee.remaining_leave -= requested_days
        return True
    return False


def calculate_performance_bonus(base_salary, rating):
    """
    Calculate performance-based bonus or penalty.

    Bonus/penalty rates by rating:
        - Excellent: +10%
        - Satisfactory: +5%
        - Poor: -1%
        - No rating: 0%
        - Invalid: raises ValueError

    Args:
        base_salary (float): The employee’s base salary.
        rating (str): Performance rating ("Excellent", "Satisfactory", "Poor", "No rating").

    Returns:
        float: Calculated performance bonus amount (can be negative).

    Raises:
        ValueError: If the performance rating is invalid.
    """
    if rating == "Excellent":
        rate = 0.10
    elif rating == "Satisfactory":
        rate = 0.05
    elif rating == "Poor":
        rate = -0.01
    elif rating == "No rating":
        rate = 0.0
    else:
        raise ValueError("Invalid performance rating")
    return base_salary * rate


def calculate_final_salary(base_salary, years_of_service, performance_rating, late_days):
    """
    Calculate the employee's final salary.

    Formula includes:
        - Base salary
        - Loyalty bonus (based on years of service)
        - Performance bonus (based on rating)
        - Penalty for late days (5 per day)

    Args:
        base_salary (float): The employee’s base salary.
        years_of_service (int): Number of years worked.
        performance_rating (str): Performance rating string.
        late_days (int): Number of days the employee was late or absent.

    Returns:
        float: Final calculated salary (never below zero).
    """
    loyalty_pct = calculate_loyalty_bonus(base_salary, years_of_service)
    performance_pct = calculate_performance_bonus(base_salary, performance_rating)
    salary = base_salary + loyalty_pct + performance_pct - (late_days * 5)
    return max(salary, 0)


def record_performance(employee, rating, late_days):
    """
    Record an employee's performance and lateness.

    Converts numeric performance rating into text and updates
    the employee’s record with rating, lateness, and penalties.

    Rating mapping:
        - 0 → "Poor"
        - 1 → "Satisfactory"
        - 2 → "Excellent"
        - other → "No rating"

    Penalty = late_days × 5

    Args:
        employee (object): Employee object to update.
        rating (int): Numeric rating value (0, 1, 2, or other).
        late_days (int): Number of late or absent days.

    Returns:
        None
    """
    if rating == 0:
        rating_text = "Poor"
    elif rating == 1:
        rating_text = "Satisfactory"
    elif rating == 2:
        rating_text = "Excellent"
    else:
        rating_text = "No rating"

    employee.performance_rating = rating_text
    employee.late_days = late_days
    employee.penalties = late_days * 5

    print(f"✅ Recorded performance for {employee.name}: {rating_text}, Late/Absent days: {late_days}")
