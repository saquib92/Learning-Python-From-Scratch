class Employee:
    def __init__(self, name, salary):
        self.name = name  # instance variable
        self.salary = salary  # instance variable

    @property  # makes first_name as a property so that we can directly assign name
    def first_name(self):
        first = self.name.split()  # gives list ['John', 'Doe']
        print(first)
        return first[0]

    @first_name.setter  # setter
    def first_name(self, first):
        name_parts = self.name.split(" ")
        new_first_name = f"{first} {name_parts[1]}"
        self.name = new_first_name


e = Employee("John Doe", 50000)
# e.projects = 6  # instance variable added to the instance e
# print(e.projects)  # accessing the instance variable projects

# print(e.first_name())

# e.set_first_name("Saquib")

# print(e.name)


# or use a property decorator on func first_name

print(e.first_name)
e.first_name = "Saquib"
print(e.name)
