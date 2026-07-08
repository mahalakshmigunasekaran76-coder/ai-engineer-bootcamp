def greet():
    print("Hello AI Engineer!")
    print("Welcome to Day 2")

greet()
def greet(name):      # parameter
    print(f"Hello {name}")

greet("Mahalakshmi")  # argument

def predict(model, image):
    print("Making prediction...")
predict("ResNet50", "cat.jpg")  

def add(a, b):
    print(a + b)

result = add(10, 20)
print(result)

def add(a, b):
    return a + b

result = add(10, 20)

print(result)

def predict_salary(experience):
    return experience * 10000

salary = predict_salary(12)

print(salary)

def train_model():
    accuracy = 97.5
    loss = 0.03

    return accuracy, loss
accuracy, loss = train_model()
print(accuracy)
print(loss)

def ask_ai(question, model="gpt-5.5"):
    print(f"Using {model}")
    print(question)

ask_ai("Explain Python")
ask_ai("Explain Python", "gpt-4")

name = "Mahalakshmi"
age = 28

print(len(name))
print(type(age))
print(type(len(name)))