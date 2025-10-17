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


