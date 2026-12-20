# Multilevel Inheritance Example in Python

This Python project demonstrates the concept of **Multilevel Inheritance** to collect and display the **name**, **age**, and **location** of a person.

## 🎯 Aim

To write a Python program that uses multilevel inheritance to get and display a person’s name, age, and location.

## 🧠 Algorithm

1. **Parent Class**  
   - `__init__(name)` initializes the `name` attribute.  
   - `getName()` returns the `name`.

2. **Child Class (inherits Parent)**  
   - `__init__(name, age)` initializes `name` using `super()` and adds `age`.  
   - `getAge()` returns the `age`.

3. **Grandchild Class (inherits Child)**  
   - `__init__(name, age, location)` initializes `name` and `age` using `super()` and adds `location`.  
   - `getLocation()` returns the `location`.

4. **Input & Output**  
   - Take user input for name, age, and location.  
   - Create an instance of `Grandchild`.  
   - Print all details using class methods.

## Program
Add code here
'''
class Parent:
    def __init__(self,name):
        self.name=name
    def getName(self):
        return self.name
class Child(Parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
    def getAge(self):
        return self.age
class Grandchild(Child):
    def __init__(self,name,age,location):
        super().__init__(name,age)
        self.location=location
    def getLocation(self):
        return self.location
    def show(self):
        print("name",self.getName())
        print("age",self.getAge())
        print("location",self.getLocation())
a=input("enter the name : ")
b=int(input("enter the age : "))
c=input("enter the location : ")
g=Grandchild(a,b,c)
g.show()
'''
## Sample Output
'''
PS C:\Users\acer\Desktop\python_projects\Module-5> & 'C:\Users\acer\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\acer\Desktop\python_projects\Module-5\Multilevel_inheritence.py'
enter the name : Lokesh  
enter the age : 18
enter the location : Tambaram
name Lokesh
age 18
location Tambaram
'''
<img width="1598" height="174" alt="image" src="https://github.com/user-attachments/assets/aa7d9a7a-701f-4817-beca-3711cc64a473" />

