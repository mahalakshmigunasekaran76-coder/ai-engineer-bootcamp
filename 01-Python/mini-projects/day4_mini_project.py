print("====================================")
print("     Employee Skill Analyzer")
print("====================================")

employees = []

employee_count = int(input("How many employees? "))

for i in range(employee_count):

    print(f"\nEmployee {i+1}")
    print("--------------------")

    name = input("Enter Name: ")
    company = input("Enter Company: ")
    client = input("Enter Client: ")
    role = input("Enter Role: ")
    experience = int(input("Enter Experience: "))

     # Get Skills
    skills = []
    skill_count = int(input("How many skills? "))

    for j in range(skill_count):
        skill = input(f"Enter Skill {j+1}: ")
        skills.append(skill)

    # Create employee dictionary
    employee = {
        "name": name,
        "company": company,
        "client": client,
        "role": role,
        "experience": experience,
        "skills": skills
    }

    # Add employee to list
    employees.append(employee)

# ----------------------------------------
# Display Employee Details
# ----------------------------------------

print("\n====================================")
print("        EMPLOYEE DETAILS")
print("====================================")

for employee in employees:

    print("\n------------------------------------")
    print(f"Name        : {employee['name']}")
    print(f"Company     : {employee['company']}")
    print(f"Client      : {employee['client']}")
    print(f"Role        : {employee['role']}")
    print(f"Experience  : {employee['experience']} years")

    print("\nSkills")
    print("------")

    for skill in employee["skills"]:
        print(f"- {skill}")

    # AI Readiness
    if "Python" in employee["skills"]:
        ai_status = "AI Ready"
    else:
        ai_status = "Learn Python First"

    # Experience Level
    if employee["experience"] >= 10:
        level = "Senior Employee"
    else:
        level = "Junior Employee"

    print(f"\nAI Status : {ai_status}")
    print(f"Level     : {level}")