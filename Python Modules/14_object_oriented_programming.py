"""
MODULE 14: OBJECT-ORIENTED PROGRAMMING
"""

from abc import ABC, abstractmethod

class Person:
    college = "Engineering College"  # Class variable

    def __init__(self, name, age):
        self.name = name             # Instance variables
        self.age = age

    def introduce(self):
        return f"I am {self.name}, age {self.age}."

    @classmethod
    def college_name(cls):
        return cls.college

    @staticmethod
    def is_adult(age):
        return age >= 18

class Student(Person):  # Single inheritance
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):  # Method overriding
        return f"{super().introduce()} Course: {self.course}"

student = Student("Karan", 21, "Computer Engineering")
print(student.introduce())
print(Person.college_name())
print(Person.is_adult(21))

# Encapsulation using a property
class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

account = BankAccount(5000)
print("Balance:", account.balance)

# Abstraction
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

shape = Rectangle(5, 3)
print("Rectangle area:", shape.area())

# Polymorphism / duck typing
for item in [student, shape]:
    print(item)
