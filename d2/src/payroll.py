from data_mgmt import DataManager
from payroll_ui import PayrollUI

def main():
    data = DataManager()
    ui = PayrollUI(data)
    while ui.get_current_screen() != "QUIT":
        ui.run_current_screen()

if __name__ == "__main__":
    main()
