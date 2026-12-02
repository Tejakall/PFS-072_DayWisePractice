##9. Employee Salary System – Procedural vs OOP
##Question: Create two separate Python programs to calculate employee salaries.
##• Program 1: Calculate employee salary using procedural programming.
##• Program 2: Calculate employee salary using object-oriented programming.
##Compare both implementations based on code organization, reusability and memory allocation 
##concepts.
##Concepts to Use:
##• Variables and data types
##• User-defined functions
##• Function arguments
##• Classes and objects
##• Constructors
##• Instance attributes
##• Methods
##• Code reusability
##• Procedural vs OOP memory allocation concepts



print("========== EMPLOYEE SALARY SYSTEM ==========")

# User-defined Function
def calculate_salary(basic_salary):
    hra = basic_salary * 20 / 100
    da = basic_salary * 10 / 100
    gross_salary = basic_salary + hra + da

    return hra, da, gross_salary


# Accept Employee Details
emp_id = int(input("Enter Employee ID: "))
name = input("Enter Employee Name: ")
department = input("Enter Employee Department: ")
basic_salary = float(input("Enter Basic Salary: "))


# Function Calling
hra, da, gross = calculate_salary(basic_salary)


# Display Employee Details
print("\n========== EMPLOYEE SALARY DETAILS ==========")

print("Employee ID   :", emp_id)
print("Employee Name :", name)
print("Department    :", department)
print("Basic Salary  : Rs.", basic_salary)
print("HRA (20%)     : Rs.", hra)
print("DA (10%)      : Rs.", da)

print("---------------------------------------------")
print("Gross Salary  : Rs.", gross)
print("---------------------------------------------")
