"""
MODULE 12: EXCEPTION HANDLING
"""

try:
    first = float(input("Enter first number: "))
    second = float(input("Enter second number: "))
    answer = first / second
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Answer:", answer)
finally:
    print("Calculation attempt finished.")

# FileNotFoundError example
try:
    file = open("missing_file.txt", "r")
    file.close()
except FileNotFoundError:
    print("The requested file does not exist.")

# Raising an exception
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return age

try:
    print(check_age(-2))
except ValueError as error:
    print("Error:", error)

# Custom exception
class InsufficientBalanceError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError("Not enough balance.")
    return balance - amount

try:
    print("Balance:", withdraw(1000, 1200))
except InsufficientBalanceError as error:
    print(error)
