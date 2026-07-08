Absolutely! I think it's a great idea to maintain notes in your GitHub repository. By the end of this bootcamp, you'll have your own AI Engineer handbook that you can revisit anytime.

I recommend creating this file:

```text
01-Python/notes/Day1_Notes.md
```

(or create the `notes` folder if it doesn't already exist.)

---

# Day 1 – Python Fundamentals

## AI Engineer Bootcamp

**Student:** Mahalakshmi
**Day:** 1
**Topic:** Python Fundamentals

---

# Objectives

By the end of Day 1, I learned how to:

* Write Python programs
* Store data using variables
* Work with different data types
* Take user input
* Make decisions using conditions
* Repeat tasks using loops
* Store multiple values using lists

---

# 1. Variables

Variables are used to store data.

Example:

```python
employee_name = "Mahalakshmi"
company = "Cognizant"
experience = 12
salary = 90000
```

### Variable Naming (PEP 8)

Use **snake_case**.

Correct

```python
employee_name
total_salary
current_role
```

Incorrect

```python
EmployeeName
employeeName
employee-name
```

---

# 2. Data Types

| Data Type        | Example         |
| ---------------- | --------------- |
| String (`str`)   | `"Python"`      |
| Integer (`int`)  | `10`            |
| Float (`float`)  | `3.14`          |
| Boolean (`bool`) | `True`, `False` |
| List (`list`)    | `[1,2,3]`       |

Check type:

```python
print(type(name))
```

---

# 3. print()

Display output.

```python
print("Hello AI")
```

---

# 4. f-Strings

Best way to combine variables and text.

Instead of:

```python
print("Name: " + employee_name)
```

Use:

```python
print(f"Name: {employee_name}")
```

Benefits

* Easier to read
* Cleaner
* Professional Python style

---

# 5. Comments

Single line comment

```python
# This is a comment
```

Comments help explain code.

---

# 6. Arithmetic Operators

| Operator | Meaning        |
| -------- | -------------- |
| +        | Addition       |
| -        | Subtraction    |
| *        | Multiplication |
| /        | Division       |
| //       | Floor Division |
| %        | Modulus        |
| **       | Power          |

Example

```python
a = 20
b = 5

print(a + b)
print(a ** b)
```

---

# 7. Comparison Operators

| Operator | Meaning               |
| -------- | --------------------- |
| ==       | Equal                 |
| !=       | Not Equal             |
| >        | Greater Than          |
| <        | Less Than             |
| >=       | Greater Than or Equal |
| <=       | Less Than or Equal    |

Example

```python
print(20 > 15)
```

Returns

```python
True
```

---

# 8. Logical Operators

## AND

Both conditions must be True.

```python
experience >= 10 and knows_python
```

Truth Table

| A     | B     | Result |
| ----- | ----- | ------ |
| True  | True  | True   |
| True  | False | False  |
| False | True  | False  |
| False | False | False  |

---

## OR

At least one condition must be True.

```python
salary > 100000 or experience > 10
```

---

## NOT

Reverses the Boolean value.

```python
not is_admin
```

---

# 9. User Input

```python
name = input("Enter your name: ")
```

Numbers require conversion.

```python
age = int(input("Enter age: "))
```

---

# 10. if Statement

```python
if age >= 18:
    print("Eligible")
```

---

# 11. if-else

```python
if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")
```

---

# 12. if-elif-else

```python
if marks >= 90:
    print("A")
elif marks >= 80:
    print("B")
elif marks >= 70:
    print("C")
else:
    print("Fail")
```

### Important

Python checks conditions **from top to bottom**.

Once one condition is True, the remaining `elif` and `else` blocks are skipped.

---

# 13. for Loop

Used when the number of iterations is known.

Example

```python
for i in range(5):
    print(i)
```

Output

```
0
1
2
3
4
```

---

# 14. range()

Three forms

```python
range(5)
```

Output

```
0 1 2 3 4
```

---

```python
range(2,7)
```

Output

```
2 3 4 5 6
```

---

```python
range(1,10,2)
```

Output

```
1 3 5 7 9
```

---

# 15. while Loop

Runs while a condition is True.

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

---

# Infinite Loop

Incorrect

```python
count = 1

while count <= 5:
    print(count)
```

Never forget to update the loop variable.

---

# 16. break

Stops the loop immediately.

```python
for i in range(10):
    if i == 5:
        break

    print(i)
```

---

# 17. continue

Skips the current iteration.

```python
for i in range(5):
    if i == 2:
        continue

    print(i)
```

---

# 18. Lists

Create a list

```python
skills = ["Python", "SQL", "Java"]
```

---

## Indexing

```python
skills[0]
```

Returns

```
Python
```

---

Negative Index

```python
skills[-1]
```

Returns

```
Java
```

---

Length

```python
len(skills)
```

Returns the number of items.

---

# List Operations

Append

```python
skills.append("Machine Learning")
```

Update

```python
skills[1] = "FastAPI"
```

Remove

```python
skills.remove("Java")
```

Pop

```python
skills.pop()
```

---

# Loop Through a List

```python
for skill in skills:
    print(skill)
```

---

# Python Shortcuts

Instead of

```python
total = total + i
```

Use

```python
total += i
```

Other shortcuts

```python
x -= 1
x *= 2
x /= 2
```

---

# Best Practices

✅ Use meaningful variable names

```python
employee_name
```

✅ Use `snake_case`

```python
total_salary
```

✅ Use f-strings

```python
print(f"Hello {name}")
```

✅ Avoid using built-in names like:

```python
sum
list
str
```

Instead use

```python
total
numbers
text
```

---

# Real AI Applications

These concepts are used in:

* Reading datasets
* Training Machine Learning models
* Processing images
* Processing text
* Chatbots
* AI Agents
* Data preprocessing

---

# Programs Completed

* Hello AI
* Employee Profile
* Arithmetic Operators
* Comparison Operators
* Logical Operators
* User Input
* Age Checker
* Grade Calculator
* AI Team Eligibility
* For Loops
* Countdown
* Sum of Numbers
* While Loop
* Password Checker
* Positive Number Validation
* Lists
* My Skills

---

# Key Takeaways

* Python uses **indentation** to define code blocks.
* `range()` starts at **0** by default and excludes the stop value.
* `for` loops are best when the number of iterations is known.
* `while` loops are best when the number of iterations is unknown.
* `break` exits a loop immediately.
* `continue` skips the current iteration.
* Lists are ordered, mutable collections.
* Use `append()` to add items to a list.
* Prefer `total` over `sum` as a variable name to avoid shadowing Python's built-in `sum()` function.
* Follow **PEP 8** naming conventions for clean, professional code.

---

# Day 1 Checklist

* ✅ Variables
* ✅ Data Types
* ✅ print()
* ✅ Comments
* ✅ f-Strings
* ✅ PEP 8 Naming
* ✅ Arithmetic Operators
* ✅ Comparison Operators
* ✅ Logical Operators
* ✅ User Input
* ✅ Type Conversion
* ✅ if / elif / else
* ✅ for Loops
* ✅ while Loops
* ✅ break
* ✅ continue
* ✅ Lists
* ✅ List Operations
* ✅ Looping Through Lists

---

# What's Next (Day 2)

* Functions
* Parameters
* Return Values
* Variable Scope
* Modules
* File Handling
* More Hands-on Exercises

---

## 📁 Suggested Folder Structure

```text
01-Python/
│
├── exercises/
├── notes/
│   └── Day1_Notes.md
├── datasets/
├── notebooks/
└── README.md
```

### 💡 One suggestion for our bootcamp

From **Day 2 onward**, I'll prepare the notes in a more professional format with:

* 📖 Clear explanations
* 💡 Tips and common mistakes
* 🎯 Interview questions
* 📝 Summary tables
* 🚀 AI Engineer insights
* ✅ End-of-day revision checklist

By the end of the bootcamp, you'll have a complete set of well-organized notes that you can use as a personal reference, for interview preparation, and even as documentation in your GitHub portfolio. I think that will be a valuable resource long after the bootcamp is finished.
