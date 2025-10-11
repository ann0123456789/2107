import unittest
import src.business_logic as logic

class TestLoyaltyBonus(unittest.TestCase):
    
    def test_loyalty_bonus_TC11(self):
        """Year of service: 0 → Bonus = 0%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 0), 0)
        
    def test_loyalty_bonus_TC12(self):
        """Year of service: 1 → Bonus = 5%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 1), 50)
        
    def test_loyalty_bonus_TC13(self):
        """Year of service: 2 → Bonus = 5%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 2), 50)
        
    def test_loyalty_bonus_TC14(self):
        """Year of service: 3 → Bonus = 10%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 3), 100)
        
    def test_loyalty_bonus_TC15(self):
        """Year of service: 4 → Bonus = 10%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 4), 100)
        
    def test_loyalty_bonus_TC16(self):
        """Year of service: 5 → Bonus = 15%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 5), 150)
        
    def test_loyalty_bonus_TC17(self):
        """Year of service: 6 → Bonus = 15%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 6), 150)
        
    def test_loyalty_bonus_TC18(self):
        """Year of service: 9 → Bonus = 15%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 9), 150)
        
    def test_loyalty_bonus_TC19(self):
        """Year of service: 10 → Bonus = 15%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 10), 150)
        
    def test_loyalty_bonus_TC20(self):
        """Year of service: 11 → Bonus = 20%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 11), 200)
        
    def test_loyalty_bonus_TC21(self):
        """Year of service: 30 → Bonus = 20%"""
        self.assertEqual(logic.calculate_loyalty_bonus(1000, 30), 200)
        