Python Modules and Packages Programs

Q1. Create a custom math module and import it in another file.

File 1: mymath.py

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

File 2: main.py

import mymath

print("Addition:", mymath.add(10, 5))
print("Multiplication:", mymath.multiply(10, 5))

Output:

Addition: 15
Multiplication: 50

Q2. Create a module to perform string operations.

File 1: stringops.py

def reverse(s):
    return s[::-1]

def uppercase(s):
    return s.upper()

def length(s):
    return len(s)

File 2: main.py

import stringops

text = "python"

print("Reverse:", stringops.reverse(text))
print("Uppercase:", stringops.uppercase(text))
print("Length:", stringops.length(text))

Output:

Reverse: nohtyp
Uppercase: PYTHON
Length: 6

Q3. Use random module to generate 5 random integers.

import random

for i in range(5):
    print(random.randint(1, 100))

Output (sample):

23
56
78
12
90

Q4. Use datetime module to display current date and time.

import datetime

now = datetime.datetime.now()

print("Current Date:", now.date())
print("Current Time:", now.time().strftime("%H:%M:%S"))

Output (sample):

Current Date: 2026-12-25
Current Time: 15:30:45

Q5. Use math module to find factorial of a number.

import math

num = 5

result = math.factorial(num)

print("Factorial:", result)

Output:

Factorial: 120

Q6. Create a package shapes with modules for circle and rectangle.

Folder Structure:

shapes/
    __init__.py
    circle.py
    rectangle.py
main.py

File 1: shapes/circle.py

def area(r):
    return 3.14 * r * r

File 2: shapes/rectangle.py

def area(l, b):
    return l * b

File 3: main.py

from shapes import circle, rectangle

print("Circle Area:", circle.area(5))
print("Rectangle Area:", rectangle.area(10, 5))

Output:

Circle Area: 78.5
Rectangle Area: 50

Q7. Import multiple functions from one module and use them.

File 1: calculator.py

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

File 2: main.py

from calculator import add, sub, mul

print("Addition:", add(10, 5))
print("Subtraction:", sub(10, 5))
print("Multiplication:", mul(10, 5))

Output:

Addition: 15
Subtraction: 5
Multiplication: 50

Q8. Write a program to shuffle a list using random module.

import random

numbers = [1, 2, 3, 4, 5]

random.shuffle(numbers)

print("Shuffled List:", numbers)

Output (sample):

Shuffled List: [3, 1, 5, 2, 4]

Q9. Write a program to calculate the difference between two dates.

from datetime import date

date1 = date(2026, 1, 1)
date2 = date(2026, 12, 25)

difference = date2 - date1

print("Difference:", difference.days, "days")

Output:

Difference: 358 days

Q10. Use os module to list files in a directory.

import os

files = os.listdir(".")

print("Files in directory:")

for file in files:
    print(file)

Output (sample):

Files in directory:
main.py
calculator.py
mymath.py
stringops.py