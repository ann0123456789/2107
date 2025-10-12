def can_employ(age):
    """Return True if age >= 18, else False"""
    return age >= 18

def calculate_salary(base_salary, penalties, bonuses):
    salary = base_salary + bonuses - penalties
    return max(salary, 0)

def calculate_loyalty_bonus(base_salary, years_of_service):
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
    """Approve or reject annual leave requests."""
    if requested_days <= employee.remaining_leave:
        employee.remaining_leave -= requested_days
        return True
    return False


def calculate_performance_bonus(base_salary, rating):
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
    """Calculate final salary with loyalty bonus, performance bonus, and late penalties"""
    loyalty_pct = calculate_loyalty_bonus(base_salary, years_of_service)
    performance_pct = calculate_performance_bonus(base_salary, performance_rating)
    
    salary = base_salary + loyalty_pct + performance_pct - (late_days * 5)
    
    # Ensure salary never goes below zero
    return max(salary, 0)

def record_performance(employee, rating, late_days):
    """
    Update the employee's performance rating and attendance record.
    Apply penalties for lateness or absence.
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
