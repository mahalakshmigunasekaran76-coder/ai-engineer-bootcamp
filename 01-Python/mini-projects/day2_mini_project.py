# ====================================
# Day 2 Mini Project
# AI Engineer Career Analyzer
# ====================================

# -----------------------------
# Function 1 - Display Title
# -----------------------------
def display_title():
    print("""
====================================
     AI Engineer Career Analyzer
====================================
""")


# -----------------------------
# Function 2 - Get Employee Details
# -----------------------------
def get_employee_details():
    employee_name = input("Enter your name: ")
    company = input("Enter your company: ")
    client = input("Enter your client: ")
    current_role = input("Enter your current role: ")
    years_of_experience = int(input("Enter your experience: "))

    return (
        employee_name,
        company,
        client,
        current_role,
        years_of_experience,
    )


# -----------------------------
# Function 3 - Get Skills
# -----------------------------
def get_skills(how_many):
    skills = []

    for i in range(how_many):
        skill = input(f"Enter Skill {i + 1}: ")
        skills.append(skill)

    return skills


# -----------------------------
# Function 4 - Calculate Experience Level
# -----------------------------
def calculate_experience_level(experience):
    if experience >= 10:
        return "Expert Professional"
    elif experience >= 6:
        return "Senior Professional"
    elif experience >= 2:
        return "Mid-Level Professional"
    else:
        return "Junior Professional"


# -----------------------------
# Function 5 - AI Readiness
# -----------------------------
def is_ai_ready(skills):
    if "Python" in skills:
        return "Ready for AI Journey"
    else:
        return "Learn Python First"


# -----------------------------
# Function 6 - Display Profile
# -----------------------------
def display_profile(
    employee_name,
    company,
    client,
    current_role,
    years_of_experience,
    experience_level,
    skills,
    ai_status,
):

    print(f"""
====================================
        Employee Profile
====================================

Employee Name       : {employee_name}
Company             : {company}
Client              : {client}
Current Role        : {current_role}
Experience          : {years_of_experience} years
Experience Level    : {experience_level}
AI Status           : {ai_status}
""")

    print("Skills")
    print("--------------------")

    for index, skill in enumerate(skills, start=1):
        print(f"{index}. {skill}")

# -----------------------------
# Function Main
# -----------------------------

def main():

    display_title()

    employee_name, company, client, current_role, years_of_experience = get_employee_details()

    how_many = int(input("How many skills do you have? "))

    skills = get_skills(how_many)

    experience_level = calculate_experience_level(years_of_experience)

    ai_status = is_ai_ready(skills)

    display_profile(
        employee_name,
        company,
        client,
        current_role,
        years_of_experience,
        experience_level,
        skills,
        ai_status,
    )
main()