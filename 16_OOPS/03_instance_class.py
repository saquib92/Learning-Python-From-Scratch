class Employee:
    company_name = "ABC Corp"  # This is class attribute

    def __init__(self, salary, name, bond, company_name):
        self.salary = salary  # instance variable
        self.name = name  # instance variable
        self.bond = bond  # instance variable
        # instance attribute that can override the class attribute
        self.company_name = company_name

    def get_salary(self):
        return self.salary  # instance method to get salary

    def get_info(self):
        # instance method to get employee info
        return f"Name: {self.name}, Salary: {self.salary}, Bond: {self.bond}"


e1 = Employee(50000, "John Doe", 2, "DEF Corp")
# will always print the instance attribute value if present
print(e1.company_name)
print(Employee.company_name)  # printing the class attribute value


# object introspection
print(dir(e1))  # prints all the attributes and methods of the instance e1
print(e1.__dict__)  # prints the instance attributes of e1
