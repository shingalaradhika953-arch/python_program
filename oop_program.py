Python OOP Programs

Q1. Create a Car class with attributes like brand, model, and speed, and methods to accelerate/brake.

class Car:
    def __init__(self, brand, model, speed):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self):
        self.speed += 20

    def brake(self):
        self.speed -= 10

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Speed:", self.speed)

c = Car("BMW", "X5", 50)
c.accelerate()
c.brake()
c.display()

Output:

Brand: BMW
Model: X5
Speed: 60

Q2. Create a BankAccount class with deposit and withdraw methods.

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def display(self):
        print("Balance:", self.balance)

b = BankAccount(5000)
b.deposit(2000)
b.withdraw(1000)
b.display()

Output:

Balance: 6000

Q3. Create a Student class with a method to calculate average marks.

class Student:
    def __init__(self, marks):
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

s = Student([80, 90, 70])
print("Average Marks:", s.average())

Output:

Average Marks: 80.0

Q4. Create a Rectangle class with methods to find area and perimeter.

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)

r = Rectangle(10, 5)
print("Area:", r.area())
print("Perimeter:", r.perimeter())

Output:

Area: 50
Perimeter: 30

Q5. Create an Employee class that displays salary details.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

e = Employee("Rahul", 25000)
e.display()

Output:

Name: Rahul
Salary: 25000

Q6. Create a Book class to store title, author, and price, and display details.

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)

b = Book("Python", "John", 500)
b.display()

Output:

Title: Python
Author: John
Price: 500

Q7. Create a Circle class to find area and circumference.

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def circumference(self):
        return 2 * 3.14 * self.radius

c = Circle(5)
print("Area:", c.area())
print("Circumference:", c.circumference())

Output:

Area: 78.5
Circumference: 31.400000000000002

Q8. Create a Laptop class with a method to apply discounts on price.

class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def discount(self, percent):
        self.price -= self.price * percent / 100

    def display(self):
        print("Brand:", self.brand)
        print("Final Price:", self.price)

l = Laptop("Dell", 50000)
l.discount(10)
l.display()

Output:

Brand: Dell
Final Price: 45000.0

Q9. Create a Flight class with seat booking functionality.

class Flight:
    def __init__(self, seats):
        self.seats = seats

    def book_seat(self):
        if self.seats > 0:
            self.seats -= 1
            print("Seat booked successfully")
        else:
            print("No seats available")

    def display(self):
        print("Available Seats:", self.seats)

f = Flight(5)
f.book_seat()
f.display()

Output:

Seat booked successfully
Available Seats: 4

Q10. Create a Shop class with a method to add and list products.

class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def list_products(self):
        print("Products:")
        for p in self.products:
            print(p)

s = Shop()
s.add_product("Watch")
s.add_product("Laptop")
s.add_product("Mobile")
s.list_products()

Output:

Products:
Watch
Laptop
Mobile