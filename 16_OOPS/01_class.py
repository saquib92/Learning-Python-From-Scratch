class Employee:
    company_name = "ABC Corp"  # class variable

    def salary(self):  # self (mandatory) is a reference to the current instance of the class
        print(self)
        return 50000  # instance method


e = Employee()  # creating an instance of the class
print(e.salary())  # calling the instance method using the instance

e2 = Employee()  # creating another instance of the class
print(e2.salary())  # calling the instance method using the second instance

print(Employee.company_name)  # accessing the class variable using the class name