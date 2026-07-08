
# Printing the class

class Employee:
    pass

print(Employee)

# Printing an Object

class Employee:
    pass

employee1 = Employee()

print(employee1)

# Printing an Object - Employee Mahalakshmi

class Employee:
    def __str__(self):
        return "Employee: Mahalakshmi"
    
employee1 = Employee()

print(employee1)

#----------------------

class Employee:

    def __init__(self, name, company):
        self.name = name
        self.company = company


employee1 = Employee("Mahalakshmi", "Cognizant")
employee2 = Employee("Rahul", "Google")

print(employee1.name)
print(employee1.company)

print(employee2.name)
print(employee2.company)

#---------------------

class Employee:

    def __init__(self, name, company):
        self.name = name
        self.company = company

    def introduce(self):
        print(f"My name is {self.name}")
        print(f"I work at {self.company}")


employee1 = Employee("Mahalakshmi", "Cognizant")

employee1.introduce()

