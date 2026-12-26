"""
MODULE 03: VARIABLES AND DATA TYPES
"""

# Assignment and multiple assignment
name = "Karan"
age = 21
x, y = 10, 20
a = b = 5

# Scalar types
price = 99.50
number = 2 + 3j
is_active = True
nothing = None

# Collection types
marks = [80, 90, 85]               # list: mutable
subjects = ("Python", "SQL")       # tuple: immutable
unique_numbers = {1, 2, 2, 3}      # set: unique values
student = {"name": name, "age": age}
numbers = range(1, 5)

for value in [age, price, number, is_active, name, nothing,
              marks, subjects, unique_numbers, student, numbers]:
    print(value, "->", type(value))

print("Is age an integer?", isinstance(age, int))

# Explicit type conversion
age_text = str(age)
marks_text = ["80", "90", "85"]
marks_numbers = [int(mark) for mark in marks_text]
print(age_text, marks_numbers)

# Mutability / references
original = [1, 2]
reference = original
reference.append(3)
print("Both names refer to:", original)
