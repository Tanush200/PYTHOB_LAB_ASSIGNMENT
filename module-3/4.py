class Student:
    def __init__(self, name, age, roll):
        self._name = name
        self._age = age
        self._roll = roll

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, s):
        self._name = s
    
    @name.deleter
    def name(self):
        del self._name

    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, s):
        self._age = s
    
    @age.deleter
    def age(self):
        del self._age
    
    @property
    def roll(self):
        return self._roll
    
    @roll.setter
    def roll(self, s):
        self._roll = s
    
    @roll.deleter
    def roll(self):
        del self._roll

if __name__ == "__main__":
    obj1 = Student("Avi", 20, 10000223005)

    print("Name is:", obj1.name)
    print("Age is:", obj1.age)
    print("Roll is:", obj1.roll)

    obj1.name = "Tanush"
    obj1.age = 21
    obj1.roll = 10000223006

    print("\nAfter setting another details")
    print("Name is:", obj1.name)
    print("Age is:", obj1.age)
    print("Roll is:", obj1.roll)


    del obj1.name
    print("\nAfter deleting the name attribute.")
    try:
        print("Name is:", obj1.name)
    except AttributeError as e:
        print(f"Error: {e}")