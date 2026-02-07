import pandas as pd

students = []
cls = []
age = []
gender = []

sci = []
math = []
eng = []
comp = []
phys = []

avg = []
grade = []


def menu():
    print("-" * 10)
    print("1. Enter Student Details")
    print("2. Enter Marks")
    print("3. View Result Summary")
    print("4. Exit")
    print("-" * 10)
    return int(input("Enter Where You wanna go : "))  


def std_det(n):
    for i in range(1, n + 1):
        students.append(input(f"Enter Name of {i}th Student: "))
        cls.append(int(input("Enter Class: ")))
        age.append(int(input("Enter Age: ")))
        gender.append(input("Enter Gender: "))


def fmarks(n): 
    for i in range(1, n + 1):
        sci.append(float(input(f"Science marks: ")))
        math.append(float(input("Math marks: ")))
        eng.append(float(input("English marks: ")))
        comp.append(float(input("Computer marks: ")))
        phys.append(float(input("Physics marks: ")))


def favg():
    for i in range(len(students)):
        x = (sci[i] + math[i] + eng[i] + comp[i] + phys[i]) / 5
        avg.append(x)


def fgrade():
    for i in range(len(avg)): 
        if avg[i] >= 90:
            grade.append("A+")
        elif avg[i] >= 80:
            grade.append("A")
        elif avg[i] >= 70:
            grade.append("B+")
        elif avg[i] >= 60:
            grade.append("B")
        elif avg[i] >= 50:
            grade.append("C+")
        elif avg[i] >= 40:
            grade.append("C")
        else:
            grade.append("NG")


def fview():
    favg()   
    fgrade()  

    df = pd.DataFrame({
        "Name": students,
        "Class": cls,
        "Age": age,
        "Gender": gender,
        "Science": sci,
        "Mathematics": math,
        "English": eng,
        "Computer": comp,
        "Physics": phys,
        "Percentage": avg,
        "Grade": grade
    })

    print("\n Result Summary")
    print(df)


def main():
    n = int(input("Enter number of students: "))

    while True: 
        choice = menu()

        if choice == 1:
            std_det(n)

        elif choice == 2:
            fmarks(n)  

        elif choice == 3:
            fview()

        elif choice == 4:
            print("Exiting program...")
            break  
        else:
            print("Invalid choice!")

main() 

#You would need to replace input/output with web forms and routes using a framework like Flask or Django, store data in a database, and display results through HTML pages instead of the console.