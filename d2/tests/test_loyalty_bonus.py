import unittest
import src.business_logic as logic

class TestLoyaltyBonus(unittest.TestCase):
    
    def test_loyalty_bonus_TC11(self):
        """Year of service: 0 → Bonus = 0%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 0), 0, 
                         "Year 0 should have 0% loyalty bonus")
        
    def test_loyalty_bonus_TC12(self):
        """Year of service: 1 → Bonus = 5%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 1), 50, 
                         "Year 1 should have 5% loyalty bonus")
        
    def test_loyalty_bonus_TC13(self):
        """Year of service: 2 → Bonus = 5%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 2), 50, 
                         "Year 2 should have 5% loyalty bonus")
        
    def test_loyalty_bonus_TC14(self):
        """Year of service: 3 → Bonus = 10%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 3), 100, 
                         "Year 3 should have 10% loyalty bonus")
        
    def test_loyalty_bonus_TC15(self):
        """Year of service: 4 → Bonus = 10%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 4), 100, 
                         "Year 4 should have 10% loyalty bonus")
        
    def test_loyalty_bonus_TC16(self):
        """Year of service: 5 → Bonus = 15%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 5), 150, 
                         "Year 5 should have 15% loyalty bonus")
        
    def test_loyalty_bonus_TC17(self):
        """Year of service: 6 → Bonus = 15%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 6), 150, 
                         "Year 6 should have 15% loyalty bonus")
        
    def test_loyalty_bonus_TC18(self):
        """Year of service: 9 → Bonus = 15%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 9), 150, 
                         "Year 9 should have 15% loyalty bonus")
        
    def test_loyalty_bonus_TC19(self):
        """Year of service: 10 → Bonus = 15%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 10), 150, 
                         "Year 10 should have 15% loyalty bonus")
        
    def test_loyalty_bonus_TC20(self):
        """Year of service: 11 → Bonus = 20%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 11), 200, 
                         "Year 11 should have 20% loyalty bonus")
        
    def test_loyalty_bonus_TC21(self):
        """Year of service: 30 → Bonus = 20%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 30), 200, 
                         "Year 30 should have 20% loyalty bonus")
