'''
Author: Lim Sweet Ann
'''

def find_employee_by_name(name, employees):
    """
    Search for an employee by name (case-insensitive).

    Args:
        name (str): The name of the employee to search for.
        employees (list): List of Employee objects.

    Returns:
        Employee or None: Returns the first Employee object that matches the name,
        or None if no match is found.
    """
    for e in employees:
        if e.name.lower() == name.lower():
            return e
    return None


def find_employee_by_role(role, employees):
    """
    Search for employees by role (case-insensitive, partial match).

    Args:
        role (str): The role or part of the role to search for.
        employees (list): List of Employee objects.

    Returns:
        list: List of Employee objects whose role contains the search string.
              Returns an empty list if no matches are found.
    """
    return [e for e in employees if role.lower() in e.role.lower()]

