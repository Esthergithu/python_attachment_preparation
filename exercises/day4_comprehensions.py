#List comprehension
numbers = [5, 10, 15, 20, 25, 30]

#Square of every number
numbers = [5, 10, 15, 20, 25, 30]
squares = [number ** 2 for number in numbers]
print(squares)

#A list containing numbers greater that 15
numbers = [5, 10, 15, 20, 25, 30]
greater_than = [number for number in numbers if number > 15]
print(greater_than)

#Dictionary Comprehensions
students = ["Esther", "Mary", "John", "Grace"]
student_length = {
    student:len(student)
    for student in students}
print(student_length)

#Practical
employees = ["Esther", "Mary", "John", "Grace"]
first_letters = {employee : employee[0] for employee in employees}
print(first_letters)

#Topic 3 lambda functions
#A small anonymous function - a function without a conventional name
#Exercise
calculate_annual_salary = lambda monthly_salary: monthly_salary * 12
print(calculate_annual_salary(45000))

#Combining lambda with map() and filter()
#map() transforms every item
numbers = [5, 10, 15, 20, 25, 30]

result = list(filter(lambda number: number > 15, numbers))

print(result)

#filter() selects items that satisfy a condition
salaries = [20000, 35000, 45000, 25000, 60000]

result = list(filter(lambda salary: salary >= 35000, salaries))

print(result)

#Final practical exercise (Employee salary analysis)
employees = [
    {"name": "Esther", "salary": 45000},
    {"name": "Mary", "salary": 30000},
    {"name": "John", "salary": 55000},
    {"name": "Grace", "salary": 25000},
    {"name": "Peter", "salary": 60000}
]
#A list of all employee salaries
employee_salaries = [employee["salary"] for employee in employees]
print(employee_salaries)

#Use dictionary comprehension to create the names and salaries of the employees
employee_names_salaries = {employee["name"]:employee["salary"] for employee in employees}
print(employee_names_salaries)

#Increase sales by 10%
# Increase every employee salary by 10%
increased_salaries = list(
    map(lambda employee: employee["salary"] * 1.10, employees)
)

print(increased_salaries)

#Filtering employees earning atleast 40000
result = list(filter(lambda employee: employee["salary"] >= 40000, employees))
print(result)

#Filter only salaries
result = list(map(lambda employee:employee["salary"], filter(lambda employee: employee["salary"] <= 40000, employees)))
print(result)

#Final day 4 assessment
#Employee Data Analysis
employees = [
    {"name": "Esther", "salary": 45000},
    {"name": "Mary", "salary": 30000},
    {"name": "John", "salary": 55000},
    {"name": "Grace", "salary": 25000},
    {"name": "Peter", "salary": 60000}
]

#Extract all salaries using list comprehension
salaries = [employee["salary"] for employee in employees]
print(salaries)

#Use dictionary comprehension to create a name-salary dictionary
name_salary = {employee["name"]: employee["salary"] for employee in employees}
print(name_salary)

#Use map and lambda to increase every salary by 10%
result = list(map(lambda employee: employee["salary"] * 1.10, employees))
print(result)

#Employees earning atleast 40000
result = list(filter(lambda employee: employee["salary"] >= 40000, employees))
print(result)