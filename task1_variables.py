full_name = "Preshak Paudyal"
age = 16
cgpa = 4.00
current_semester = 1
enrollment_status = True

print(full_name, type(full_name))
print(age, type(age))
print(cgpa, type(cgpa))
print(current_semester, type(current_semester))
print(enrollment_status, type(enrollment_status))

age = "sixteen"
print(age, type(age))

# 1. Python’s dynamic typing allows memory to be allocated at runtime, meaning variables can change type without reserving fixed memory in advance, making execution more flexible but slightly slower due to type checks during runtime.
# 2. Strict type enforcement is preferred in system-level software because it improves performance, predictability, and safety, while scripting languages favor flexibility and faster development over strict control.
