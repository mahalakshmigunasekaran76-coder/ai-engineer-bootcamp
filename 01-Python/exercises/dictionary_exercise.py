student = {
    "name": "Maha",
    "course": "AI Engineering",
    "experience": 12
}
print(student["name"])
print(student["course"])
student["experience"] = 13
student["company"] = "Cognizant"
for key, value in student.items():
    print(key, value)