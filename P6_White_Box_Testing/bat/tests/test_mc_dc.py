import unittest

from src.business_logic import can_borrow_carpentry_tool

'''
Can_borrow_carpentry_tool method (line 126)
Let A = fees_owed > 0, B = patron_age <= 18, C = patron_age >= 90

Possible tests:
1. A=F, B=F, C=F, Outcome=F
2. A=T, B=F, C=F, Outcome=T
3. A=F, B=T, C=F, Outcome=T
4. A=F, B=F, C=T, Outcome=T
5. A=T, B=T, C=F, Outcome=T
6. A=T, B=F, C=T, Outcome=T
7. A=F, B=T, C=T, Outcome=T
8. A=T, B=T, C=T, Outcome=T

Independence pairs:
A: {1,2}
B: {1,3}
C: {1,4}

Possible optimal sets of tests using MC/DC: (n+1 = 4 tests)
- 1, 2, 3, 4

Set chosen: 
- 1, 2, 3, 4
'''
