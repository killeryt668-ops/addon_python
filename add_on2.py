
def input_marks():
    name=input("Enter student name: ")
    m1=int(input("Enter marks for subject 1: "))
    m2=int(input("Enter marks for subject 2: "))
    m3=int(input("Enter marks for subject 3: "))
    avg=m1+m2+m3/3
    total=m1+m2+m3
    return name,m1,m2,m3,total,avg

def assign_grade(avg):
    if avg>=90:
        return 'A'
    elif avg>=80:
        return 'B'
    elif avg>=70:
        return 'C'
    elif avg>=60:
        return 'D'
    else:
        return 'Fale'

def display_result(name,m1,m2,m3,total,avg,grade):
    print("Student Name:",name)
    print("Marks in Subject 1:",m1)
    print("Marks in Subject 2:",m2)
    print("Marks in Subject 3:",m3)
    print("Total Marks:",total)
    print("Average Marks:",avg)
    print("Grade:",grade)

name,m1,m2,m3,total,avg=input_marks()
grade=assign_grade(avg)
display_result(name,m1,m2,m3,total,avg,grade)