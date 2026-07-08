Create:

Day5_Project_README.md

Copy:

# Employee JSON Data Manager

## Project Overview

A Python-based employee management application that collects employee information, stores data using Python data structures, saves data into JSON format, and performs analysis.


---

## Technologies Used

- Python
- JSON
- File Handling
- Lists
- Dictionaries


---

## Features

### Employee Management

- Add multiple employees
- Store employee details
- Store multiple skills


### JSON Persistence

The application saves employee information into:

```
employees.json
```


Using:

```python
json.dump()
```


The application reads data using:

```python
json.load()
```


---

## Data Structure


```
Employees

List

 |

 └── Employee

      Dictionary

          |

          └── Skills

              List

```


---

## Sample Employee Record


```json
{
"name":"Mahalakshmi",
"company":"Cognizant",
"role":"Team Lead",
"experience":12,
"skills":[
"Python",
"SQL"
]
}
```


---

## Analysis Features


### AI Ready Employees

Checks whether employee has Python skill.


Example:

```
Mahalakshmi
```


---

### Senior Employees

Identifies employees with:

```
Experience >= 10 years
```


---

## How to Run


Navigate to:

```
mini-projects
```


Run:

```bash
python day5_employee_json_manager.py
```


---

## Project Output


Example:

```
EMPLOYEE REPORT

Name       : Mahalakshmi
Company    : Cognizant
Role       : Team Lead
Experience : 12 years

Skills:
- Python
- Java


AI READY EMPLOYEES

Mahalakshmi


SENIOR EMPLOYEES

Mahalakshmi - 12 years
```


---

## Skills Demonstrated

- Python Programming
- Data Modeling
- JSON Handling
- File Persistence
- Problem Solving


---

## Future Enhancements

- Add database storage
- Add API support
- Add user authentication
- Build web interface
- Deploy as cloud application


---

## Author

Mahalakshmi

AI Engineer Bootcamp Journey