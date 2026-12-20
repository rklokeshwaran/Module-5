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