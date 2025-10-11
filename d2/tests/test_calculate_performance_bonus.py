import unittest
import src.business_logic as logic

class TestPerformanceBonus(unittest.TestCase):
    
    def test_performance_TC27(self):
        """Performance = Excellent → Bonus = 10%"""
        self.assertEqual(logic.calculate_performance_bonus(1000, "Excellent"), 100,
                         "Excellent performance should give 10% bonus")
        
    def test_performance_TC28(self):
        """Performance = Satisfactory → Bonus = 5%"""
        self.assertEqual(logic.calculate_performance_bonus(1000, "Satisfactory"), 50,
                         "Satisfactory performance should give 5% bonus")
        
    def test_performance_TC29(self):
        """Performance = Poor → Bonus = -1%"""
        self.assertEqual(logic.calculate_performance_bonus(1000, "Poor"), -10,
                         "Poor performance should give -1% penalty")
        
