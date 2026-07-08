def greet(name):
    print(f"Welcome {name} to the AI Engineer Bootcamp!")

def calculate_experience_level(years):
    if years >= 10:
        return "Expert Professional"
    elif years >= 6:
        return "Senior Professional"
    elif years >= 2:
        return "Mid-Level Professional"
    else:
        return "Junior Professional"