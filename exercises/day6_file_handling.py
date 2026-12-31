#Writing a file
with open("student.txt", "w") as file:
    file.write("Name: Esther\n")
    file.write("Course: Data Science\n")
    file.write("University: KCA University\n")
print("Student information has been saved successfully!")

# Reading information from a file

with open("student.txt", "r") as file:
    content = file.read()

print(content)

#Appending information
with open("student.txt", "a") as file:
    file.write("Year: 3\n")

# Read updated information
with open("student.txt", "r") as file:
    content = file.read()

print(content)

import csv

with open("employees.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Department", "Salary"])
    writer.writerow(["Esther", "Data", 45000])
    writer.writerow(["Mary", "IT", 38000])
    writer.writerow(["John", "Finance", 50000])

print("CSV file created successfully!")

#Using writerows()
#
#Reading csv files
import csv

with open("employees.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

#Practical challenge
#Read the csv file
import csv
with open("employees.csv", "r") as file:
    reader = csv.reader(file)

    #Skips the header
    next(reader)

    for row in reader:
        name = row[0]
        salary = int(row[2])
        print(row[0])

        print("Employee:", name)
        print("Salary:", salary)
        print("----------------")

#Practical challenge 2
with open("employees.csv", "r") as file:
    reader = csv.reader(file)

    #Skips the header
    next(reader)

    total_salary = 0
    count = 0

    for row in reader:
        salary = int(row[2])
        total_salary += salary
        count += 1

    average_salary = total_salary/count

    print("Total salary:", total_salary)
    print("Average salary:", round(average_salary, 2))


#Creating a Json file
import json

student = {
    "name": "Esther",
    "course": "Data Science",
    "salary": 45000,
    "university": "KCA University"
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("JSON file created successfully!")

#Reading a JSON file

import json

with open("student.json", "r") as file:
    student = json.load(file)

print(student)
print(student["name"])
print(student["course"])

#Final practical assessment
import json

employee_records = {
    "name":"Esther",
    "department": "data_science",
    "salary" : 45000
}
with open("employee_records.json", "w") as file:
    json.dump(employee_records, file, indent = 4)

print("The JSON file has been created successfully!")

#Reading the json file
import json

with open("employee_records.json", "r") as file:
    employee_records = json.load(file)

print(employee_records)
print("name:", employee_records["name"])
print("department:", employee_records["department"])
print("salary:", employee_records["salary"])