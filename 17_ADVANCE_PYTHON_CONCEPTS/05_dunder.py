# Dunder stands for double underscore ("__")


class Employee:
    company = "HP"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):  # used to print the string
        return f"The name is {self.name} and the salary is {self.salary}"

    def __repr__(self):  # used by developers to debug
        return f"name: {self.name}\nsalary:{self.salary}"

    def __len__(self):
        return len(self.name)


e = Employee("Saquib", 34000)
print(e.name, e.salary)
print(str(e))
print(repr(e))
print(len(e))
