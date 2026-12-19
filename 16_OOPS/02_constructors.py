class Employee:
    def __init__(self, salary, name, bond):
        self.salary = salary  # instance variable
        self.name = name  # instance variable
        self.bond = bond  # instance variable

    def get_salary(self):
        return self.salary  # instance method to get salary

    def get_info(self):
        # instance method to get employee info
        return f"Name: {self.name}, Salary: {self.salary}, Bond: {self.bond}"


# creating an instance of the class with salary, name, and bond
e = Employee(50000, "John Doe", 2)
print(e.get_salary())  # calling the instance method to get salary
print(e.get_info())  # calling the instance method to get employee info
