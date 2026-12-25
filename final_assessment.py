Python Mini Projects

Q1. To-Do List CLI

Code:

tasks = []

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task Added Successfully")

    elif choice == "2":
        print("To-Do List:")
        for task in tasks:
            print("-", task)

    elif choice == "3":
        task = input("Enter task to delete: ")
        if task in tasks:
            tasks.remove(task)
            print("Task Deleted")
        else:
            print("Task Not Found")

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

Output:

1. Add Task
2. View Tasks
3. Delete Task
4. Exit
Enter choice: 1
Enter task: Study Python
Task Added Successfully

Enter choice: 2
To-Do List:
- Study Python

Enter choice: 4
Thank You!

Q2. Bank Management System

Code:

balance = 5000

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amount = int(input("Enter amount: "))
        if amount > 0:
            balance += amount
            print("Amount Deposited Successfully")
        else:
            print("Invalid Amount")

    elif choice == "3":
        amount = int(input("Enter amount: "))
        if 0 < amount <= balance:
            balance -= amount
            print("Amount Withdrawn Successfully")
        else:
            print("Insufficient Balance or Invalid Amount")

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

Output:

1. Check Balance
2. Deposit
3. Withdraw
4. Exit

Enter choice: 2
Enter amount: 2000
Amount Deposited Successfully

Enter choice: 1
Balance: 7000

Enter choice: 4
Thank You!

Q3. Quiz Game

Code:

questions = [
    "1. What is the capital of India?",
    "2. Which language is used for Python programming?",
    "3. What is 5 + 5?"
]

answers = ["Delhi", "Python", "10"]

score = 0

for i in range(len(questions)):
    print(questions[i])
    answer = input("Enter answer: ")

    if answer.lower() == answers[i].lower():
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")

print("\nYour Score:", score, "/", len(questions))

Output:

1. What is the capital of India?
Enter answer: Delhi
Correct Answer!

2. Which language is used for Python programming?
Enter answer: Python
Correct Answer!

3. What is 5 + 5?
Enter answer: 10
Correct Answer!

Your Score: 3 / 3

Q4. Weather App (API)

Code:

import requests

city = input("Enter city name: ")

url = "https://wttr.in/" + city + "?format=j1"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    temperature = data["current_condition"][0]["temp_C"]
    weather = data["current_condition"][0]["weatherDesc"][0]["value"]

    print("City:", city)
    print("Temperature:", temperature, "°C")
    print("Weather:", weather)

else:
    print("Unable to get weather information")

Output (sample):

Enter city name: Mumbai
City: Mumbai
Temperature: 28 °C
Weather: Partly cloudy

Note: Install the requests library before running:

pip install requests

Actual weather output depends on the API response.

Q5. Simple E-commerce Cart System

Code:

products = {
    "Watch": 1000,
    "Mobile": 15000,
    "Laptop": 50000
}

cart = {}

while True:
    print("\n1. View Products")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Checkout")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        for name, price in products.items():
            print(name, ":", price)

    elif choice == "2":
        name = input("Enter product name: ")

        if name in products:
            quantity = int(input("Enter quantity: "))
            if quantity > 0:
                cart[name] = cart.get(name, 0) + quantity
                print("Product Added to Cart")
            else:
                print("Invalid Quantity")
        else:
            print("Product Not Found")

    elif choice == "3":
        total = 0
        print("Shopping Cart:")

        for name, quantity in cart.items():
            price = products[name] * quantity
            print(name, "x", quantity, "=", price)
            total += price

        print("Total Amount:", total)

    elif choice == "4":
        total = sum(products[name] * quantity
                    for name, quantity in cart.items())
        print("Final Bill:", total)
        print("Order Placed Successfully")
        break

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")

Output:

1. View Products
2. Add to Cart
3. View Cart
4. Checkout
5. Exit

Enter choice: 2
Enter product name: Watch
Enter quantity: 2
Product Added to Cart

Enter choice: 3
Shopping Cart:
Watch x 2 = 2000
Total Amount: 2000

Enter choice: 4
Final Bill: 2000
Order Placed Successfully