class Animal:
    location = "Earth"  # class variable

    def __init__(self, name):
        self.name = name  # instance variable

    def speak(self):
        print("speaking now...")


class Dog(Animal):  # this is an example of inheritance, Dog class inherits from Animal class
    def speak(self):  # overriding the speak method of the parent class
        super().speak()  # calling the parent class method
        print(f"{self.name} barks.")


d = Dog("Buddy")
d.speak()  # calling the overridden method in the Dog class
print(d.speak())  # prints "Buddy barks."
print(d.location)  # accessing the class variable from the parent class
