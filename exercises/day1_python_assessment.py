print("My attatchment preparation journey starts today!")
#Exercise 1 variables and data types

name = "Esther"
monthly_salary = 30000
rent = 8000
food = 5000
transport = 3000
internet = 1500
savings = 2000
bonus = 5000

#Total expenses
total_income = monthly_salary + bonus
total_expenses = rent + food + transport + internet
balance_before_savings = total_income - total_expenses
balance_after_savings = balance_before_savings - savings

print("Name:", name)
print("Total Expenses:",total_expenses)
print("Balance before savings:",balance_before_savings)
print("Balance after savings:", balance_after_savings)

print(type(monthly_salary))

#CONDITIONAL STATEMENTS
monthly_salary = 30000
total_expenses = 30000

if total_expenses > monthly_salary:
    print("Overspending")
elif total_expenses == monthly_salary:
    print("Break-even")
else:
    print("You have financial surplus!")

#EXERCISE 4: LOGICAL OPERATORS
salary = 30000
savings = 2000

if salary >= 30000 and savings >= 3000:
    print("Eligible for savings programme")
else:
    print("Not eligible")

#EXERCISE 5: FOR LOOPS IN PYTHON
expenses = [2000, 3500, 1500, 4000, 2500]
for expense in expenses:
    print("Expense:", expense)

#Calculate total expenses
total = 0
for expense in expenses:
    total = total + expense
    print(total)
print("Total expenses:", total)

#Exercise 7: WHILE LOOPS
count = 1

while count <= 10:
    print(count)
    count = count + 1
#A spending practical
balance = 9000

while balance >= 2000:
    balance = balance - 2000
    print("Remaining balance:", balance)
print("You have spent all your money!")

#Functions
def greet_user():
    print("Welcome to python Esther!")
    print("Your python journey continues")
greet_user()

#Calculating savings
def calculate_savings(income, expenses):
    savings = income - expenses
    return savings

result = calculate_savings(40000, 25000)

print("Remaining savings:", result)

#A function that evaluates savings
def calculate_savings(income, expenses):
    savings = income - expenses
    return savings

result = calculate_savings(40000,25000)
print("Remaining savings:", result)

if result >= 10000:
    print("Good savings!")
else:
    print("Try saving more")

# Calculating taxes
def calculate_tax(income, tax_rate = 0.10):
    tax = income * tax_rate
    return tax
print(calculate_tax(30000))
print(calculate_tax(30000,0.15))



#Building a simple financial calculator
#Function1: Calculate total expenses
def calculate_expenses(rent, food, transport):
    total = rent + food + transport
    return total

#Function2: Calculating remaining balance
def calculate_balance(income, expenses):
    balance = income - expenses
    return balance

#Function3: Evaluate Financial position
def evaluate_balance(balance):
    if balance >= 10000:
        return "Good financial position"
    elif balance > 0:
        return "Limited Financial surplus"
    else:
        return "Overspending"

# Calling the function
expenses = calculate_expenses(8000, 5000, 3000)
balance = calculate_balance(30000, expenses)
status = evaluate_balance(balance)

print("Total expenses:", expenses)
print("Remaining balance:", balance)
print("Financial status:", status)


#Practical exercises
#Function 1: Calculate_total_expenses
def calculate_total_expenses(rent, food, transport, internet):
    total = rent + food + transport + internet
    return total

#Function 2: calculate_balance
def calculate_balance(income, expenses):
    balance = income - expenses
    return balance

#Function 3: evaluate balance
def evaluate_balance(balance):
    if balance >= 10000:
        return "Good financial position!"
    elif balance < 10000:
        return "Limited financial surplus"
    else:
        return "Overspending"

#Calling the functions
expenses = calculate_total_expenses(8000, 5000, 3000, 1500)
balance = calculate_balance(35000, expenses)
status = evaluate_balance(balance)

print("Total expenses:", expenses)
print("Remaining balance:", balance)
print("Financial status:", status)

# EXERCISE 10: PYTHON LISTS

expenses = [8000, 5000, 3000, 1500]

print("All expenses:", expenses)

print("First expense:", expenses[0])

print("Last expense:", expenses[-1])

expenses.append(2500)

print("Updated expenses:", expenses)


#Practical Exercise
monthly_expenses = [8000, 5000, 3000, 1500]

#Adding a number
monthly_expenses.append(2500)
#Inserting a number
monthly_expenses.insert(1, 6000)
#Removing an item
monthly_expenses.pop(2)
#Sorting the list in an ascending order
monthly_expenses.sort()
print(sum(monthly_expenses))
print(len(monthly_expenses))


# EXERCISE 11: PYTHON TUPLES

monthly_income = (30000, 35000, 40000, 45000)

print("Monthly income:", monthly_income)

print("First month:", monthly_income[0])

print("Last month:", monthly_income[-1])

print("Number of records:", len(monthly_income))

print("Total income:", sum(monthly_income))

#PYTHON SETS
customers_january = {101, 102, 103, 104}
customers_february = {103, 104, 105, 106}

#Find all unique customers
all_customers = customers_january | customers_january

#Find returning customers
returning_customers = customers_january & customers_february

#Find January only clients
January_only = customers_january - customers_february

print("All customers:", all_customers)
print("Returning customers:", returning_customers)
print("January only:", January_only)


#Creating dictionaries
employees = {
    "name":"Esther",
    "age":24,
    "department":"Data_Analytics",
    "salary":35000,
}
employees["position"] = "Data_Analytics_Intern"
employees["salary"] = 40000

print("Employee's name:", employees["name"])
print("Employee's salary:", employees["salary"])
print("Dictionary keys:", employees.keys())
print("Dictionary values:", employees.values())


#Section C Revision
#A list of three employee dictionaries
employee = {
    "employee1" : {
    "name":"Esther",
        "department":"data",
        "salary": 35000
    },

    "employee2":{
         "name":"Mary",
            "department":"IT",
            "salary": 40000

    },
    "employee3":{
         "name":"John",
            "department":"data",
            "salary":30000

    }
    
}
print(employee ["employee1"])
employee["employee2"].update({"salary":45000})
print(employee ["employee2"])

departments = {details["department"] for details in employee.values()}

print("Unique departments:", departments)

#Sum of all the employees salaries
total_salaries = sum(details["salary"] for details in employee.values())
print("Total salaries:", total_salaries)


#A list of dictionaries
employees = [
    {"name": "Esther", "department": "data", "salary": 35000},
    {"name": "Mary", "department": "IT", "salary": 40000},
    {"name": "John", "department": "data", "salary": 30000}
]

#Print Esther's name
print(employees[0]["name"])
#Update Mary's salary to 45000
employees[1].update({"salary":45000})
print(employees[1])
#Find unique departments
departments = set()

for details in employees:
    departments.add(details["department"])

print("Unique departments:", departments)

#Finding total salaries
total_salaries = 0

for details in employees:
    total_salaries += details["salary"]

print("Total salaries:", total_salaries)