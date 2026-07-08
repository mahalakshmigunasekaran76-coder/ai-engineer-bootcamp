employee_experience = int(input("Years of experience: "))
is_cerificated = input("Python certification completeled? Yes / No: ").strip().lower()

if employee_experience >= 10 and is_cerificated:
    print("Eligible for AI Team")
elif employee_experience >= 5:
    print("Needs AI Training")
else:
    print("Gain more Experience")