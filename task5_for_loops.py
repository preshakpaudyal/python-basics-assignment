import numpy as np
n = int(input("Enter Number of Subjects : "))
marks = []
for i in range(1,n+1):
    x = int(input(f"Enter Marks of {i}th subject : "))
    marks.append(x)

print("The sum of marks is ",sum(marks))
print("The Highest marks is ",max(marks))
print("The Lowest marks is ",min(marks))
print("The Average marks is ",np.average(marks))
