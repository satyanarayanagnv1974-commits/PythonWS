student_marks = int(input("Enter Your Marks::: "))
if(student_marks < 35):
    print("Fail")
elif(student_marks > 45 and student_marks < 49):
    print("IIIrd Division")
elif(student_marks > 50 and student_marks < 59):
    print("IInd Division")
elif(student_marks > 60 and student_marks < 74):
    print("First Division")
else:
    print("Distinction")