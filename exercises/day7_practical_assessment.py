#Employees records
employees = [
    {"name":"Esther", "department":"Data", "salary":45000},
    {"name":"Mary", "department":"IT", "salary":38000},
    {"name":"John", "department":"Finance", "salary":50000},
    {"name":"Grace", "department":"Data", "salary":42000},
    {"name":"Peter", "department":"IT", "salary":55000}
]

#Display employees information using a for loop
for employee in employees:
    print("Employee:", employee["name"], "|", "Department:", employee["department"])

#Filter employees by salary
for employee in employees:
    if employee["salary"] > 40000:
        print(employee["name"], "-" ,employee["salary"])

#Calculate the total salaries
total_salary = 0
for employee in employees:
    total_salary += employee["salary"]
print(f"The total salary is:  {total_salary}")

#Calculate the average salary
total_salary = 0
no_of_employees = 0

for employee in employees:
    total_salary += employee["salary"]
    no_of_employees += 1

average_salary = total_salary/ no_of_employees
print(f"The average salary is: {average_salary}")

#Find unique departments
unique_departments = {employee["department"] for employee in employees}

print(unique_departments)

#Update an employee's salary
for employee in employees:
    if employee["name"] == "Mary":
        employee["salary"] = 42000
        print(f"Updated {employee['name']}'s salary to {employee['salary']}")

#Create a json file
import json
employees = [
    {"name":"Esther", "department":"Data", "salary":45000},
    {"name":"Mary", "department":"IT", "salary":42000},
    {"name":"John", "department":"Finance", "salary":50000},
    {"name":"Grace", "department":"Data", "salary":42000},
    {"name":"Peter", "department":"IT", "salary":55000}
]

with open("employee_records.json", "w") as file:
    json.dump(employees, file, indent = 4)

print("The JSON file has been created successfully!")

#Read the json file
with open("employee_records.json", "r") as file:
    employee_records = json.load(file)

for employee in employee_records:
    if employee["name"] == "Mary":
        print("Name:", employee["name"])
        print("Salary:", employee["salary"])

        print(employee_records)


