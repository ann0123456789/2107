# Student name: Lim Sweet Ann
# Student ID: 34599576

import unittest

from src.calculator import Calculator

"""
Test suite for the Calculator class.
Includes tests for addition, subtraction, multiplication, exponentiation,
reset functionality and method chaining support.
"""
class TestCalculator(unittest.TestCase):
    def setUp(self):
        """
        Sets up a new Calculator instance before each test.
        """
        self.calc = Calculator()

    def test_initial_answer(self):
        """
        Test that the initial answer is 0.
        """
        self.assertEqual(0, self.calc.get_answer())

    # tests for reset method
    def test_reset_after_operations(self):
        """
        Test reset after performing multiple operations.
        """
        self.calc.add(10).subtract(3).multiply(2)  
        self.assertEqual(14, self.calc.get_answer())
        self.calc.reset()
        self.assertEqual(0, self.calc.get_answer())

    def test_reset_supports_chaining(self):
        """
        Test that reset supports method chaining.
        """
        self.calc.add(5).reset().add(2)
        self.assertEqual(2, self.calc.get_answer()) 


    # tests for add method
    def test_add_single_positive_number(self):
        self.calc.add(5)
        self.assertEqual(5, self.calc.get_answer())  

    def test_add_multiple_times(self):
        self.calc.add(2).add(3).add(5)
        self.assertEqual(10, self.calc.get_answer())  

    def test_add_negative_number(self):
        self.calc.add(10).add(-3)
        self.assertEqual(7, self.calc.get_answer())

    def test_add_zero(self):
        self.calc.add(8).add(0)
        self.assertEqual(8, self.calc.get_answer())

    def test_add_supports_chaining(self):
        """
        Test that add supports method chaining.
        """
        result = self.calc.add(1).add(2).add(3)
        self.assertIsInstance(result, Calculator)
        self.assertEqual(6, self.calc.get_answer())

    # tests for subtract method
    def test_subtract_single_positive_number(self):
        self.calc.subtract(5)
        self.assertEqual(-5, self.calc.get_answer())

    def test_subtract_multiple_times(self):
        self.calc.subtract(2).subtract(3).subtract(5)
        self.assertEqual(-10, self.calc.get_answer())

    def test_subtract_negative_number(self):
        self.calc.subtract(-4)   
        self.assertEqual(4, self.calc.get_answer())

    def test_subtract_zero(self):
        self.calc.subtract(0)
        self.assertEqual(0, self.calc.get_answer())

    def test_subtract_after_add(self):
        self.calc.add(10).subtract(3)
        self.assertEqual(7, self.calc.get_answer())

    def test_subtract_supports_chaining(self):
        """
        Test that subtract supports method chaining.
        """
        result = self.calc.subtract(1).subtract(2)
        self.assertIsInstance(result, Calculator)
        self.assertEqual(-3, self.calc.get_answer())
    

    # tests for multiply method
    def test_multiply_by_positive_number(self):
        self.calc.add(5).multiply(3)
        self.assertEqual(15, self.calc.get_answer())

    def test_multiply_by_negative_number(self):
        self.calc.add(4).multiply(-2)
        self.assertEqual(-8, self.calc.get_answer())

    def test_multiply_by_zero(self):
        self.calc.add(10).multiply(0)
        self.assertEqual(0, self.calc.get_answer())

    def test_multiply_with_zero_initial(self):
        self.calc.multiply(5)  
        self.assertEqual(0, self.calc.get_answer())

    def test_multiply_by_one(self):
        self.calc.add(7).multiply(1)
        self.assertEqual(7, self.calc.get_answer())

    def test_multiply_multiple_times(self):
        self.calc.add(2).multiply(3).multiply(4)
        self.assertEqual(24, self.calc.get_answer())

    def test_multiply_supports_chaining(self):
        """
        Test that multiply supports method chaining.
        """
        result = self.calc.add(2).multiply(3)
        self.assertIsInstance(result, Calculator)
        self.assertEqual(6, self.calc.get_answer())


    # tests for power method
    def test_power_with_positive_exponent(self):
        self.calc.add(2).power(3)  
        self.assertEqual(8, self.calc.get_answer())

    def test_power_with_zero_exponent(self):
        self.calc.add(5).power(0)  
        self.assertEqual(1, self.calc.get_answer())

    def test_power_with_one_exponent(self):
        self.calc.add(7).power(1)  
        self.assertEqual(7, self.calc.get_answer())

    def test_power_zero_base_positive_exponent(self):
        self.calc.power(5)  
        self.assertEqual(0, self.calc.get_answer())

    def test_power_zero_base_zero_exponent(self):
        self.calc.power(0)  
        self.assertEqual(1, self.calc.get_answer())

    def test_power_with_negative_exponent(self):
        self.calc.add(2).power(-1)  
        self.assertEqual(0.5, self.calc.get_answer())

    def test_power_supports_chaining(self):
        """
        Test that power supports method chaining.
        """
        result = self.calc.add(3).power(2).add(1)  
        self.assertIsInstance(result, Calculator)
        self.assertEqual(10, self.calc.get_answer())
