"""
MODULE 05: INPUT AND OUTPUT
"""

name = input("Enter your name: ")
age = int(input("Enter your age: "))

# print(), sep and end
print("Name:", name, "Age:", age, sep=" | ", end="\n\n")

# f-string formatting
print(f"Hello {name}. Next year you will be {age + 1}.")
amount = 1234.567
print(f"Amount: {amount:.2f}")

# str.format()
print("Name: {}, Age: {}".format(name, age))

# str() and repr()
message = "Hello\nPython"
print("str:", str(message))
print("repr:", repr(message))

# Escape sequences: \n new line, \t tab, \\ backslash, \" quote
print("Python\n\tis easy to practise.")
