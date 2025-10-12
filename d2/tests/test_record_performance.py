import unittest
from src import business_logic as logic

class DummyEmployee:
    """A minimal dummy class to simulate Employee object."""
    def __init__(self, name):
        self.name = name
        self.performance_rating = None
        self.late_days = None
        self.penalties = None


class TestRecordPerformance(unittest.TestCase):

    def test_rating_poor(self):
        """rating = 0 → Poor"""
        emp = DummyEmployee("Alice")
        logic.record_performance(emp, 0, 3)
        self.assertEqual(emp.performance_rating, "Poor")
        self.assertEqual(emp.late_days, 3)
        self.assertEqual(emp.penalties, 15)

    def test_rating_satisfactory(self):
        """rating = 1 → Satisfactory"""
        emp = DummyEmployee("Bob")
        logic.record_performance(emp, 1, 2)
        self.assertEqual(emp.performance_rating, "Satisfactory")
        self.assertEqual(emp.late_days, 2)
        self.assertEqual(emp.penalties, 10)

    def test_rating_excellent(self):
        """rating = 2 → Excellent"""
        emp = DummyEmployee("Charlie")
        logic.record_performance(emp, 2, 1)
        self.assertEqual(emp.performance_rating, "Excellent")
        self.assertEqual(emp.late_days, 1)
        self.assertEqual(emp.penalties, 5)

    def test_rating_invalid(self):
        """rating = invalid → No rating"""
        emp = DummyEmployee("Diana")
        logic.record_performance(emp, 5, 0)
        self.assertEqual(emp.performance_rating, "No rating")
        self.assertEqual(emp.late_days, 0)
        self.assertEqual(emp.penalties, 0)
