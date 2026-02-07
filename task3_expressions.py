#assignment-10, lab-15, exam score-75
hw = float(input("Enter Assignment Score : "))
lab = float(input("Enter Lab Score : "))
exam = float(input("Enter Exam Score : "))
hw = hw*(10/100)
lab = lab*(15/100)
exam = exam*(75/100)
total = hw + lab + exam
print("The Final score is ",total)

# 1. Operator precedence is critical in scientific or financial software because incorrect evaluation order can produce wrong results, leading to faulty calculations, inaccurate predictions, or financial losses.
# 2. Floating-point precision errors can cause small rounding inaccuracies that accumulate over time, affecting real-world applications like banking systems, scientific simulations, or measurement-sensitive calculations.
