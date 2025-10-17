'''
Author: Lim Sweet Ann

Employee Payroll and Performance System (EPPS) with Role-Based Access Control
'''

import src.user_input as user_input
import src.data_mgmt as data_mgmt
import src.business_logic as logic
import src.search as search
from src.employee import Employee


class PayrollUI():
    '''
    Manages EPPS UI screens and role-based access.
    '''

    def __init__(self, data_manager, role):
        '''
        Create a new instance of the UI with access control.

        Args:
            data_manager (DataManager): Data manager with employee and payroll data loaded.
            role (str): Either "Employer" or "Employee".
        '''
        self._current_screen = self._main_menu
        self._data_manager = data_manager
        self._role = role  # ✅ Added role tracking

    def get_current_screen(self):
        '''
        Retrieve the current menu screen name.
        '''
        match self._current_screen:
            case self._main_menu:
                return "MAIN MENU"
            case self._register_employee:
                return "REGISTER EMPLOYEE"
            case self._record_performance:
                return "RECORD PERFORMANCE"
            case self._calculate_salary:
                return "CALCULATE SALARY"
            case self._manage_annual_leave:
                return "MANAGE ANNUAL LEAVE"
            case self._search_employee:
                return "SEARCH EMPLOYEE"
            case self._quit:
                return "QUIT"

    def run_current_screen(self):
        '''
        Run the current menu screen. If necessary, transition to a new one.
        '''
        self._current_screen = self._current_screen()

    # ================= MAIN MENU =================

    def _main_menu(self):
        '''
        Main menu (different for Employer vs Employee).
        '''
        print("\n--------------------------------------------")
        print("| EPPS: Employee Payroll & Performance System |")
        print("--------------------------------------------")
        print(f"Logged in as: {self._role}")
        print("--------------------------------------------")

        # ✅ Employer menu (full access)
        if self._role == "Employer":
            print("""
            1. Register Employee
            2. Record Performance
            3. Calculate Salary
            4. Manage Annual Leave
            5. Search Employee
            6. Quit
            """)
            choice = user_input.read_integer_range("Enter your choice: ", 1, 6)

            match choice:
                case 1:
                    return self._register_employee
                case 2:
                    return self._record_performance
                case 3:
                    return self._calculate_salary
                case 4:
                    return self._manage_annual_leave
                case 5:
                    return self._search_employee
                case 6:
                    return self._quit

        # ✅ Employee menu (limited access)
        else:
            print("""
            1. Calculate Salary
            2. Manage Annual Leave
            3. Quit
            """)
            choice = user_input.read_integer_range("Enter your choice: ", 1, 3)

            match choice:
                case 1:
                    return self._calculate_salary
                case 2:
                    return self._manage_annual_leave
                case 3:
                    return self._quit

        return self._main_menu

    # ================= REGISTER EMPLOYEE =================

    def _register_employee(self):
        print("\n--- Register Employee ---\n")

        name = user_input.read_string("Employee name: ")
        age = user_input.read_integer_range("Employee age: ", 0, 100)

        if age < 18:
            print("!!! INVALID AGE: Employees must be at least 18 years old.")
            return self._main_menu

        contact = user_input.read_contact_num("Contact info: ")
        role = user_input.read_string("Role/Position: ")
        base_salary = user_input.read_float("Base salary: ")
        hire_date = user_input.read_date("Hire date (YYYY-MM-DD): ")

        self._data_manager.register_employee(name, age, contact, role, base_salary, hire_date)
        
        # ✅ SAVE AFTER REGISTERING
        self._data_manager.save_employees()

        return self._main_menu

    # ================= RECORD PERFORMANCE =================

    def _record_performance(self):
        print("\n--- Record Performance ---\n")
        name = user_input.read_string("Employee name: ")
        employee = search.find_employee_by_name(name, self._data_manager._employees)

        if employee is None:
            print("!!! NO SUCH EMPLOYEE. CANCELLING.")
            return self._main_menu

        performance = user_input.read_integer_range(
            "Enter performance rating (Poor (0) / Satisfactory (1) / Excellent (2)): ", 0, 2)
        attendance = user_input.read_integer("Enter number of late/absent days: ")

        logic.record_performance(employee, performance, attendance)
        self._data_manager.save_employees()
        return self._main_menu

    # ================= CALCULATE SALARY =================

    def _calculate_salary(self):
        print("\n--- Calculate Salary ---\n")
        name = user_input.read_string("Employee name: ")
        employee = search.find_employee_by_name(name, self._data_manager._employees)

        if employee is None:
            print("!!! NO SUCH EMPLOYEE. CANCELLING.")
            return self._main_menu

        salary = logic.calculate_final_salary(
            employee.base_salary,
            employee.years_of_service,
            employee.performance_rating,
            employee.late_days
        )

        print(f"\nEmployee: {employee.name}")
        print(f"Base Salary: ${employee.base_salary:.2f}")
        print(f"Years of Service: {employee.years_of_service}")
        print(f"Performance Rating: {employee.performance_rating}")
        print(f"Late Days: {employee.late_days}")
        print(f"➡ Final Salary: ${salary:.2f}\n")

        return self._main_menu

    # ================= MANAGE ANNUAL LEAVE =================

    def _manage_annual_leave(self):
        print("\n--- Manage Annual Leave ---\n")
        name = user_input.read_string("Employee name: ")
        employee = search.find_employee_by_name(name, self._data_manager._employees)

        if employee is None:
            print("!!! NO SUCH EMPLOYEE. CANCELLING.")
            return self._main_menu

        request_days = user_input.read_integer("Number of leave days requested: ")
        approved = logic.approve_leave(employee, request_days)

        if approved:
            print(f"✅ Leave approved for {request_days} days. Remaining leave: {employee.remaining_leave} days.")
        else:
            print(f"❌ Leave request rejected. Not enough remaining leave ({employee.remaining_leave} days left).")
        
        self._data_manager.save_employees()

        return self._main_menu

    # ================= SEARCH EMPLOYEE =================

    def _search_employee(self):
        print("\n--- Search Employee ---\n")
        print("""
        1. Search by name
        2. Search by role
        3. Back
        """)
        choice = user_input.read_integer_range("Enter your choice: ", 1, 3)

        match choice:
            case 1:
                name = user_input.read_string("Enter name: ")
                emp = search.find_employee_by_name(name, self._data_manager._employees)
                if emp is None:
                    print("NO EMPLOYEE FOUND.")
                else:
                    print(emp)
            case 2:
                role = user_input.read_string("Enter role: ")
                employees_found = search.find_employee_by_role(role, self._data_manager._employees)
                if not employees_found:
                    print("NO EMPLOYEES FOUND.")
                else:
                    for emp in employees_found:
                        print(emp)
            case 3:
                return self._main_menu

        return self._search_employee

    # ================= QUIT =================

    def _quit(self):
        print("Saving data...")
        self._data_manager.save_employees()
        self._data_manager.save_payroll()
        print("Goodbye!")
        return self._quit
