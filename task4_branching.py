attendance = float(input("Enter Attendance Percentage : "))
t_marks = int(input("Enter Total Marks : "))

if attendance<70:
    print("You are not eligible for grade. ")
else:
    if t_marks>=90:
        grade = "A+"
    elif t_marks>=80:
        grade = "A"
    elif t_marks>=70:
        grade = "B+"
    elif t_marks>=60:
        grade = "B"
    elif t_marks>=50:
        grade = "C+"
    elif t_marks>=40:
        grade = "C"
    else:
        grade = "Not Graded (NG)"
    print("Your grade is ",grade)
if t_marks>= 40:
    cgpa = float(input("Enter your CGPA: "))
    income = float(input("Enter your family net income :NRs. "))
    if cgpa>3.9 and income<100000 and attendance>90:
        scholarship = "80%"
    elif cgpa>3.5 and income<150000 and attendance>75:
        scholarship = "50%"
    elif cgpa>3.2 and income<200000 and attendance>60:
        scholarship = "35%"
    elif cgpa>2.8 and income<300000 and attendance>40:
        scholarship = "15%"
    else:
        scholarship = "None"
    print("Scholarship you obitained is ",scholarship)
    
