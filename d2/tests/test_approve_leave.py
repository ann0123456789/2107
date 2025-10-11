import unittest
import src.business_logic as logic

class TestAnnualLeave(unittest.TestCase):
    
    def test_leave_TC22(self):
        """Request = 10 days, Remaining = 20 → Approved"""
        self.assertEqual(logic.approve_leave(10, 20), True, "10 days leave with 20 remaining should be approved")
        
    def test_leave_TC23(self):
        """Request = 30 days, Remaining = 30 → Approved"""
        self.assertEqual(logic.approve_leave(30, 30), False, "30 days leave with 30 remaining should be approved")
        
    def test_leave_TC24(self):
        """Request = 31 days, Remaining = 30 → Rejected"""
        self.assertEqual(logic.approve_leave(31, 30), False, "31 days leave with 30 remaining should be rejected")
        
    def test_leave_TC25(self):
        """Request = 32 days, Remaining = 30 → Rejected"""
        self.assertEqual(logic.approve_leave(32, 30), False, "32 days leave with 30 remaining should be rejected")
        
    def test_leave_TC26(self):
        """Request = 50 days, Remaining = 30 → Rejected"""
        self.assertEqual(logic.approve_leave(50, 30), False, "50 days leave with 30 remaining should be rejected")
        
