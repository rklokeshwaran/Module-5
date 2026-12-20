# Arithmetic Operations Using Multiple Inheritance in Python

This Python program demonstrates **multiple inheritance** by performing basic arithmetic operations — Addition, Subtraction, and Division — using three classes.

## 🎯 Aim

To write a Python program to calculate **Add, Sub & Division** using **Multiple Inheritance**.

## 🧠 Algorithm

1. **Define `Calculation1` class**
   - Contains `Summation(a, b)` method to return the sum of two numbers.
2. **Define `Calculation2` class**
   - Contains `Subtraction(a, b)` method to return the difference of two numbers.
3. **Define `Derived` class**
   - Inherits from both `Calculation1` and `Calculation2`.
   - Contains `Division(a, b)` method to return the division result.
4. **Input**
   - Prompt the user to enter two numbers.
5. **Process**
   - Create an object of the `Derived` class.
   - Call `Summation`, `Subtraction`, and `Division` methods.
6. **Output**
   - Display the results of the three operations.

## 💻 Program 
Add code here
'''
class Calculation1:
    def Summation(self,a,b):
        return a+b
class Calculation2:
    def Subtraction(self,a,b):
        return a-b
class Derived(Calculation1,Calculation2):
    def Division(self,a,b):
        return a/b
a=int(input("enter the number-1 : "))
b=int(input("enter the number-2 : "))
d=Derived()
print("Addition",d.Summation(a,b))
print("Subtraction",d.Subtraction(a,b))
print("Division",d.Division(a,b))
'''
## Output Example
'''
PS C:\Users\acer\Desktop\python_projects\Module-5> & 'C:\Users\acer\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\acer\Desktop\python_projects\Module-5\Multiple_inheritence.py'
enter the number-1 : 5
enter the number-2 : 2
Addition 7
Subtraction 3
Division 2.5
'''
<img width="1595" height="156" alt="image" src="https://github.com/user-attachments/assets/bbed2805-d01a-4f77-b9b4-2ce6fb32d9bb" />
