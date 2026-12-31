#Exercise 1(Multiple Parameters)
def calculate_monthly_expenses(rent, food, transport, internet):
    total_expenses = rent + food + transport + internet
    return total_expenses

result = calculate_monthly_expenses(8000, 6000, 3000, 1500)
print(result)

#Exercise 2(Using key word paramenters)
def calculate_monthly_expenses(rent, food, transport, internet):
    total_expenses = rent + food + transport + internet
    return total_expenses
result = calculate_monthly_expenses(
    rent = 12000,
    food = 7000,
    transport = 2500,
    internet = 1500
)
print(result)

#Exercise 3 (Default Paramenters)
def calculate_tax(income, tax_rate=0.10):
    tax = income * tax_rate
    return tax

print(calculate_tax(60000))
print(calculate_tax(60000, 0.05))

#Exercise 4 Practical exercise
def calculate_employee_net_salary(basic_salary, allowance, deductions):
    gross_salary = basic_salary + allowance
    net_salary = gross_salary - deductions
    return net_salary
net_salary = calculate_employee_net_salary(40000, 8000, 5000)
print(net_salary)

#Functions calling each other
def calculate_total(price, quantity):
    return price * quantity


def calculate_discount(total):
    return total * 0.10


def final_amount(price, quantity):
    total = calculate_total(price, quantity)
    discount = calculate_discount(total)
    return total - discount


result = final_amount(2000, 3)
print(result)

#Final practical challenge
def calculate_subtotal(price, quantity):
    return price * quantity

def calculate_discount(subtotal):
    return subtotal * 0.10

def calculate_final_amount(price, quantity):
     total = calculate_subtotal(price, quantity)
     discount = calculate_discount(total)
     return total - discount

result = calculate_final_amount(3500, 4)
print(result)

#Python Assessment
#Creating an employee salary calculator
def calculate_gross_salary(basic_salary, allowance):
    gross_salary = basic_salary + allowance
    return gross_salary

def calculate_tax(gross_salary, tax_rate=0.10):
    tax = gross_salary * tax_rate
    return tax

def calculate_net_salary(basic_salary, allowance, tax_rate=0.10):
    gross_salary = calculate_gross_salary(basic_salary, allowance)
    tax = calculate_tax(gross_salary, tax_rate)

    net_salary = gross_salary - tax
    return gross_salary, tax, net_salary


gross, tax, net = calculate_net_salary(45000, 5000, tax_rate=0.10)

print("Gross salary:", gross)
print("Tax:", tax)
print("Net salary:", net)


