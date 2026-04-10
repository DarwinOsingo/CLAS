# Section A - Part II
# If-elif-else block for letter grade and pass/fail status

score = int(input("Enter your exam score: "))

if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'

print(f"Your grade is: {grade}")

if grade in ['A', 'B', 'C']:
    print("Pass")
else:
    print("Fail")
