"""
MODULE 09: COLLECTIONS
"""

# LIST
marks = [70, 85, 90]
marks.append(95)
marks.extend([60, 75])
marks.insert(1, 80)
marks.remove(60)
removed = marks.pop()
marks.sort()
print("List:", marks, "Popped:", removed)
print("First two:", marks[:2])

# TUPLE: packing and unpacking
student = ("Karan", 21, "Computer Engineering")
name, age, course = student
print("Tuple:", student)
print(name, age, course)

# SET
skills = {"Python", "SQL", "Git"}
skills.add("HTML")
skills.discard("Git")
other_skills = {"SQL", "Java"}
print("Union:", skills | other_skills)
print("Intersection:", skills & other_skills)
print("Difference:", skills - other_skills)

# DICTIONARY
person = {"name": "Karan", "age": 21}
print(person["name"])
print(person.get("city", "Not provided"))
print("Keys:", person.keys())
print("Values:", person.values())
print("Items:", person.items())
person.update({"city": "Pune"})
person.pop("age")
print("Dictionary:", person)

# Comprehensions
squares = [n * n for n in range(1, 6)]
even_set = {n for n in range(1, 11) if n % 2 == 0}
square_dict = {n: n * n for n in range(1, 4)}
print(squares, even_set, square_dict)

# Collection utilities and shallow copying
values = [4, 2, 8, 1]
copied_values = values.copy()
print(len(values), sorted(values), min(values), max(values), sum(values))
