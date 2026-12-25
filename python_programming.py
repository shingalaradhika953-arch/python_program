
 1. Function to check Prime Number

def check_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

num = 7

if check_prime(num):
    print(num, "is a Prime Number")
else:
    print(num, "is not a Prime Number")

Output:
7 is a Prime Number


2. Function to Reverse a String

def reverse_string(s):
    return s[::-1]

text = "Python"
print("Original String:", text)
print("Reversed String:", reverse_string(text))

 Output:
Original String: Python
Reversed String: nohtyP


 3. Function to Find Factorial

def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

num = 5
print("Factorial of", num, "is", factorial(num))

Output:
Factorial of 5 is 120


4. Function to Calculate Simple Interest

def simple_interest(p, r, t):
    return (p * r * t) / 100

p = 10000
r = 5
t = 2

si = simple_interest(p, r, t)
print("Simple Interest:", si)

 Output:
 Simple Interest: 1000.0


5. Function to Check Palindrome

def check_palindrome(word):
    return word == word[::-1]

word = "madam"

if check_palindrome(word):
    print(word, "is a Palindrome")
else:
    print(word, "is not a Palindrome")

Output:
 madam is a Palindrome


 6. Function to Count Vowels

def count_vowels(s):
    count = 0
    for ch in s.lower():
        if ch in "aeiou":
            count += 1
    return count

text = "Education"
print("Total Vowels:", count_vowels(text))

 Output:
Total Vowels: 5


7. Function to Merge Two Lists

def merge_lists(list1, list2):
    return list1 + list2

a = [10, 20, 30]
b = [40, 50, 60]

result = merge_lists(a, b)
print("Merged List:", result)

Output:
 Merged List: [10, 20, 30, 40, 50, 60]


 8. Function to Find GCD

def find_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

num1 = 12
num2 = 18

print("GCD:", find_gcd(num1, num2))

Output:
GCD: 6


 9. Function to Find Area of Rectangle

def rectangle_area(length, width):
    return length * width

length = 10
width = 5

print("Area of Rectangle:", rectangle_area(length, width))

 Output:
 Area of Rectangle: 50


 10. Function to Check Armstrong Number

def check_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return total == n

num = 153

if check_armstrong(num):
    print(num, "is an Armstrong Number")
else:
    print(num, "is not an Armstrong Number")

 Output:
153 is an Armstrong Number
