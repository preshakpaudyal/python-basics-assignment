def avg(math, eng, soc, sci, comp):
    return (math + eng + soc + sci + comp) / 5

def grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B+"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C+"
    elif average >= 40:
        return "C"
    else:
        return "NG"

def format_output(average, grade_value):
    print("Average Marks:", average)
    print("Grade:", grade_value)

average_marks = avg(90, 92, 78, 65, 49)
grade_value = grade(average_marks)

format_output(average_marks, grade_value)

#Returning values is better than printing inside functions because it makes the function reusable and allows the result to be used in other parts of the program.