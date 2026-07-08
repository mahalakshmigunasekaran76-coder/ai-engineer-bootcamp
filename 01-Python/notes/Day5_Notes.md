Create:

Day5_Notes.md

Copy:

# Day 5 - Python JSON & File Handling Notes

## Topics Covered

- File Handling
- Reading and Writing Files
- JSON Introduction
- json.dump()
- json.load()
- Lists and Dictionaries with JSON
- Building a Data Management Application


---

# 1. File Handling

Python allows us to store data permanently using files.

Without files:

```
Program starts
      |
      ↓
Data stored in memory
      |
      ↓
Program ends
      |
      ↓
Data lost
```

With files:

```
Python Program
       |
       ↓
File Storage
       |
       ↓
Data persists
```


---

# 2. File Modes

| Mode | Purpose |
|---|---|
| r | Read file |
| w | Write file |
| a | Append data |


Example:

```python
with open("data.txt","w") as file:
    file.write("Python")
```


---

# 3. Why use with open()?

Example:

```python
with open("file.txt","r") as file:
    data = file.read()
```

Advantages:

- Automatically closes file
- Prevents resource issues
- Recommended Python practice


---

# 4. JSON

JSON:

JavaScript Object Notation

Used for:

- Data exchange
- APIs
- Configuration files
- Application storage


Example JSON:

```json
{
    "name":"Maha",
    "company":"Cognizant"
}
```


---

# 5. json.dump()

Purpose:

Convert Python object → JSON file


Example:

```python
import json

employee = {
    "name":"Maha"
}

with open("employee.json","w") as file:
    json.dump(employee,file)
```


Flow:

```
Python Dictionary
        |
        |
   json.dump()
        |
        ↓
    JSON File
```


---

# 6. json.load()

Purpose:

Convert JSON file → Python object


Example:

```python
with open("employee.json","r") as file:
    employee = json.load(file)
```


Flow:

```
JSON File
     |
     |
 json.load()
     |
     ↓
Python Dictionary
```


---

# 7. dump vs dumps

| Function | Conversion |
|-|-|
| dump() | Dictionary → JSON File |
| dumps() | Dictionary → JSON String |


Example:

```python
json.dumps(employee)
```

returns:

```python
str
```


---

# 8. load vs loads

| Function | Conversion |
|-|-|
| load() | JSON File → Dictionary |
| loads() | JSON String → Dictionary |


---

# 9. Python Data Modeling


Employee System:

```
Employees

(List)

   |
   |
   ↓

Employee

(Dictionary)

   |
   |
   ↓

Skills

(List)
```


Example:

```python
employees = [

{
"name":"Maha",
"company":"Cognizant",
"skills":[
"Python",
"SQL"
]
}

]
```


---

# Day 5 Mini Project

## Employee JSON Data Manager


Features:

✅ Add multiple employees

✅ Store employee information

✅ Store skills

✅ Save data into JSON

✅ Read JSON data

✅ Display employee report

✅ Identify AI-ready employees

✅ Identify senior employees


---

# Key Learnings

## List

Used for multiple employees:

```python
employees=[]
```


## Dictionary

Used for employee details:

```python
employee={
"name":"Maha",
"company":"Cognizant"
}
```


## Nested Data

Employee:

```
Dictionary
    |
    └── Skills List
```


---

# Interview Questions


## Why use a list for employees?

Answer:

A list stores multiple employee records.


## Why use dictionary for employees?

Answer:

Dictionary stores employee attributes using key-value pairs.


## Why store skills as list?

Answer:

Because one employee can have multiple skills.


## Difference between dump and load?

dump:

Python → JSON file

load:

JSON file → Python


---

# Day 5 Completed Successfully 🚀