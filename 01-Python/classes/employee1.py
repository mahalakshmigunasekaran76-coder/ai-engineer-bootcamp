class Employee:

    def __init__(self, name):
        self.name = name

    def rename(self, new_name):
        self.name = new_name


employee1 = Employee("Mahalakshmi")
employee2 = Employee("Rahul")

employee1.rename("Lakshmi")

print(employee1.name)
print(employee2.name)


#----------

class Employee:

    def __init__(self, name, company):
        self.name = name
        self.company = company

    def get_profile(self):
        return f"{self.name} works at {self.company}"


employee1 = Employee("Mahalakshmi", "Cognizant")

profile = employee1.get_profile()

print(profile)