"""
MODULE 02: PYTHON FUNDAMENTALS
"""

# Statements and indentation
name = "Karan"
if name:
    print("Welcome,", name)  # Indented code belongs to the if block.

# Single-line comment:
# This line is ignored by Python.

def greet():
    """This is a docstring: it explains what the function does."""
    print("Good morning!")

greet()
print("Docstring:", greet.__doc__)

# Identifiers are case-sensitive.
student_name = "Amit"
Student_name = "Ravi"
print(student_name, Student_name)

# PEP 8: use readable names such as student_name and calculate_total.
