class Discount(object):
    """
    Calculate the fee discount for a patron based on their age according to AAL rules.

    Parameters:
    - age (int): Age of the patron in years.

    Returns:
    - int: Discount percentage (0, 10, 15, or 100) applicable for the patron.
    """
    def calculate_discount(self, age):
        return 0