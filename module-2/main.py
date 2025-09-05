# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
from typing import List

class Student :
    def __init__(self):
        self.__id = 0
        self.name = ""
        self.__age = 0
    def setId(self,id):
        self.__id = id
    def setName(self,name):
        self.name = name
    def setAge(self,age):
        self.__age = age
    def getAge(self):
        return self.__age
        
obj1 = Student()
obj1.setId(101)
obj1.setName("Tanush")
obj1.setAge(19)

print("Age of " + obj1.name+" " + "is " + str(obj1.getAge()))
        