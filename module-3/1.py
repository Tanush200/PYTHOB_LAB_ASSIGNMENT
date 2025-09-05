
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def setName(self,s):
        self.name = s
    def setAge(self,s):
        self.age = s
    def getName(self):
        return self.name
    def getAge(self):
        return self.age
    
    
if __name__ == "__main__":
        obj=Person("Tanush",20)
        
        print("Set name : ",obj.getName())
        print("Set name : ",obj.getAge()) 
    
        obj.setName("Saha")
        obj.setAge(21)
        print("After Setting name : ",obj.getName())
        print("After Setting name : ",obj.getAge())  
    
    