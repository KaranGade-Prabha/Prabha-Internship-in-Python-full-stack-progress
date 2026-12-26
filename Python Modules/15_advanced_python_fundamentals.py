"""
MODULE 15: ADVANCED PYTHON FUNDAMENTALS
"""

# Iterable, iterator, iter() and next()
numbers = [10, 20, 30]
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))
print(next(iterator))
# Calling next(iterator) again raises StopIteration.

# Generator: yield produces values one at a time.
def generate_numbers(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1

for value in generate_numbers(3):
    print("Generated:", value)

# Generator expression
squares = (number * number for number in range(1, 4))
print(list(squares))

# map(), filter() and zip()
values = [1, 2, 3, 4, 5]
doubled = list(map(lambda n: n * 2, values))
evens = list(filter(lambda n: n % 2 == 0, values))
names = ["Asha", "Ravi"]
scores = [88, 91]
combined = list(zip(names, scores))
print(doubled, evens, combined)

# Argument unpacking
def display(name, age):
    print(name, age)

person = ("Karan", 21)
display(*person)

details = {"name": "Neha", "age": 22}
display(**details)

# Decorator: wraps a function with extra behaviour.
def simple_logger(function):
    def wrapper():
        print("Function is starting...")
        function()
        print("Function has finished.")
    return wrapper

@simple_logger
def say_hello():
    print("Hello!")

say_hello()
