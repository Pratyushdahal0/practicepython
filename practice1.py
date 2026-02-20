#making a class Animal
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"I speak {self.name}")
    

class Dog(Animal):
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"I speak {self.name}")
        
d1 = Dog("Rex")
d1.speak()