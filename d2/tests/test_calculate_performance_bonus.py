import unittest
import src.business_logic as logic


class TestPerformanceBonus(unittest.TestCase):
    
    def test_performance_TC27(self):
        """Performance = Excellent → Bonus = 10%"""
        self.assertEqual(
            logic.calculate_performance_bonus(1000, "Excellent"),
            100,
            "ERROR: Expected 10% bonus (100) for 'Excellent' performance, but got a different value."
        )
        
    def test_performance_TC28(self):
        """Performance = Satisfactory → Bonus = 5%"""
        self.assertEqual(
            logic.calculate_performance_bonus(1000, "Satisfactory"),
            50,
            "ERROR: Expected 5% bonus (50) for 'Satisfactory' performance, but got a different value."
        )
        
    def test_performance_TC29(self):
        """Performance = Poor → Bonus = -1%"""
        self.assertEqual(
            logic.calculate_performance_bonus(1000, "Poor"),
            -10,
            "ERROR: Expected -1% penalty (-10) for 'Poor' performance, but got a different value."
        )

    # ===== Statement + Branch coverage tests =====
    def test_excellent_rating(self):
        """Rating = Excellent → 10% bonus"""
        result = logic.calculate_performance_bonus(1000, "Excellent")
        self.assertEqual(
            result,
            100.0,
            "ERROR: 'Excellent' rating should return 10% of base pay (100.0)."
        )

    def test_satisfactory_rating(self):
        """Rating = Satisfactory → 5% bonus"""
        result = logic.calculate_performance_bonus(1000, "Satisfactory")
        self.assertEqual(
            result,
            50.0,
            "ERROR: 'Satisfactory' rating should return 5% of base pay (50.0)."
        )

    def test_poor_rating(self):
        """Rating = Poor → -1% penalty"""
        result = logic.calculate_performance_bonus(1000, "Poor")
        self.assertEqual(
            result,
            -10.0,
            "ERROR: 'Poor' rating should apply a -1% penalty (-10.0)."
        )

    def test_no_rating(self):
        """Rating = No rating → 0% bonus"""
        result = logic.calculate_performance_bonus(1000, "No rating")
        self.assertEqual(
            result,
            0.0,
            "ERROR: 'No rating' should return 0 bonus (0.0)."
        )

    def test_invalid_rating(self):
        """Invalid rating should raise ValueError"""
        with self.assertRaises(ValueError, msg="ERROR: Invalid rating should raise ValueError, but it did not."):
            logic.calculate_performance_bonus(1000, "Unknown")


