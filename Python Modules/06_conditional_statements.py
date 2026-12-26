"""
MODULE 06: CONDITIONAL STATEMENTS
"""

marks = int(input("Enter marks (0-100): "))

if 0 <= marks <= 100:
    if marks >= 75:
        grade = "Distinction"
    elif marks >= 60:
        grade = "First Class"
    elif marks >= 40:
        grade = "Pass"
    else:
        grade = "Fail"
    print("Grade:", grade)
else:
    print("Invalid marks")

# Truthy and falsy values
username = ""
if username:
    print("Username entered")
else:
    print("Empty string is falsy")

# Conditional expression
status = "Adult" if marks >= 18 else "Minor"
print("Example conditional expression:", status)
