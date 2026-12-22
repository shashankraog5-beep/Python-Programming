# Student Marks and Grade Calculator

name = input("Enter student name: ")

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks in subject {i}: "))
    marks.append(mark)

total = sum(marks)
average = total / 5
percentage = (total / 500) * 100

print("\n----- Student Result -----")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Average:", average)
print("Percentage:", percentage, "%")

if percentage >= 90:
    grade = "A Grade"
elif percentage >= 75:
    grade = "B Grade"
elif percentage >= 60:
    grade = "C Grade"
elif percentage >= 35:
    grade = "Pass"
else:
    grade = "Fail"

print("Grade:", grade)