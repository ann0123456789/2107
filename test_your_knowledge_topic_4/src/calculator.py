# Student name: Lim Sweet Ann
# Student ID: 34599576

"""
A simple calculator class that maintains an internal answer and supports
method chaining for basic arithmetic operations including addition, 
subtraction, multiplication and exponentiation.
"""
class Calculator(object):
    def __init__(self):
        """
        Initializes the calculator with an internal answer set to 0.
        """
        self.answer = 0

    def get_answer(self):
        """
        Retrieves the current value of the calculator's internal answer.

        Returns:
            int or float: The current value of the calculator's internal answer.
        """
        return self.answer
    
    def reset(self):
        """
        Resets the calculator's internal answer to 0.

        Returns:
            Calculator: The calculator instance itself to allow method chaining.
        """
        self.answer = 0
        return self

    def add(self, num):
        """
        Adds a number to the calculator's internal answer.

        Args:
            num (int or float): The number to be added to the internal answer.

        Returns:
            Calculator: The calculator instance itself to allow method chaining.
        """
        self.answer += num
        return self

    def subtract(self, num):
        """
        Subtracts a number from the calculator's internal answer.

        Args:
            num (int or float): The number to be subtracted from the internal answer.

        Returns:
            Calculator: The calculator instance itself to allow method chaining.
        """
        self.answer -= num
        return self

    def multiply(self, num):
        """
        Multiplies the calculator's internal answer by a number.

        Args:
            num (int or float): The number to multiply the internal answer by.
        
        Returns:
            Calculator: The calculator instance itself to allow method chaining.
        """
        self.answer *= num
        return self
    
    def power(self, num):
        """
        Raises the calculator's internal answer to the power of a number.

        Args:
            num (int or float): The exponent to raise the internal answer to.
        
        Returns:
            Calculator: The calculator instance itself to allow method chaining.
        """
        self.answer **= num
        return self

