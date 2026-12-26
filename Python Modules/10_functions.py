"""
MODULE 10: FUNCTIONS
"""

# Definition, call and return
def add(a, b):
    return a + b

print("Sum:", add(5, 3))

# Positional, keyword and default arguments
def introduce(name, course="Python"):
    print(f"{name} is learning {course}.")

introduce("Amit")
introduce(course="SQL", name="Neha")

# Variable-length arguments
def total(*numbers):
    return sum(numbers)

def show_profile(**details):
    for key, value in details.items():
        print(key, ":", value)

print("Total:", total(10, 20, 30))
show_profile(name="Karan", role="Intern")

# Scope
message = "Global variable"
def scope_demo():
    local_message = "Local variable"
    print(message)
    print(local_message)

scope_demo()

# Recursion
def factorial(number):
    if number <= 1:  # Base case
        return 1
    return number * factorial(number - 1)

print("Factorial:", factorial(5))

# Lambda
square = lambda number: number ** 2
print("Square:", square(6))
