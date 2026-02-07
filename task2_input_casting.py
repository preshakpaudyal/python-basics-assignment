income = input("Enter monthly income: ")
expenses = input("Enter monthly expenses: ")

print(income - expenses)

income = float(income)
expenses = float(expenses)

result = income - expenses

if result >= 0:
    print("Savings:", result)
else:
    print("Deficit:", result)
# 1. Python delays type errors until runtime because it is dynamically typed, so variable types are determined during execution rather than enforced before running the program.
# 2. Unvalidated user input can compromise real-world systems by causing incorrect calculations, security vulnerabilities, fraud, or manipulation of critical outcomes such as billing amounts or voting results.
