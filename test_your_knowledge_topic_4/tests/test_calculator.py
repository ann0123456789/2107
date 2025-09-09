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


    # Add method
    def test_add_single_number(self):
        self.calc.add(5)
        self.assertEqual(5, self.calc.get_answer())

    def test_add_zero(self):
        self.calc.add(0)
        self.assertEqual(0, self.calc.get_answer())

    def test_add_negative(self):
        self.calc.add(-5)
        self.assertEqual(-5, self.calc.get_answer())


    # Subtract method
    def test_subtract_single_number(self):
        self.calc.subtract(3)
        self.assertEqual(-3, self.calc.get_answer())

    def test_subtract_zero(self):
        self.calc.subtract(0)
        self.assertEqual(0, self.calc.get_answer())

    def test_subtract_negative(self):
        self.calc.subtract(-4)
        self.assertEqual(4, self.calc.get_answer())


    # Multiply method
    def test_multiply_single_number(self):
        self.calc.multiply(3)
        self.assertEqual(0, self.calc.get_answer())
    
    def test_multiply_by_zero(self):
        self.calc.multiply(0)
        self.assertEqual(0, self.calc.get_answer())

    def test_multiply_negative(self):
        self.calc.multiply(-2)
        self.assertEqual(0, self.calc.get_answer())


    # Power method
    def test_power_single_number(self):
        self.calc.power(3)
        self.assertEqual(0, self.calc.get_answer())
    
    def test_power_zero_exponent(self):
        self.calc.power(0)
        self.assertEqual(1, self.calc.get_answer())


    # Reset method
    def test_reset_single(self):
        self.calc.add(10).reset()
        self.assertEqual(0, self.calc.get_answer())

    def test_reset_after_operations(self):
        self.calc.add(10).subtract(3).multiply(2)  
        self.calc.reset()
        self.assertEqual(0, self.calc.get_answer())


    # tests for method chaining using different operations
    def test_add_multiple_times_chaining(self):
        self.calc.add(2).add(3).add(5)
        self.assertEqual(10, self.calc.get_answer())

    def test_subtract_multiple_times_chaining(self):
        self.calc.subtract(2).subtract(3).subtract(5)
        self.assertEqual(-10, self.calc.get_answer())

    def test_multiply_multiple_times_chaining(self):
        self.calc.add(2).multiply(3).multiply(4)
        self.assertEqual(24, self.calc.get_answer())

    def test_combined_operations_chaining(self):
        self.calc.add(3).power(2).add(1)
        self.assertEqual(10, self.calc.get_answer())

    def test_reset_supports_chaining(self):
        self.calc.add(5).reset().add(2)
        self.assertEqual(2, self.calc.get_answer())
    
    def test_power_negative_exponent(self):
        self.calc.add(2).power(-1)
        self.assertEqual(0.5, self.calc.get_answer())

    def test_chaining_multiply_by_zero(self):
        self.calc.add(5).multiply(0).add(3)
        self.assertEqual(3, self.calc.get_answer())

    def test_chaining_with_negative_numbers(self):
        self.calc.add(10).subtract(15).multiply(-2)
        self.assertEqual(10, self.calc.get_answer())
    
    def test_chaining_combined_with_negative_exponent(self):
        self.calc.add(4).subtract(2).power(-1).multiply(10)
        self.assertEqual(5, self.calc.get_answer())
    
    def test_chaining_with_reset_in_middle(self):
        self.calc.add(7).multiply(3).reset().add(5).subtract(2)
        self.assertEqual(3, self.calc.get_answer())
