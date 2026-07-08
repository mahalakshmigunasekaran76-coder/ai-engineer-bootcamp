skills = ["Python", "SQL"]

print("Before:", skills)

skills.append("Machine Learning")

print("After :", skills)

print("Update item")

skills = ["Python", "Java", ".NET"]

print("Before:", skills)

skills[1] = "SQL"

print("After :", skills)

skills = ["Python", "SQL", "Java", ".NET"]

print("Before:", skills)

skills.remove("Java")

print("After :", skills)

skills = ["Python", "SQL", "Java", ".NET"]

removed = skills.pop()

print("Removed:", removed)
print("Remaining:", skills)