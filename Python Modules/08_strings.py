"""
MODULE 08: STRINGS
"""

text = "  Python Full Stack  "
print("Original:", text)

# Creation, indexing and negative indexing
single = 'Hello'
double = "Python"
multi_line = """This is
a multi-line string."""
print(single, double, multi_line)
print(text[2], text[-2])

# Slicing: [start:stop:step]
print(text[2:8])
print(text[::-1])

# Operations
print("Python" + " " + "Developer")
print("Hi! " * 3)
print("Full" in text)
print("Length:", len(text))

# Common methods
clean = text.strip()
print(clean.lower())
print(clean.upper())
print(clean.replace("Python", "Java"))
print(clean.find("Stack"))
print(clean.split())

words = ["Learn", "Python", "daily"]
print("-".join(words))

# Strings are immutable: methods return new strings.
formatted = f"I am learning {clean}."
print(formatted)
