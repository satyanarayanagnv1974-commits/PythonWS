def grading_system():
    student_marks = int(input("Enter Your Marks::: "))
    if student_marks < 35:
        return "Fail"
    elif student_marks >= 45 and student_marks <= 49:
        return "IIIrd Division"
    elif student_marks >= 50 and student_marks <= 59:
        return "IInd Division"
    elif student_marks >= 60 and student_marks <= 74:
        return "First Division"
    else:
        return "Distinction"

print(grading_system())