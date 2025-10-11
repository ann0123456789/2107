import unittest
import src.business_logic as logic

class TestEmployeeRegistration(unittest.TestCase): 
    
    def test_age_10_TC01(self):
        """Test employees registration with age 10"""
        self.assertEqual(logic.can_employ(10), False, "Age 10 should be rejected for employment")
        
    def test_age_17_TC02(self):
        """Test employees registration with age 17"""
        self.assertEqual(logic.can_employ(17), False, "Age 17 should be rejected for employment")
        
    def test_age_18_TC03(self):
        """Test employees registration with age 18"""
        self.assertEqual(logic.can_employ(18), True, "Age 18 should be accepted for employment")
        
    def test_age_19_TC04(self):
        """Test employees registration with age 19"""
        self.assertEqual(logic.can_employ(19), True, "Age 19 should be accepted for employment")
        
    def test_age_50_TC05(self):
        """Test employees registration with age 50"""
        self.assertEqual(logic.can_employ(50), True, "Age 50 should be accepted for employment")