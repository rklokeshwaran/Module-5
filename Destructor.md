# Destructor in Python

This project demonstrates how to implement a **destructor** in Python using a simple class.

## 🚀 Overview

The program defines a class `Demo` with:

- A **constructor** `__init__` that initializes an instance variable and prints a message.
- A **destructor** `__del__` that prints a message when the object is destroyed.

## 🧠 Algorithm

1. Define a class named `Demo`.
2. Inside the class, define the `__init__` method:
   - Initialize an instance variable `status` with the value `"Alive"`.
   - Print the value of `status`.
3. Define the `__del__` method:
   - Print a message indicating the object is being destroyed.
4. Outside the class:
   - Create an instance of the `Demo` class.
   - Delete the object using the `del` keyword.
## Program
Add code Here
'''
class Demo:
    def __init__(self):
        self.status="Alive"
        print(self.status)
    def __del__(self):
        print("object is destroyed")
d=Demo()
del d
'''
## 🧪 Output
'''
PS C:\Users\acer\Desktop\python_projects\Module-5> & 'C:\Users\acer\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\acer\Desktop\python_projects\Module-5\destructor.py'
Alive
object is destroyed
'''
<img width="979" height="88" alt="image" src="https://github.com/user-attachments/assets/c23fd54f-0c30-40d2-b6a2-9654518faa97" />

## Result

