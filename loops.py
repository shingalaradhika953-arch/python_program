Python Loop Programs

Q1. Print numbers from 1 to 10.

for i in range(1, 11):
    print(i)

Output:

1
2
3
4
5
6
7
8
9
10

Q2. Display multiplication table for a given number.

num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

Output:

5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50

Q3. Find factorial of a number.

num = 5
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial:", fact)

Output:

Factorial: 120

Q4. Generate the first N Fibonacci numbers.

n = 10
a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

Output:

0 1 1 2 3 5 8 13 21 34

Q5. Check if a number is prime.

num = 7
count = 0

for i in range(1, num + 1):
    if num % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not a Prime Number")

Output:

Prime Number

Q6. Reverse a number (e.g., 123 → 321).

num = 123
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("Reverse:", rev)

Output:

Reverse: 321

Q7. Count digits in a number.

num = 12345
count = 0

while num > 0:
    count += 1
    num = num // 10

print("Total Digits:", count)

Output:

Total Digits: 5

Q8. Find sum of even numbers between 1–100.

total = 0

for i in range(1, 101):
    if i % 2 == 0:
        total += i

print("Sum of Even Numbers:", total)

Output:

Sum of Even Numbers: 2550

Q9. Print a pyramid pattern.

rows = 5

for i in range(1, rows + 1):
    print(" " * (rows - i) + "* " * i)

Output:

    *
   * *
  * * *
 * * * *
* * * * *

Q10. Find all divisors of a number.

num = 12

print("Divisors:")

for i in range(1, num + 1):
    if num % i == 0:
        print(i)

Output:

Divisors:
1
2
3
4
6
12