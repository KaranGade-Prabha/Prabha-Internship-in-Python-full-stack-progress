"""
MODULE 04: OPERATORS
"""

a, b = 10, 3

# Arithmetic
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
print("Remainder:", a % b)
print("Power:", a ** b)

# Comparison
print(a == b, a != b, a > b, a < b, a >= b, a <= b)

# Logical and short-circuit evaluation
age = 21
has_id = True
print(age >= 18 and has_id)
print(age < 18 or has_id)
print(not has_id)

# Assignment operators
count = 5
count += 2
count *= 3
print("Updated count:", count)

# Identity and membership
first = [1, 2]
second = first
print(first is second)
print(2 in first, 5 not in first)

# Bitwise operators
p, q = 5, 3
print(p & q, p | q, p ^ q, ~p, p << 1, p >> 1)

# Parentheses make precedence clear.
result = (2 + 3) * 4
print("Result:", result)
