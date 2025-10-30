import timeit
from src.data_manager import DataManager
from src.business_logic import calculate_final_salary, record_performance

data_manager = DataManager(filepath="employees_1000.json")

# Measure JSON loading time
print("\n--------------- Performance test for dataset size of 1000 employee records ---------------")
load_time = timeit.timeit(lambda: DataManager(filepath='d2\employees_1000.json'), number=1)
print(f"JSON load time: {load_time:.4f} seconds")

# Measure payroll calculation for all employees
def payroll_all():
    for emp in data_manager.get_all_employees():
        calculate_final_salary(emp.base_salary, emp.years_of_service, emp.performance_rating, emp.late_days)

calc_time = timeit.timeit("payroll_all()", globals=globals(), number=1)
print(f"Payroll calculation time: {calc_time:.4f} seconds")

# Measure searching by role
def search_role(role="manager"):
    return [emp for emp in data_manager.get_all_employees() if emp.role == role]

search_time = timeit.timeit("search_role()", globals=globals(), number=10)
print(f"Search/filter time (10 runs): {search_time:.4f} seconds")

# Measure searching by name
def search_name(name="John0"):
    return next((emp for emp in data_manager.get_all_employees() if emp.name == name), None)

search_name_time = timeit.timeit("search_name()", globals=globals(), number=10)
print(f"Search by name (10 runs): {search_name_time:.4f} seconds")


def update_performance_all():
    for emp in data_manager.get_all_employees():
        record_performance(emp, rating=2, late_days=2)  

perf_time = timeit.timeit("update_performance_all()", globals=globals(), number=1)
print(f"Bulk performance update time: {perf_time:.4f} seconds")

print("=========================================================================")

data_manager = DataManager(filepath="employees_5000.json")

# Measure JSON loading time
print("\n--------------- Performance test for dataset size of 5000 employee records ---------------")
load_time = timeit.timeit(lambda: DataManager(filepath='d2\employees_5000.json'), number=1)
print(f"JSON load time: {load_time:.4f} seconds")

# Measure payroll calculation for all employees
def payroll_all():
    for emp in data_manager.get_all_employees():
        calculate_final_salary(emp.base_salary, emp.years_of_service, emp.performance_rating, emp.late_days)

calc_time = timeit.timeit("payroll_all()", globals=globals(), number=1)
print(f"Payroll calculation time: {calc_time:.4f} seconds")

# Measure searching by role
def search_role(role="manager"):
    return [emp for emp in data_manager.get_all_employees() if emp.role == role]

search_time = timeit.timeit("search_role()", globals=globals(), number=10)
print(f"Search/filter time (10 runs): {search_time:.4f} seconds")

# Measure searching by name
def search_name(name="John0"):
    return next((emp for emp in data_manager.get_all_employees() if emp.name == name), None)

search_name_time = timeit.timeit("search_name()", globals=globals(), number=10)
print(f"Search by name (10 runs): {search_name_time:.4f} seconds")


def update_performance_all():
    for emp in data_manager.get_all_employees():
        record_performance(emp, rating=2, late_days=2)  

perf_time = timeit.timeit("update_performance_all()", globals=globals(), number=1)
print(f"Bulk performance update time: {perf_time:.4f} seconds")


print("=========================================================================")

data_manager = DataManager(filepath="employees_10000.json")

# Measure JSON loading time
print("\n--------------- Performance test for dataset size of 10000 employee records ---------------")
load_time = timeit.timeit(lambda: DataManager(filepath='d2\employees_10000.json'), number=1)
print(f"JSON load time: {load_time:.4f} seconds")

# Measure payroll calculation for all employees
def payroll_all():
    for emp in data_manager.get_all_employees():
        calculate_final_salary(emp.base_salary, emp.years_of_service, emp.performance_rating, emp.late_days)

calc_time = timeit.timeit("payroll_all()", globals=globals(), number=1)
print(f"Payroll calculation time: {calc_time:.4f} seconds")

# Measure searching by role
def search_role(role="manager"):
    return [emp for emp in data_manager.get_all_employees() if emp.role == role]

search_time = timeit.timeit("search_role()", globals=globals(), number=10)
print(f"Search/filter time (10 runs): {search_time:.4f} seconds")

# Measure searching by name
def search_name(name="John0"):
    return next((emp for emp in data_manager.get_all_employees() if emp.name == name), None)

search_name_time = timeit.timeit("search_name()", globals=globals(), number=10)
print(f"Search by name (10 runs): {search_name_time:.4f} seconds")


def update_performance_all():
    for emp in data_manager.get_all_employees():
        record_performance(emp, rating=2, late_days=2)  

perf_time = timeit.timeit("update_performance_all()", globals=globals(), number=1)
print(f"Bulk performance update time: {perf_time:.4f} seconds")


print("=========================================================================")

data_manager = DataManager(filepath="employees_50000.json")

# Measure JSON loading time
print("\n--------------- Performance test for dataset size of 50000 employee records ---------------")
load_time = timeit.timeit(lambda: DataManager(filepath='d2\employees_50000.json'), number=1)
print(f"JSON load time: {load_time:.4f} seconds")

# Measure payroll calculation for all employees
def payroll_all():
    for emp in data_manager.get_all_employees():
        calculate_final_salary(emp.base_salary, emp.years_of_service, emp.performance_rating, emp.late_days)

calc_time = timeit.timeit("payroll_all()", globals=globals(), number=1)
print(f"Payroll calculation time: {calc_time:.4f} seconds")

# Measure searching by role
def search_role(role="manager"):
    return [emp for emp in data_manager.get_all_employees() if emp.role == role]

search_time = timeit.timeit("search_role()", globals=globals(), number=10)
print(f"Search/filter time (10 runs): {search_time:.4f} seconds")

# Measure searching by name
def search_name(name="John0"):
    return next((emp for emp in data_manager.get_all_employees() if emp.name == name), None)

search_name_time = timeit.timeit("search_name()", globals=globals(), number=10)
print(f"Search by name (10 runs): {search_name_time:.4f} seconds")


def update_performance_all():
    for emp in data_manager.get_all_employees():
        record_performance(emp, rating=2, late_days=2)  

perf_time = timeit.timeit("update_performance_all()", globals=globals(), number=1)
print(f"Bulk performance update time: {perf_time:.4f} seconds")


print("=========================================================================")

data_manager = DataManager(filepath="employees_100000.json")

# Measure JSON loading time
print("\n--------------- Performance test for dataset size of 100000 employee records ---------------")
load_time = timeit.timeit(lambda: DataManager(filepath='d2\employees_100000.json'), number=1)
print(f"JSON load time: {load_time:.4f} seconds")

# Measure payroll calculation for all employees
def payroll_all():
    for emp in data_manager.get_all_employees():
        calculate_final_salary(emp.base_salary, emp.years_of_service, emp.performance_rating, emp.late_days)

calc_time = timeit.timeit("payroll_all()", globals=globals(), number=1)
print(f"Payroll calculation time: {calc_time:.4f} seconds")

# Measure searching by role
def search_role(role="manager"):
    return [emp for emp in data_manager.get_all_employees() if emp.role == role]

search_time = timeit.timeit("search_role()", globals=globals(), number=10)
print(f"Search/filter time (10 runs): {search_time:.4f} seconds")

# Measure searching by name
def search_name(name="John0"):
    return next((emp for emp in data_manager.get_all_employees() if emp.name == name), None)

search_name_time = timeit.timeit("search_name()", globals=globals(), number=10)
print(f"Search by name (10 runs): {search_name_time:.4f} seconds")


def update_performance_all():
    for emp in data_manager.get_all_employees():
        record_performance(emp, rating=2, late_days=2)  

perf_time = timeit.timeit("update_performance_all()", globals=globals(), number=1)
print(f"Bulk performance update time: {perf_time:.4f} seconds")