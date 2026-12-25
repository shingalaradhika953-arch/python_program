Python Inheritance and Polymorphism Programs

Q1. Create a base class Animal and subclasses Dog and Cat.

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.sound()
c.sound()

Output:

Dog barks
Cat meows

Q2. Create a class hierarchy for Vehicle → Car → ElectricCar.

class Vehicle:
    def vehicle_info(self):
        print("This is a Vehicle")

class Car(Vehicle):
    def car_info(self):
        print("This is a Car")

class ElectricCar(Car):
    def electric_info(self):
        print("This is an Electric Car")

e = ElectricCar()
e.vehicle_info()
e.car_info()
e.electric_info()

Output:

This is a Vehicle
This is a Car
This is an Electric Car

Q3. Implement method overriding in a base and derived class.

class Parent:
    def display(self):
        print("This is Parent class")

class Child(Parent):
    def display(self):
        print("This is Child class")

c = Child()
c.display()

Output:

This is Child class

Q4. Demonstrate multiple inheritance with two parent classes.

class Father:
    def show_father(self):
        print("Father class")

class Mother:
    def show_mother(self):
        print("Mother class")

class Child(Father, Mother):
    def show_child(self):
        print("Child class")

c = Child()
c.show_father()
c.show_mother()
c.show_child()

Output:

Father class
Mother class
Child class

Q5. Create a polymorphic function that works with different shapes.

class Circle:
    def area(self):
        return 3.14 * 5 * 5

class Rectangle:
    def area(self):
        return 10 * 5

def calculate(shape):
    print("Area:", shape.area())

c = Circle()
r = Rectangle()

calculate(c)
calculate(r)

Output:

Area: 78.5
Area: 50

Q6. Create a Bank system with SavingsAccount and CurrentAccount classes.

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

class SavingsAccount(BankAccount):
    def interest(self):
        print("Savings Balance:", self.balance)
        print("Interest: 500")

class CurrentAccount(BankAccount):
    def display(self):
        print("Current Balance:", self.balance)

s = SavingsAccount(10000)
c = CurrentAccount(20000)

s.interest()
c.display()

Output:

Savings Balance: 10000
Interest: 500
Current Balance: 20000

Q7. Create a class with private attributes and getter/setter methods.

class Student:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

s = Student("Rahul")
print("Name:", s.get_name())

s.set_name("Amit")
print("Updated Name:", s.get_name())

Output:

Name: Rahul
Updated Name: Amit

Q8. Create a Teacher and Student class to show inheritance.

class Person:
    def display(self):
        print("This is a Person")

class Teacher(Person):
    def teacher_info(self):
        print("This is a Teacher")

class Student(Person):
    def student_info(self):
        print("This is a Student")

t = Teacher()
s = Student()

t.display()
t.teacher_info()

s.display()
s.student_info()

Output:

This is a Person
This is a Teacher
This is a Person
This is a Student

Q9. Create a MusicPlayer class and subclass Spotify to override play method.

class MusicPlayer:
    def play(self):
        print("Playing music")

class Spotify(MusicPlayer):
    def play(self):
        print("Playing music on Spotify")

m = MusicPlayer()
s = Spotify()

m.play()
s.play()

Output:

Playing music
Playing music on Spotify

Q10. Demonstrate the use of super() in inheritance.

class Parent:
    def display(self):
        print("Parent class")

class Child(Parent):
    def display(self):
        super().display()
        print("Child class")

c = Child()
c.display()

Output:

Parent class
Child class