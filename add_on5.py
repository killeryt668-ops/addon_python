employees = {}   


def add_employee():
    emp_id = input("Enter Employee ID: ")
    employees[emp_id] = []
    print("Employee added successfully.\n")



def mark_attendance():
    emp_id = input("Enter Employee ID: ")
    
    if emp_id not in employees:
        print("Employee not found!\n")
        return
    
    days = int(input("Enter number of days: "))
    
    for i in range(days):
        status = input(f"Day {i+1} (P/A): ").upper()
        employees[emp_id].append(status)
    
    print("Attendance recorded.\n")

def calculate_working_days():
    emp_id = input("Enter Employee ID: ")
    
    if emp_id not in employees:
        print("Employee not found!\n")
        return
    
    present = employees[emp_id].count('P')
    absent = employees[emp_id].count('A')
    
    print("Present Days:", present)
    print("Absent Days:", absent, "\n")


def generate_report():
    emp_id = input("Enter Employee ID: ")
    
    if emp_id not in employees:
        print("Employee not found!\n")
        return
    
    total_days = len(employees[emp_id])
    present = employees[emp_id].count('P')
    
    if total_days == 0:
        print("No data available.\n")
        return
    
    percentage = (present / total_days) * 100
    
    print("\n---- Attendance Report ----")
    print("Employee ID:", emp_id)
    print("Total Days:", total_days)
    print("Present:", present)
    print("Attendance %:", percentage, "\n")


while True:
    print("===== EMPLOYEE ATTENDANCE SYSTEM =====")
    print("1. Add Employee")
    print("2. Mark Attendance")
    print("3. Calculate Working Days")
    print("4. Generate Report")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_employee()
    elif choice == '2':
        mark_attendance()
    elif choice == '3':
        calculate_working_days()
    elif choice == '4':
        generate_report()
    elif choice == '5':
        print("Program Ended.")
        break
    else:
        print("Invalid choice!\n")
