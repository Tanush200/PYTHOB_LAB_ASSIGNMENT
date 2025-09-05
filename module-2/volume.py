# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
from typing import List

class Volume :
    def __init__(self):
        self.__height = 0
        self.__width = 0
        self.__length = 0
    def setHeight(self,val):
        self.__height = val
    def setWidth(self,val):
        self.__width = val
    def setLength(self,val):
        self.__length = val
    def getVolume(self):
        return self.__height * self.__width * self.__length
    
        
box = Volume()
box.setHeight(5)
box.setWidth(5)
box.setLength(5)

volume = box.getVolume()
print("The volume is ",volume)
        