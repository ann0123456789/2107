import unittest

from src.business_logic import can_borrow_carpentry_tool

'''
Can_borrow_carpentry_tool method (line 126)
Let A = fees_owed > 0, B = patron_age <= 18, C = patron_age >= 90

Possible tests:
1. A=F, B=F, C=F, Outcome=T
2. A=T, B=F, C=F, Outcome=F
3. A=F, B=T, C=F, Outcome=F
4. A=F, B=F, C=T, Outcome=F
5. A=T, B=T, C=F, Outcome=F
6. A=T, B=F, C=T, Outcome=F

Independence pairs:
A: {1,2}
B: {1,3}
C: {1,4}

Possible optimal sets of tests using MC/DC: (n+1 = 4 tests)
- 1, 2, 3, 4

Set chosen: 
- 1, 2, 3, 4
'''

class TestCanBorrowCarpentryTool(unittest.TestCase):
    # 1: A=F, B=F, C=F, Outcome=T
    def test_allowed_when_no_fees_and_age_valid(self):
        self.assertTrue(can_borrow_carpentry_tool(30, 10, 0, True), 
                        "Failed Test 1: Expected borrow allowed when no fees and age is between 19–89")

    # 2: A=T, B=F, C=F, Outcome=F
    def test_denied_when_fees_owed_even_if_age_valid(self):
        self.assertFalse(can_borrow_carpentry_tool(30, 10, 10, True), 
                         "Failed Test 2: Expected borrow denied when fees owed even if age is valid")

    # 3: A=F, B=T, C=F, Outcome=F
    def test_denied_when_underage_even_if_no_fees(self):
        self.assertFalse(can_borrow_carpentry_tool(17, 10, 0, True), 
                         "Failed Test 3: Expected borrow denied when under 18 even if no fees")

    # 4: A=F, B=F, C=T, Outcome=F
    def test_denied_when_age_90_or_above_even_if_no_fees(self):
        self.assertFalse(can_borrow_carpentry_tool(91, 10, 0, True), 
                         "Failed Test 4: Expected borrow denied when age ≥ 90 even if no fees")