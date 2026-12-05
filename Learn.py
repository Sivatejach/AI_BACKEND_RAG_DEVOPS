# Simple Object-Oriented Programming (OOP) concepts in Python


# 1. Class and Object
class Student:
    def __init__(self, name, age):
        # Constructor: initializes object properties
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hi, my name is {self.name} and I am {self.age} years old."


student1 = Student("Alex", 20)
print(student1.introduce())


# 2. Encapsulation
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)
account.deposit(500)
account.withdraw(200)
print("Balance:", account.get_balance())


# 3. Inheritance
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, I am {self.name}."


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def teach(self):
        return f"I teach {self.subject}."


teacher = Teacher("Sam", "Python")
print(teacher.greet())
print(teacher.teach())


# 4. Polymorphism
class Dog:
    def sound(self):
        return "Woof!"


class Cat:
    def sound(self):
        return "Meow!"


animals = [Dog(), Cat()]
for animal in animals:
    print(animal.sound())


# 5. Abstraction
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


rectangle = Rectangle(5, 3)
print("Rectangle area:", rectangle.area())
