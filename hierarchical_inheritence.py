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