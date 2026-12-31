#First dictionary task
student = {
    "name": "Esther",
    "course": "Data Science",
    "university": "KCA University",
    "year": 3
}
#Adding age
student["age"] = 24
print(student)
#Removing age
print(student.pop("age"))
print(student)

#Dictionary revision
student = {
    "name": "Esther",
    "course": "Data Science",
    "university": "KCA University",
    "year": 3
}
print(student.keys())
print(student.values())
print(student.items())

#How to get a students name alongside their course
for key, value in student.items():
    print(key, ":", value)

#Nested dictionaries
students = {
    "student1": {
        "name": "Esther",
        "course": "Data Science",
        "year": 3
    },
    "student2": {
        "name": "Mary",
        "course": "Computer Science",
        "year": 2
    }
}
#Print Mary's course
print(students["student2"]["course"])

#Esther's year of study
print(students["student1"]["year"])

#Updating Mary's year of study
students["student2"].update({"year" : 3})
print(students["student2"])

#Adding a new student
students["student3"] = {
    "name":"john",
    "course":"statistics",
    "year": 1
}
print(students)

#students.pop("student4")
#print(students)

#Deleting Mary's records
print(students.pop("students", "students not found"))

#Working with lists of dictionaries
employees = [
    {"name": "Esther", "department": "Data", "salary": 35000},
    {"name": "Mary", "department": "IT", "salary": 45000},
    {"name": "John", "department": "Data", "salary": 30000},
    {"name": "Peter", "department": "Finance", "salary": 50000}
]
#Printing the names of all the employees and their salaries
for employee in employees:
    #print(employee["name"], employee["salary"])
    if employee["salary"] > 40000:
        print(employee["name"], employee["salary"])
#Checking out employees by department
for employee in employees:
    if employee["department"] == "Data" or employee["department"] == "IT":
        print(employee["name"],employee["department"], employee["salary"])

#A practical report
total_salary = 0
for employee in employees:
    if employee["salary"] > 40000:
        print(employee["name"], employee["salary"])
        total_salary += (employee["salary"])
print("Total salaries:", total_salary)

#Calculate the average salary of all employees
total_salary = 0
no_of_employees = 0

for employee in employees:
    total_salary += (employee["salary"])
    no_of_employees += 1
average_total_salary = total_salary/no_of_employees

print("Number of employees:", no_of_employees)
print("Total salaries:", total_salary)
print("Average salary:", average_total_salary)

#Final practical assessment
#Employee Management System
employees = [
    {"name": "Esther", "department": "Data", "salary": 35000},
    {"name": "Mary", "department": "IT", "salary": 45000},
    {"name": "John", "department": "Data", "salary": 30000},
    {"name": "Peter", "department": "Finance", "salary": 50000},
    {"name": "Grace", "department": "IT", "salary": 38000}
]
#All employee names and their departments
#Print all the employees names and their departments
for employee in employees:
    print(employee["name"], employee["department"])

#Find and print employees earning more that 40000
for employee in employees:
    if employee["salary"] > 40000:
        print(employee["name"], employee["department"], employee["salary"])

#Update Mary's salary to 48000
employees[1]["salary"] = 48000
print(employees[1]["salary"])


#Total salary expenditure for all employees
total_salary = 0

for employee in employees:
    total_salary += employee["salary"]
print("Total Salary:", total_salary)

#Average salary for all employees
total_salary = 0
no_of_employees = 0

for employee in employees:
    total_salary += employee["salary"]
    no_of_employees +=1
average_total_salary = total_salary/no_of_employees

print("Number of employees:", no_of_employees)
print("Total salaries:", total_salary)
print("Average salary:", average_total_salary)

#Identify and print unique departments
departments = {employee["department"] for employee in employees}

print("Unique departments:", departments)

#Employee with the highest salary

highest_paid = employees[0]  

for employee in employees:
    if employee["salary"] > highest_paid["salary"]:
        highest_paid = employee

print(highest_paid["name"], highest_paid["salary"], highest_paid["department"])



