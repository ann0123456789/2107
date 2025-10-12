import unittest
import src.business_logic as logic
from src.employee import Employee

class TestAnnualLeave(unittest.TestCase):
    def setUp(self):
        """Create a sample employee object for testing."""
        self.emp = Employee("Test User", 30, "0123456789", "Developer", 5000, "2020-05-01")
        self.emp2 = Employee("Test User2", 20, "0123456789", "Developer", 5000, "2020-05-01")
    
    def test_leave_TC22(self):
        """Request = 10 days, Remaining = 20 → Approved"""
        self.assertEqual(logic.approve_leave(self.emp2, 10), True, "10 days leave with 20 remaining should be approved")
        
    def test_leave_TC23(self):
        """Request = 30 days, Remaining = 30 → Approved"""
        self.assertEqual(logic.approve_leave(self.emp, 30), True, "30 days leave with 30 remaining should be approved")
        
    def test_leave_TC24(self):
        """Request = 31 days, Remaining = 30 → Rejected"""
        self.assertEqual(logic.approve_leave(self.emp, 31), False, "31 days leave with 30 remaining should be rejected")
        
    def test_leave_TC25(self):
        """Request = 32 days, Remaining = 30 → Rejected"""
        self.assertEqual(logic.approve_leave(self.emp, 32), False, "32 days leave with 30 remaining should be rejected")
        
    def test_leave_TC26(self):
        """Request = 50 days, Remaining = 30 → Rejected"""
        self.assertEqual(logic.approve_leave(self.emp, 50), False, "50 days leave with 30 remaining should be rejected")
        
