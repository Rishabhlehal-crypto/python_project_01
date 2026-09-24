score = float(input("Enter the score: "))
grade = ""
gpa = 0.0

if score >= 90:
    grade, gpa = "O", 10.0
elif score >= 80:
    grade, gpa = "A+", 9.0
elif score >= 70:
    grade, gpa = "A", 8.0
elif score >= 70:
    grade, gpa = "B", 7.0
elif score >= 50:
    grade, gpa = "C", 6.0
elif score >= 40:
    grade, gpa = "D", 5.0
else:
    grade, gpa = "F", 0.0

print(f"Grade: {grade} | GPA: {gpa}")
