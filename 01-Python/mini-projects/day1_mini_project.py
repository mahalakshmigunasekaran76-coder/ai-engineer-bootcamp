print("====================================")
print("     AI Engineer Profile Manager    ")
print("====================================")

employee_name = input("Enter your name: ")
company = input("Enter your company: ")
client = input("Enter your client: ")
current_role = input("Enter your current role: ")
years_of_experience = int(input("Enter your experience: "))
dream_role = input("Enter your dream role: ")

print(f"Employee Name         : {employee_name}")
print(f"Company               : {company}")
print(f"Client                : {client}")
print(f"Current Role          : {current_role}")
print(f"Years of Experience   : {years_of_experience}")
print(f"Dream Role            : {dream_role}")

skills = []
skills_count = int(input("How many skills do you want to enter? : "))

for i in range(skills_count):
    skill = input(f"Enter Skill {i+1} : ")
    skills.append(skill)

print("\nSkills")
print("--------------------")

for skill in skills:
    print(skill)

if years_of_experience >= 10:
    experience_level = "Expert Professional"
elif years_of_experience >= 6:
    experience_level = "Senior Professional"
elif years_of_experience >= 2:
    experience_level = "Mid level Professional"
else:
     experience_level = "Junior Professional"

print(f"""
====================================
Employee Profile   
====================================

Employee Name         : {employee_name}
Company               : {company}
Client                : {client}
Current Role          : {current_role}
Years of Experience   : {years_of_experience}
Dream Role            : {dream_role}
Experience Level      : {experience_level}
""")

if "Python" in skills:
    print("Ready to begin AI Engineering Journey")
else:
    print("Learn Python first before AI Engineering")


for index, skill in enumerate(skills, start=1):
    print(f"{index}. {skill}")
