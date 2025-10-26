'''
Author: Lim Sweet Ann

Employee Payroll and Performance System (EPPS)
'''

import d2.src.validate_user_input as validate_user_input
import d2.src.data_manager as data_manager
import src.business_logic as logic
import d2.src.search_functions as search_functions
from src.employee import Employee


class PayrollUI():
    '''
    This class manages the UI screens of EPPS and transitions between them.
    '''

    def __init__(self, data_manager):
        '''
        Create a new instance of the UI. The initial screen will be
        set to the main menu screen.

            Args:
                data_manager (DataManager): a data manager with employee and payroll data loaded.
        '''
        self._current_screen = self._main_menu
        self._data_manager = data_manager

    def get_current_screen(self):
        '''
        Retrieve the current menu screen.

            Returns:
                A string representation of the current menu screen.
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
        Run the current menu screen. If necessary, transition to a new menu screen.
        '''
        self._current_screen = self._current_screen()

    # ================= MAIN MENU =================

    def _main_menu(self):
        '''
        The main menu screen of EPPS.
        Presents 6 options and transitions accordingly.
        '''
        print("""
            --------------------------------------------
            | EPPS: Employee Payroll and Performance System |
            --------------------------------------------

            1. Register Employee
            2. Record Performance
            3. Calculate Salary
            4. Manage Annual Leave
            5. Search Employee
            6. Quit
            """)

        choice = validate_user_input.read_integer_range('Enter your choice: ', 1, 6)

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
            case _:
                return self._main_menu

    # ================= REGISTER EMPLOYEE =================

    def _register_employee(self):
        '''
        Register a new employee with name, age, contact, role, base salary, and hire date.
        Validates minimum working age (18+).
        '''
        print("""
            ----------------------------
            | EPPS: Register Employee |
            ----------------------------
            """)

        name = validate_user_input.read_string("Employee name: ")
        age = validate_user_input.read_integer_range("Employee age: ", 0, 100)

        if age < 18:
            print("!!! INVALID AGE: Employees must be at least 18 years old.")
            return self._main_menu

        contact = validate_user_input.read_contact_num("Contact info: ")
        role = validate_user_input.read_string("Role/Position: ")
        base_salary = validate_user_input.read_float("Base salary: ")
        hire_date = validate_user_input.read_date("Hire date (YYYY-MM-DD): ")

        self._data_manager.register_employee(name, age, contact, role, base_salary, hire_date)
        self._data_manager.save_employees()
        print(f"Employee '{name}' successfully registered.")

        return self._main_menu

    # ================= RECORD PERFORMANCE =================

    def _record_performance(self):
        '''
        Record task performance and attendance for an employee.
        '''
        print("""
            ----------------------------
            | EPPS: Record Performance |
            ----------------------------
            """)

        name = validate_user_input.read_string("Employee name: ")
        employee = search_functions.find_employee_by_name(name, self._data_manager._employees)

        # If the search returns a list (e.g., [Employee]), extract the first result
        if isinstance(employee, list):
            if len(employee) == 0:
                print("!!! NO SUCH EMPLOYEE. CANCELLING.")
                return self._main_menu
            employee = employee[0]  # ✅ Extract first match

        elif employee is None:
            print("!!! NO SUCH EMPLOYEE. CANCELLING.")
            return self._main_menu

        performance = validate_user_input.read_integer_range("Enter performance rating (Poor (0) / Satisfactory (1) / Excellent (2)): ", 0, 2)
        attendance = validate_user_input.read_integer("Enter number of late/absent days: ")

        logic.record_performance(employee, performance, attendance)
        self._data_manager.save_employees()
        print(f"Performance for {employee.name} recorded successfully.")

        return self._main_menu


    # ================= CALCULATE SALARY =================

    def _calculate_salary(self):
        '''
        Calculate and display an employee's final salary for the month.
        '''
        print("""
            ----------------------------
            | EPPS: Calculate Salary |
            ----------------------------
            """)

        name = validate_user_input.read_string("Employee name: ")
        employee = search_functions.find_employee_by_name(name, self._data_manager._employees)

        if employee is None:
            print("!!! NO SUCH EMPLOYEE. CANCELLING.")
            return self._main_menu

        salary = logic.calculate_final_salary(
            employee.base_salary,
            employee.years_of_service,
            employee.performance_rating,
            employee.late_days
        )

        print(f"Base salary: ${employee.base_salary:.2f} \nYear of service: {employee.years_of_service} years \nPerformance rating: {employee.performance_rating} \nLate days: {employee.late_days} days \nFinal salary for {employee.name}: ${salary:.2f}")

        return self._main_menu

    # ================= MANAGE ANNUAL LEAVE =================

    def _manage_annual_leave(self):
        '''
        Manage employee annual leave requests.
        '''
        print("""
            ----------------------------
            | EPPS: Manage Annual Leave |
            ----------------------------
            """)

        name = validate_user_input.read_string("Employee name: ")
        employee = search_functions.find_employee_by_name(name, self._data_manager._employees)

        if employee is None:
            print("!!! NO SUCH EMPLOYEE. CANCELLING.")
            return self._main_menu

        request_days = validate_user_input.read_integer("Number of leave days requested: ")
        approved = logic.approve_leave(employee, request_days)

        if approved:
            print(f"Leave approved for {request_days} days. Remaining leave: {employee.remaining_leave} days.")
        else:
            print(f"Leave request rejected. Not enough remaining leave ({employee.remaining_leave} days left).")

        self._data_manager.save_employees()
        return self._main_menu

    # ================= SEARCH EMPLOYEE =================

    def _search_employee(self):
        print("""
            ----------------------------
            | EPPS: Search Employee |
            ----------------------------

            1. Search by name
            2. Search by role
            3. Back
            """)

        choice = validate_user_input.read_integer_range("Enter your choice: ", 1, 3)

        match choice:
            case 1:
                name = validate_user_input.read_string("Enter name: ")
                emp = search_functions.find_employee_by_name(name, self._data_manager._employees)
                if emp is None:
                    print("NO EMPLOYEE FOUND.")
                else:
                    print("EMPLOYEE FOUND:")
                    print(emp)
            case 2:
                role = validate_user_input.read_string("Enter role: ")
                employees_found = search_functions.find_employee_by_role(role, self._data_manager._employees)
                if not employees_found:
                    print("NO EMPLOYEES FOUND.")
                else:
                    print("EMPLOYEE(S) FOUND:")
                    for emp in employees_found:
                        print(emp)
            case 3:
                return self._main_menu

        return self._search_employee


    # ================= QUIT =================

    def _quit(self):
        '''
        The quit menu screen of EPPS.
        Saves employee and payroll data to files.
        '''
        print("Saving data...")
        self._data_manager.save_employees()
        self._data_manager.save_payroll()
        print("Goodbye!")

        return self._quit
