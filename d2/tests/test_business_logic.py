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


