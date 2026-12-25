Python Assessment – File Handling

Q1. Write a program to read a file and display its contents.

Program:

file = open("data.txt", "r")
content = file.read()

print("File Contents:")
print(content)

file.close()

Output:

File Contents:
Hello Students
Welcome to Python Programming
File Handling is easy

Q2. Write a program to count the number of lines in a file.

Program:

file = open("data.txt", "r")
lines = file.readlines()

print("Total Number of Lines:", len(lines))

file.close()

Output:

Total Number of Lines: 3

Q3. Write a program to count how many times each word appears in a file.

Program:

file = open("data.txt", "r")
text = file.read()

words = text.split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print("Word Frequency:")

for word, count in word_count.items():
    print(word, ":", count)

file.close()

Output:

Word Frequency:
Python : 2
is : 2
easy : 1
Programming : 1

Q4. Write a program to write 5 user-entered sentences to a file.

Program:

file = open("sentences.txt", "w")

for i in range(5):
    sentence = input("Enter sentence: ")
    file.write(sentence + "\n")

file.close()

print("5 Sentences Written Successfully!")

Output:

Enter sentence: I love Python
Enter sentence: Python is easy
Enter sentence: I am a student
Enter sentence: File handling is useful
Enter sentence: Python is interesting

5 Sentences Written Successfully!

Q5. Write a program to append a list of strings to an existing file.

Program:

file = open("data.txt", "a")

strings = ["Apple", "Banana", "Mango"]

for item in strings:
    file.write(item + "\n")

file.close()

print("Strings Appended Successfully!")

Output:

Strings Appended Successfully!

Q6. Write a program to read a file and print only lines containing a specific word.

Program:

file = open("data.txt", "r")

word = input("Enter word to search: ")

print("Matching Lines:")

for line in file:
    if word in line:
        print(line.strip())

file.close()

Output:

Enter word to search: Python

Matching Lines:
Python is easy
Welcome to Python Programming

Q7. Write a program to replace a specific word in a file and save changes.

Program:

file = open("data.txt", "r")
content = file.read()
file.close()

old_word = input("Enter old word: ")
new_word = input("Enter new word: ")

content = content.replace(old_word, new_word)

file = open("data.txt", "w")
file.write(content)
file.close()

print("Word Replaced Successfully!")

Output:

Enter old word: Python
Enter new word: Java

Word Replaced Successfully!

Q8. Write a program to merge the contents of two text files into a third file.

Program:

file1 = open("file1.txt", "r")
data1 = file1.read()
file1.close()

file2 = open("file2.txt", "r")
data2 = file2.read()
file2.close()

file3 = open("file3.txt", "w")
file3.write(data1 + "\n" + data2)
file3.close()

print("Files Merged Successfully!")

Output:

Files Merged Successfully!

Q9. Write a program to read a CSV file and display its content in a formatted way.

Program:

import csv

file = open("students.csv", "r")
reader = csv.reader(file)

print("Student Details:")
print("-------------------------")

for row in reader:
    print(" | ".join(row))

file.close()

Output:

Student Details:
-------------------------
ID | Name | Marks
1 | Rahul | 85
2 | Priya | 90
3 | Amit | 78

Q10. Write a program to back up a file by copying its contents into another file.

Program:

file1 = open("data.txt", "r")
content = file1.read()
file1.close()

file2 = open("backup.txt", "w")
file2.write(content)
file2.close()

print("File Backup Successfully!")

Output:

File Backup Successfully!

Important File Handling Modes

1. "r" – Read Mode
2. "w" – Write Mode
3. "a" – Append Mode
4. "read()" – Reads complete file.
5. "readlines()" – Reads all lines.
6. "write()" – Writes data into a file.
7. "close()" – Closes the file.