class Employee:

    def __init__(self, name, company, client, role, experience, skills):
        self.name = name
        self.company = company
        self.client = client
        self.role = role
        self.experience = experience
        self.skills = skills

    def get_experience_level(self):
        if self.experience >= 10:
            return "Expert Professional"
        elif self.experience >= 6:
            return "Senior Professional"
        elif self.experience >= 2:
            return "Mid Level Professional"
        else:
            return "Junior Professional"
        
    def is_ai_ready(self):
        if "Python" in self.skills:
            return "Ready for AI Journey"
        else:
            return "Learn Python first"
        
    def display_profile(self):
        print("\n====================================")
        print("        EMPLOYEE PROFILE")
        print("====================================")

        print(f"Name        : {self.name}")
        print(f"Company     : {self.company}")
        print(f"Client      : {self.client}")
        print(f"Role        : {self.role}")
        print(f"Experience  : {self.experience}")
        print(f"Level       : {self.get_experience_level()}")
        print(f"AI Status   : {self.is_ai_ready()}")

        print("\nSkills:")
        for skill in self.skills:
            print(f"- {skill}")

print("====================================")
print("     AI Engineer Career System")
print("====================================")

name = input("Enter your name: ")
company = input("Enter your company: ")
client = input("Enter your client: ")
role = input("Enter your role: ")
experience = int(input("Enter your experience: "))

skills_count = int(input("How many skills? "))

skills = []
for i in range(skills_count):
    skill = input(f"Enter skill {i+1}: ")
    skills.append(skill)

employee = Employee(name, company, client, role, experience, skills)

employee.display_profile()