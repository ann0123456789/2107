import unittest
import src.business_logic as logic

class TestFinalSalary(unittest.TestCase):

    def test_medium_service_excellent_one_late_day(self):
        """TC1: Medium service, Excellent performance, 1 late day"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(500, 3, "Excellent", 1), 
            595.00, places=2,
            msg="TC1 failed: Medium service, Excellent performance, 1 late day"
        )

    def test_high_service_satisfactory_many_late_days(self):
        """TC2: High service, Satisfactory performance, 7 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(500, 5, "Satisfactory", 7), 
            565.00, places=2,
            msg="TC2 failed: High service, Satisfactory performance, many late days"
        )

    def test_very_high_service_poor_many_late_days(self):
        """TC3: Very high service, Poor performance, 7 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(1000, 10, "Poor", 7), 
            1143.00, places=2,
            msg="TC3 failed: Very high service, Poor performance, many late days"
        )

    def test_very_high_service_satisfactory_no_late_days(self):
        """TC4: Very high service, Satisfactory performance, 0 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(2000, 10, "Satisfactory", 0), 
            2600.00, places=2,
            msg="TC4 failed: Very high service, Satisfactory performance, 0 late days"
        )

    def test_new_employee_poor_one_late_day(self):
        """TC5: New employee, Poor performance, 1 late day"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(2000, 0, "Poor", 1), 
            1979.00, places=2,
            msg="TC5 failed: New employee, Poor performance, 1 late day"
        )

    def test_new_employee_excellent_no_late_days(self):
        """TC6: New employee, Excellent performance, 0 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(1000, 0, "Excellent", 0), 
            1100.00, places=2,
            msg="TC6 failed: New employee, Excellent performance, 0 late days"
        )

    def test_medium_service_satisfactory_many_late_days(self):
        """TC7: Medium service, Satisfactory performance, 7 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(1000, 3, "Satisfactory", 7), 
            1098.00, places=2,
            msg="TC7 failed: Medium service, Satisfactory performance, many late days"
        )

    def test_low_service_excellent_many_late_days(self):
        """TC8: Low service, Excellent performance, 7 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(2000, 1, "Excellent", 7), 
            2253.00, places=2,
            msg="TC8 failed: Low service, Excellent performance, many late days"
        )

    def test_low_service_satisfactory_one_late_day(self):
        """TC9: Low service, Satisfactory performance, 1 late day"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(1000, 1, "Satisfactory", 1), 
            1049.00, places=2,
            msg="TC9 failed: Low service, Satisfactory performance, 1 late day"
        )

    def test_medium_service_poor_no_late_days(self):
        """TC10: Medium service, Poor performance, 0 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(2000, 3, "Poor", 0), 
            2380.00, places=2,
            msg="TC10 failed: Medium service, Poor performance, 0 late days"
        )

    def test_high_service_excellent_one_late_day(self):
        """TC11: High service, Excellent performance, 1 late day"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(2000, 5, "Excellent", 1), 
            2500.00, places=2,
            msg="TC11 failed: High service, Excellent performance, 1 late day"
        )

    def test_very_high_service_excellent_one_late_day(self):
        """TC12: Very high service, Excellent performance, 1 late day"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(500, 10, "Excellent", 1), 
            595.00, places=2,
            msg="TC12 failed: Very high service, Excellent performance, 1 late day"
        )

    def test_low_service_poor_no_late_days(self):
        """TC13: Low service, Poor performance, 0 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(500, 1, "Poor", 0), 
            522.50, places=2,
            msg="TC13 failed: Low service, Poor performance, 0 late days"
        )

    def test_high_service_poor_no_late_days(self):
        """TC14: High service, Poor performance, 0 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(1000, 5, "Poor", 0), 
            1140.00, places=2,
            msg="TC14 failed: High service, Poor performance, 0 late days"
        )

    def test_new_employee_satisfactory_many_late_days(self):
        """TC15: New employee, Satisfactory performance, 7 late days"""
        self.assertAlmostEqual(
            logic.calculate_final_salary(500, 0, "Satisfactory", 7), 
            525.00, places=2,
            msg="TC15 failed: New employee, Satisfactory performance, many late days"
        )
