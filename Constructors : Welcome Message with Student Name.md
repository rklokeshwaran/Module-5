# # Constructors in Python: Welcome Message with Student Name

## 🎯 Aim
To write a Python program that creates a **Student** class with a **default constructor** and a method to display a welcome message along with the student’s name provided by the user.

## 🧠 Algorithm
1. **Get user input**: Accept the student's name from the user.
2. **Define the class**: Create a class `Student` with a default constructor (`__init__`).
3. **Default Constructor**: In the constructor, assign the user input (student name) to an instance variable `self.a`.
4. **Display Message**: Define a method `show` that prints "This is non-parameterized constructor" and a welcome message with the student’s name.
5. **Execute the Program**: Instantiate the `Student` class and call the `show` method.

## 🧾 Program

Add code here
'''
name=input()
class Student:
    def __init__(self):
        self.a=name
    def show(self):
        print("Welcome",self.a)
s=Student()
s.show()
'''
## Output
'''
PS C:\Users\acer\Desktop\python_projects\Module-5> & 'C:\Users\acer\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\acer\Desktop\python_projects\Module-5\constructor.py'
Lokesh
Welcome Lokesh
'''
<img width="947" height="92" alt="image" src="https://github.com/user-attachments/assets/f7a23311-161d-41b2-a5f3-63214c6393c5" />

## Result
