# Hierarchical Inheritance in Python

This Python project demonstrates **Hierarchical Inheritance** using a base class `Details` and two derived classes `Employee` and `Patient`. The program collects and displays details for both employees and patients.

## 🎯 Aim

To write a Python program that uses **Hierarchical Inheritance** to input and display **Employee** and **Patient** details.

## 📘 Description

- **Base Class:** `Details`
  - Stores common attributes: `name`, `age`
  - Provides methods: `getName()`, `getAge()`

- **Derived Class 1:** `Employee`
  - Inherits from `Details`
  - Adds: `employee_id`, `department`
  - Method: `getEmployeeDetails()`

- **Derived Class 2:** `Patient`
  - Inherits from `Details`
  - Adds: `patient_id`, `disease`
  - Method: `getPatientDetails()`

## 🧠 Algorithm

1. Create base class `Details` with common attributes.
2. Create `Employee` class extending `Details`, adding employee-specific data.
3. Create `Patient` class extending `Details`, adding patient-specific data.
4. Get user input for employee and patient data.
5. Display collected information using class methods.

## Program
Add code here
'''
class Details:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def getName(self):
        return self.name
    def getAge(self):
        return self.age
class Employee(Details):
    def __init__(self,name,age,employee_id,department):
        super().__init__(name,age)
        self.emp_id=employee_id
        self.department=department
    def getEmployeeDetails(self):
        print("name",self.getName())
        print("age",self.getAge())
        print("employee id",self.emp_id)
        print("department",self.department)
class Patient(Details):
    def __init__(self,name,age,patient_id,disease):
        super().__init__(name,age)
        self.patient_id=patient_id
        self.disease=disease
    def getPatientDetails(self):
        print("name",self.getName())
        print("age",self.getAge())
        print("patient id",self.patient_id)
        print("disease",self.disease)
e1=Employee("R.K",18,1,"CEO")
p1=Patient("sample",12,1,"unknown")
e1.getEmployeeDetails()
print()
p1.getPatientDetails()
'''
## Sample Output
'''
PS C:\Users\acer\Desktop\python_projects\Module-5> & 'C:\Users\acer\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\acer\Desktop\python_projects\Module-5\hierarchical_inheritence.py'
name R.K
age 18
employee id 1
department CEO

name sample
age 12
patient id 1
disease unknown
'''
<img width="1791" height="218" alt="image" src="https://github.com/user-attachments/assets/86361444-7779-4a7c-89f5-e66c16cf3d36" />
