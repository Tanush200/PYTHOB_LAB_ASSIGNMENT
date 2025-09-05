class Student:
    def __init__(self,name,age,roll):
        self.StudentName = name
        self.StudentAge = age
        self.StudentRoll = roll
    def setName(self,s):
        self.StudentName = s
    def setAge(self,s):
        self.StudentAge = s
    def setRoll(self,s):
        self.StudentRoll = s
    def getName(self):
        return self.StudentName
    def getAge(self):
        return self.StudentAge
    def getRoll(self):
        return self.StudentRoll

if __name__ == "__main__":
    obj1=Student("Avi",20,10000223005)
    print("Name is : ",obj1.getName())
    print("Age is : ",obj1.getAge())
    print("Roll is : ",obj1.getRoll())
    obj1.setName("Tanush")
    obj1.setAge(21)
    obj1.setRoll(10000223006)
    print("After setting another details")
    print("Name is : ",obj1.getName())
    print("Age is : ",obj1.getAge())
    print("Roll is : ",obj1.getRoll())





 