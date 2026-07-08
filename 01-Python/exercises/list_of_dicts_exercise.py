employees = [
    {"name": "Maha", "company": "Cognizant", "experience": 12},
    {"name": "Rahul", "company": "Wellsfargo", "experience": 10},
    {"name": "Priya", "company": "Goldman", "experience": 15}
]
for emp in employees:
    print(emp["name"], "-", emp["company"], "-", emp["experience"])

for employee in employees:
    if employee["experience"] > 10:
        print(
            f"{employee['name']} | "
            f"{employee['company']} | "
            f"{employee['experience']} years"
        )