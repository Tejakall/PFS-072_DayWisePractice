##10. Employee Management Mini Application
##Question: Develop an employee management application using OOP. Create an Employee class with 
##employee ID, name, department and salary attributes.
##The application should perform the following operations:
##• Store employee details.
##• Display employee information.
##• Calculate annual salary.
##• Update employee salary.
##• Display updated employee information.
##Concepts to Use:
##• Classes and objects
##• Constructors (__init__)
##• Instance variables
##• Instance methods
##• Object creation
##• Method calling
##• Arithmetic operators
##• Updating object attributes


print("========== EMPLOYEE MANAGEMENT SYSTEM ==========")

# Creating a Class
class Employee:

    # Constructor
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    # Method to Display Employee Details
    def display_details(self):
        print("\n========== EMPLOYEE DETAILS ==========")
        print("Employee ID :", self.emp_id)
        print("Employee Name:", self.name)
        print("Department  :", self.department)
        print("Monthly Salary: Rs.", self.salary)

    # Method to Calculate Annual Salary
    def calculate_annual_salary(self):
        annual_salary = self.salary * 12
        return annual_salary

    # Method to Update Employee Salary
    def update_salary(self, new_salary):
        self.salary = new_salary
        print("\nSalary Updated Successfully!")

    # Method to Display Updated Details
    def display_updated_details(self):
        print("\n========== UPDATED EMPLOYEE DETAILS ==========")
        print("Employee ID :", self.emp_id)
        print("Employee Name:", self.name)
        print("Department  :", self.department)
        print("Monthly Salary: Rs.", self.salary)
        print("Annual Salary : Rs.", self.calculate_annual_salary())


# Accept Employee Details
emp_id = int(input("Enter Employee ID: "))
name = input("Enter Employee Name: ")
department = input("Enter Employee Department: ")
salary = float(input("Enter Monthly Salary: "))


# Creating an Object
e1 = Employee(emp_id, name, department, salary)


# Display Original Employee Details
e1.display_details()


# Calculate Annual Salary
annual = e1.calculate_annual_salary()

print("Annual Salary: Rs.", annual)


# Update Employee Salary
new_salary = float(input("\nEnter New Monthly Salary: "))

e1.update_salary(new_salary)


# Display Updated Employee Details
e1.display_updated_details()
