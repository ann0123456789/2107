import pytest
from hypothesis import given, strategies as st
from src import business_logic

# --- Test: can_employ() eligibility ---
@given(age=st.integers(min_value=0, max_value=100))
def test_can_employ_age_eligibility(age):
    result = business_logic.can_employ(age)
    if age >= 18:
        assert result is True
    else:
        assert result is False


# ---  Test: calculate_loyalty_bonus() returns correct tier ---
@given(
    base_salary=st.floats(min_value=1000, max_value=20000),
    years_of_service=st.integers(min_value=0, max_value=30)
)
def test_calculate_loyalty_bonus_tiers(base_salary, years_of_service):
    bonus = business_logic.calculate_loyalty_bonus(base_salary, years_of_service)
    rate = bonus / base_salary if base_salary > 0 else 0

    # Valid bonus rates only
    valid_rates = {0, 0.05, 0.10, 0.15, 0.20}
    assert any(abs(rate - r) < 1e-6 for r in valid_rates), f"Unexpected rate {rate}"


# --- Test: calculate_performance_bonus() handles valid and invalid ratings ---
@given(
    base_salary=st.floats(min_value=1000, max_value=20000),
    rating=st.sampled_from(["Excellent", "Satisfactory", "Poor", "No rating"])
)
def test_calculate_performance_bonus_valid(base_salary, rating):
    bonus = business_logic.calculate_performance_bonus(base_salary, rating)
    # Check the expected sign
    if rating == "Poor":
        assert bonus <= 0
    else:
        assert bonus >= 0


@given(
    base_salary=st.floats(min_value=1000, max_value=20000),
    rating=st.text().filter(lambda r: r not in ["Excellent", "Satisfactory", "Poor", "No rating"])
)
def test_calculate_performance_bonus_invalid_raises(base_salary, rating):
    with pytest.raises(ValueError):
        business_logic.calculate_performance_bonus(base_salary, rating)


# --- Test: calculate_final_salary() is always non-negative ---
@given(
    base_salary=st.floats(min_value=1000, max_value=50000),
    years_of_service=st.integers(min_value=0, max_value=40),
    rating=st.sampled_from(["Excellent", "Satisfactory", "Poor", "No rating"]),
    late_days=st.integers(min_value=0, max_value=365)
)
def test_calculate_final_salary_non_negative(base_salary, years_of_service, rating, late_days):
    salary = business_logic.calculate_final_salary(base_salary, years_of_service, rating, late_days)
    assert salary >= 0, f"Final salary became negative: {salary}"


# --- Test: approve_leave() logic ---
class DummyEmployee:
    def __init__(self, remaining_leave):
        self.remaining_leave = remaining_leave


@given(
    remaining_leave=st.integers(min_value=0, max_value=30),
    requested_days=st.integers(min_value=0, max_value=40)
)
def test_approve_leave_does_not_overdraw(remaining_leave, requested_days):
    emp = DummyEmployee(remaining_leave)
    approved = business_logic.approve_leave(emp, requested_days)
    assert emp.remaining_leave >= 0, "Leave balance became negative"
    if approved:
        assert requested_days <= remaining_leave
    else:
        assert emp.remaining_leave == remaining_leave


# --- Test: record_performance() penalty consistency ---
@given(
    rating=st.integers(min_value=-2, max_value=5),
    late_days=st.integers(min_value=0, max_value=100)
)
def test_record_performance_penalty_and_text(rating, late_days):
    class Dummy:
        def __init__(self):
            self.name = "John"
            self.performance_rating = None
            self.late_days = 0
            self.penalties = 0

    emp = Dummy()
    business_logic.record_performance(emp, rating, late_days)

    assert emp.penalties == late_days * 5
    assert emp.late_days == late_days
    assert emp.performance_rating in ["Poor", "Satisfactory", "Excellent", "No rating"]
