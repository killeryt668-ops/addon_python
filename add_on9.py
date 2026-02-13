
def validate_answers(correct, student):
    if len(correct) != len(student):
        print("Number of answers do not match!")
        return False
    return True



def calculate_score(correct, student):
    score = 0
    for i in range(len(correct)):
        if student[i].upper() == correct[i].upper():
            score += 1
    return score


def generate_grade(score, total):
    percentage = (score / total) * 100

    if percentage >= 90:
        grade = 'A'
    elif percentage >= 75:
        grade = 'B'
    elif percentage >= 50:
        grade = 'C'
    else:
        grade = 'F'

    return grade, percentage



correct_answers = input("Enter correct answers (no spaces): ")
student_answers = input("Enter student answers (no spaces): ")

if validate_answers(correct_answers, student_answers):
    total_questions = len(correct_answers)
    score = calculate_score(correct_answers, student_answers)
    grade, percent = generate_grade(score, total_questions)

    print("\n------ RESULT ------")
    print("Total Questions:", total_questions)
    print("Correct Answers:", score)
    print("Percentage:", percent, "%")
    print("Grade:", grade)
