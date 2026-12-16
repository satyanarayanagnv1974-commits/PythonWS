grading_system = lambda marks: (
    "Invalid Marks" if marks < 0 else
    "Fail" if marks < 35 else
    "Pass" if marks <= 44 else
    "IIIrd Division" if marks <= 49 else
    "IInd Division" if marks <= 59 else
    "First Division" if marks <= 74 else
    "Distinction"
)

student_marks = int(input("Enter Your Marks: "))
print(grading_system(student_marks))