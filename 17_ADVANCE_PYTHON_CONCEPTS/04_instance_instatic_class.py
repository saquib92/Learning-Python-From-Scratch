class Employee:
    company = "HP"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # instance method
    def print_info(self):
        info = f"The name {self.name} and the salary is {self.salary}"
        print(info)

    @staticmethod
    def sum(a, b):
        return a+b

    @classmethod
    def print_company(cls):
        print(cls.company)

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company


e1 = Employee("John", 42999)
e2 = Employee("Jack", 34545)

# e1.print_info()
# e2.print_info()

# if we have not mentioned the sum method as static then it will throw error as it takes self as a mandatory argument and if for some reason we dont want to involve self as it is heavy argument then mention sum methods as @staticmethod and then it will work
# print(e1.sum(3, 2))
# print(e1.sum(3, 2))
# e1.print_company()
print(Employee.company)
e1.change_company("DELL")
# e1.print_company()

print(Employee.company)
