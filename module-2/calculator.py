from typing import List

class Calculator :
    def __init__(self):
        self.__val1 = 0
        self.__val2 = 0
    def setVal1(self,val):
        self.__val1 = val
    def setVal2(self,val):
        self.__val2 = val
    def getAdd(self):
        return self.__val1 + self.__val2
    def getDiff(self):
        return self.__val1 - self.__val2
    def getMul(self):
        return self.__val1 * self.__val2
    def getDiv(self):
        return self.__val1 / self.__val2
    
        
calculator = Calculator()
calculator.setVal1(5)
calculator.setVal2(5)


add = calculator.getAdd()
diff = calculator.getDiff()
mul = calculator.getMul()
div = calculator.getDiv()
print("Add : ",add)
print("Diff : ",diff)
print("mul : ",mul)
print("div : ",div)

        