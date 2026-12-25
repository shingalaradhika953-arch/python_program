Python Exception Handling Programs

Q1. Write a program to handle division by zero error.

try:
    a = 10
    b = 0
    print(a / b)
except ZeroDivisionError:
    print("Error: Cannot divide by zero")

Output:

Error: Cannot divide by zero

Q2. Write a program to handle invalid integer input.

try:
    num = int(input("Enter a number: "))
    print("Number:", num)
except ValueError:
    print("Error: Invalid integer input")

Output:

Enter a number: abc
Error: Invalid integer input

Q3. Write a program to open a file and handle the "file not found" error.

try:
    file = open("data.txt", "r")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("Error: File not found")

Output:

Error: File not found

Q4. Write a program to demonstrate multiple exception blocks.

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Result:", a / b)
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception:
    print("Something went wrong")

Output:

Enter first number: 10
Enter second number: 0
Cannot divide by zero

Q5. Write a program to use finally for resource cleanup.

try:
    file = open("data.txt", "r")
    print(file.read())
except FileNotFoundError:
    print("File not found")
finally:
    print("File operation completed")

Output:

File not found
File operation completed

Q6. Write a program to create a custom exception for invalid age (<18).

class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")
    print("Valid age")
except InvalidAgeError as e:
    print("Error:", e)

Output:

Enter your age: 16
Error: Age must be 18 or above

Q7. Write a program to handle IndexError when accessing a list.

try:
    numbers = [10, 20, 30, 40]
    print(numbers[5])
except IndexError:
    print("Error: List index out of range")

Output:

Error: List index out of range

Q8. Write a program that takes two numbers and handles all possible errors.

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print("Result:", result)
except ValueError:
    print("Error: Invalid input")
except ZeroDivisionError:
    print("Error: Cannot divide by zero")
except Exception:
    print("Unknown error")

Output:

Enter first number: 20
Enter second number: 0
Error: Cannot divide by zero

Q9. Write a program to log errors to a file instead of printing them.

import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR
)

try:
    a = 10
    b = 0
    result = a / b
except Exception as e:
    logging.error("Error occurred: %s", e)

Output (error.log):

ERROR:root:Error occurred: division by zero

Q10. Write a program that validates an email format and raises an exception for invalid ones.

import re

try:
    email = input("Enter your email: ")

    if not re.match(r'^[\w.-]+@[\w.-]+\.\w+$', email):
        raise ValueError("Invalid email format")

    print("Valid email")

except ValueError as e:
    print("Error:", e)

Output:

Enter your email: abc@gmail.com
Valid email