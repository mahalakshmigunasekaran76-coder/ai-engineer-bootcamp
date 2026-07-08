#------ heading - Employee JSON Data Manager -------

import json

print("====================================")
print("     Employee JSON Data Manager")
print("====================================")

employees = []

#----- Employee count ------

employee_count = int(input("How many employees? "))

# ----- Employees ------

for i in range(employee_count):

    print(f"\nEmployee {i+1}")
    print("--------------------")

    name = input("Enter Name: ")
    company = input("Enter Company: ")
    role = input("Enter Role: ")
    experience = int(input("Enter Experience: "))
     # Get Skills
    skills = []
    skill_count = int(input("How many skills? "))

    for j in range(skill_count):
        skill = input(f"Enter Skill {j+1}: ")
        skills.append(skill)

    employee = {
        "name": name,
        "company": company,
        "role": role,
        "experience": experience,
        "skills": skills    
        
        }
    employees.append(employee)

    # ---------------------------------
# Save Employees Data into JSON File
# ---------------------------------

with open("01-Python/mini-projects/employees.json", "w") as file:
    json.dump(employees, file, indent=4)

print("\nEmployee data saved successfully!")

# ---------------------------------
# Read Employees Data from JSON File
# ---------------------------------

with open("01-Python/mini-projects/employees.json", "r") as file:
    employee_data = json.load(file)

print("\nEmployee Data Loaded Successfully!")

print("\n====================================")
print("        EMPLOYEE REPORT")
print("====================================")

for employee in employee_data:

    print("\n----------------------------")
    print(f"Name       : {employee['name']}")
    print(f"Company    : {employee['company']}")
    print(f"Role       : {employee['role']}")
    print(f"Experience : {employee['experience']} years")

    print("Skills:")
    for skill in employee["skills"]:
        print(f"- {skill}")

print("\nAI READY EMPLOYEES")
print("--------------------")

for employee in employee_data:

    if "python" in [skill.lower() for skill in employee["skills"]]:
        print(employee["name"])

print("\nSENIOR EMPLOYEES")
print("--------------------")

for employee in employee_data:

    if employee["experience"] >= 10:
        print(
            employee["name"],
            "-",
            employee["experience"],
            "years"
        )


