"""
Author: Lim Sweet Ann

Main entry point for EPPS with Role-Based Access Control
"""

from d2.src.data_manager import DataManager
from src.payroll_ui import PayrollUI

def main():
    data = DataManager()
    ui = PayrollUI(data)
    while ui.get_current_screen() != "QUIT":
        ui.run_current_screen()


if __name__ == "__main__":
    main()
