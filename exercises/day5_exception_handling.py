#Understanding try and except
income = 50000
expenses = 0

try:
    balance = income / expenses
    print(balance)

except:
    print("Something went wrong. Check your expenses.")

#Instead of using a general except, we can specify the type of error we expect.
income = 50000
expenses = 0

try:
    balance = income / expenses
    print(balance)

except ZeroDivisionError:
    print("Expenses cannot be zero.")

#A program that asks their employee to enter their salary
try:
    salary = int(input("Enter your salary: "))
    print("Your salary is:", salary)

except ValueError:
    print("Please enter a valid number.")

#Practical Exercise
try:
    monthly_income = float(input("Enter your monthly_income: "))
    print("Your monthly income is:", monthly_income)

    monthly_expense = float(input("Enter your monthly_expense: "))
    print("Your monthly expense is:", monthly_expense)

    remaining_balance = monthly_income - monthly_expense
    print("Your balance is:", remaining_balance)

except ValueError:
    print("Please enter a valid number.")

#else and finally
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input!")

else:
    print("Your number is:", number)

finally:
    print("Programme execution completed.")

#Handling multiple exceptions
#Exercise
try:
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter a number: "))

    division = num1/num2
    print(division)

except ValueError:
    print("Enter valid numbers.")

except ZeroDivisionError:
    print("You cannot divide by zero!")

#Using raise
try:
    monthly_income = float(input("Enter your monthly_income: "))

    if monthly_income < 0:
        raise ValueError("Income cannot be negative!")

    print("Your monthly_income is:", monthly_income)

except ValueError as error:
    print("Please enter a valid, non-negative income.")

#Debugging - identifying, understanding and correcting errors in a programme
try:
    monthly_income = float(input("Enter monthly income: "))
    monthly_expenses = float(input("Enter monthly expenses: "))

    if monthly_income < 0:
        raise ValueError("Income cannot be negative.")
    if monthly_expenses < 0:
        raise ValueError("Expenses cannot be negative.")

    balance = monthly_income - monthly_expenses

    print("Remaining balance:", balance)

except ValueError:
    print("Please enter valid amounts.")

#Practical Assessment
try:
    monthly_income = float(input("Enter your monthly income: "))
    monthly_expenses = float(input("Enter your monthly expenses: "))

    if monthly_income < 0:
        raise ValueError("Income cannot be negative!")
    if monthly_expenses < 0:
        raise ValueError("Expenses cannot be negative!")

    remaining_balance = monthly_income - monthly_expenses
    print("Remaining balance:", balance)

except ValueError:
    print("Please enter valid amounts.")

else:
    print("Your balance is:", balance)

finally:
    print("Programme execution completed.")






