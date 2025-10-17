"""
Author: Lim Sweet Ann

Main entry point for EPPS with Role-Based Access Control
"""

from src.data_mgmt import DataManager
from src.payroll_ui import PayrollUI


def role_selection():
    """
    Display the role selection menu and return the chosen role.
    """
    print("""
    =============================================
     Welcome to Employee Payroll & Performance System
    =============================================
    Select your role:
    1. Employer
    2. Employee
    3. Exit Program
    """)

    while True:
        try:
            choice = int(input("Enter your choice (1-3): "))
            if choice in (1, 2, 3):
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
        except ValueError:
            print("Please enter a valid number (1-3).")

    if choice == 1:
        return "Employer"
    elif choice == 2:
        return "Employee"
    else:
        return "Exit"


def run_role_session(role, data_manager):
    """
    Run the EPPS system for a given role.
    When user quits, control returns to the role selection menu.
    """
    print(f"\nLogged in as: {role}\n")

    ui = PayrollUI(data_manager, role)

    while True:
        ui.run_current_screen()
        if ui.get_current_screen() == "QUIT":
            print("\n✅ Successfully logged out.\n")
            break


def main():
    """
    EPPS main control loop — returns to role selection after each session.
    Uses one shared DataManager instance for all roles.
    """
    data_manager = DataManager()  # shared data manager

    while True:
        role = role_selection()
        if role == "Exit":
            print("\nThank you for using EPPS. Goodbye!")
            break

        run_role_session(role, data_manager)


if __name__ == "__main__":
    main()
