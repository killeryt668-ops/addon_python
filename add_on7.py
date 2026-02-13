employees = {}   



def add_employee(emp_id, name, basic_salary):
    employees[emp_id] = {
        "name": name,
        "basic": basic_salary
    }
    print("Employee added successfully.\n")



def calculate_salary(emp_id, hra=0.2, da=0.1):
    basic = employees[emp_id]["basic"]
    hra_amount = basic * hra
    da_amount = basic * da
    gross_salary = basic + hra_amount + da_amount
    return gross_salary



def apply_bonus_deduction(gross_salary, bonus=0, deduction=0):
    final_salary = gross_salary + bonus - deduction
    return final_salary



def generate_report(emp_id, bonus=0, deduction=0):
    if emp_id not in employees:
        print("Employee not found!\n")
        return

    name = employees[emp_id]["name"]
    basic = employees[emp_id]["basic"]

    gross = calculate_salary(emp_id)
    net_salary = apply_bonus_deduction(gross, bonus, deduction)

 
    print("Employee ID :", emp_id)
    print("Name :", name)
    print("Basic Salary :", basic)
    print("Gross Salary :", gross)
    print("Bonus :", bonus)
    print("Deductions :", deduction)
    print("Net Salary :", net_salary)
    print("-----------------------------\n")


while True:
    
    print("1. Add Employee")
    print("2. Generate Payroll Report")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        basic = float(input("Enter Basic Salary: "))
        add_employee(emp_id, name, basic)

    elif choice == '2':
        emp_id = input("Enter Employee ID: ")
        name= input("Enter Name: ")
        bonus = float(input("Enter Bonus Amount (0 if none): "))
        deduction = float(input("Enter Deduction Amount (0 if none): "))
        generate_report(emp_id, bonus, deduction)
    elif choice == '3':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice! Please try again.\n")
       
