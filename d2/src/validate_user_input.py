from datetime import datetime

'''
Author: Charlotte Pierce, Lim Sweet Ann

Lim Sweet Ann extended some code from Dr Charlotte and added 
additional validation for date time.

'''

def is_int(val):
    """Return True if value is an integer, otherwise False."""
    try:
        int(val)
        return True
    except ValueError:
        return False


def is_float(val):
    """Return True if value is a float, otherwise False."""
    try:
        float(val)
        return True
    except ValueError:
        return False


def read_string(prompt):
    """Read a non-empty string from the user."""
    line = input(prompt).strip()
    while len(line) < 1:
        print("Please enter a valid input.")
        line = input(prompt).strip()
    return line


def read_integer(prompt):
    """Read a valid integer from the user."""
    line = read_string(prompt)
    while not is_int(line):
        print("Please enter a whole number.")
        line = read_string(prompt)
    return int(line)


def read_float(prompt):
    """Read a valid float from the user."""
    line = read_string(prompt)
    while not is_float(line):
        print("Please enter a decimal number.")
        line = read_string(prompt)
    return float(line)


def read_integer_range(prompt, min_val, max_val):
    """Read an integer within a given range."""
    num = read_integer(prompt)
    while num < min_val or num > max_val:
        print(f"Please enter a value between {min_val} and {max_val}")
        num = read_integer(prompt)
    return num


def read_float_range(prompt, min_val, max_val):
    """Read a float within a given range."""
    num = read_float(prompt)
    while num < min_val or num > max_val:
        print(f"Please enter a value between {min_val} and {max_val}")
        num = read_float(prompt)
    return num


def read_bool(prompt):
    """Read a boolean ('y' or 'n') from the user."""
    line = read_string(prompt).lower()
    while line not in ('y', 'n'):
        print("Please enter 'y' or 'n'")
        line = read_string(prompt).lower()
    return line


def read_contact_num(prompt):
    """Read a valid contact number with at least 10 digits."""
    line = read_string(prompt)
    while not (line.isdigit() and len(line) >= 10):
        print("Please enter a valid contact number with at least 10 digits.")
        line = read_string(prompt)
    return line


def read_date(prompt):
    """
    Read and validate a date in 'YYYY-MM-DD' format.
    Ensures input is not in the future.
    """
    while True:
        date_str = input(prompt).strip()
        try:
            hire_date = datetime.strptime(date_str, "%Y-%m-%d")
            if hire_date > datetime.now():
                print("❌ Date cannot be in the future. Please enter a valid past date.")
                continue
            return date_str
        except ValueError:
            print("❌ Invalid date format! Please use YYYY-MM-DD (e.g., 2020-05-15).")
