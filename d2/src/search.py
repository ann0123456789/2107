def find_employee_by_name(name, employees):
    for e in employees:
        if e.name.lower() == name.lower():
            return e
    return None


def find_employee_by_role(role, employees):
    """Return list of employees with a given role."""
    return [e for e in employees if role.lower() in e.role.lower()]
