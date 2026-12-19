# 1. Create a Simple Class and Object

# Create a class Car with a method drive() and create an object of Car and call the drive() method to print "Car is moving...".


class Car:
    def drive(self):
        return "Car is moving..."


car = Car()  # creating an instance of the class
print(car.drive())  # calling the instance method using the instance


# 2. Constructor and Attributes

# Create a class Person with a constructor ( __init__ ) that accepts name and age as arguments and stores them as instance attributes.
# Create an object and print the person’s name and age.


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def print_info(self):
        return f"Name: {self.name}, Age: {self.age}"


p = Person("John", 30)  # creating an instance of the class
print(p.print_info())  # calling the instance method using the instance

# 3. Simple Inheritance

# Create a base class Animal with a method Create a derived class Dog that overrides Create an object of Dog and call sound() that prints sound() to print "Some sound" . "Bark!" . sound()


class Animal:
    def sound(self):
        return "Some sound"


class Dog(Animal):
    def sound(self):
        return "Bark!"


dog = Dog()  # creating an instance of the Dog class
print(dog.sound())  # calling the overridden method in the Dog class
