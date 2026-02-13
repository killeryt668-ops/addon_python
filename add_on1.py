
def input_employee_details():
    """Function to input employee details."""
    name = input("Enter employee name: ")
    basic_salary = float(input("Enter basic salary: "))
    allowances = float(input("Enter allowances: "))
    deductions = float(input("Enter deductions: "))
    return name, basic_salary, allowances, deductions
def calculate_gross_salary(basic_salary, allowances):
    
    gross_salary = basic_salary + allowances
    return gross_salary
def calculate_deductions(deductions):
    return deductions
def display_final_salary(name, gross_salary, total_deductions):
    final_salary = gross_salary - total_deductions
    print("employee Name:", name)
    print("Gross Salary:", gross_salary)
    print("Total Deductions:", total_deductions)
    print("Final Salary:", final_salary)

name, basic_salary, allowances, deductions = input_employee_details()
gross_salary = calculate_gross_salary(basic_salary, allowances)
total_deductions = calculate_deductions(deductions)
display_final_salary(name, gross_salary, total_deductions)