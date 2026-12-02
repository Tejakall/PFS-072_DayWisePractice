##4. Shopping Bill Generator
##Question: Write a Python program to generate a shopping bill for five products. Accept the product 
##names, quantities and prices from the user. Calculate the individual product costs and display the final 
##bill amount.
##Concepts to Use:
##• Variables
##• Strings and numeric data types
##• input() function
##• Type conversion
##• Arithmetic operators
##• Multiplication and addition
##• Output formatting

print("Shopping Bill Generator")

p1 = input("p1:")
p1_quantities = int(input("p1_quantity:"))
p1_price = int(input("p1_price:"))
p1_productcost = p1_quantities * p1_price

p2 = input("p2:")
p2_quantities = int(input("p2_quantity:"))
p2_price = int(input("p2_price:"))
p2_productcost = p2_quantities * p2_price

p3 = input("p3:")
p3_quantities = int(input("p3_quantity:"))
p3_price = int(input("p3_price:"))
p3_productcost = p3_quantities * p3_price

p4 = input("p4:")
p4_quantities = int(input("p4_quantity:"))
p4_price = int(input("p4_price:"))
p4_productcost = p4_quantities * p4_price

p5 = input("p5:")
p5_quantities = int(input("p5_quantity:"))
p5_price = int(input("p5_price:"))
p5_productcost = p5_quantities * p5_price

final_bill = p1_productcost+p2_productcost+p3_productcost+p4_productcost+p5_productcost

print("Prices of the products")
print("Price of product_1:",p1_productcost)
print("Price of product_2:",p2_productcost)
print("Price of product_3:",p3_productcost)
print("Price of product_4:",p4_productcost)
print("Price of product_5:",p5_productcost)
print("Final all products prices:",final_bill)





















##5. Employee Salary Calculator
##Question: Write a Python program to collect employee ID, name, department and basic salary. Calculate 
##HRA (20% of basic salary), DA (10% of basic salary) and gross salary. Display the complete employee 
##salary details.
##Concepts to Use:
##• Variables
##• Integer, float and string data types
##• User input
##• Type conversion
##• Arithmetic operators
##• Percentage calculations
##• Output formatting

print("Details of the Employee")
print("-------------------------")
emp_id = int(input("Emp_id:"))
emp_name = input("Emp_name:")
department = input("Department:")
salary = int(input("Emp_salary:"))

hra = salary * 20 / 100
da = salary * 10 / 100

gross_salary = salary + hra + da

print(f"Employee_id:{emp_id}")
print(f"Employee_name:{emp_name}")
print(f"Department:{department}")
print(f"Salary:{salary}")
print(f"HRA:{salary}")
print(f"DA:{da}")
print(f"Gross_salary:{gross_salary}")


















##6. Procedural vs Object-Oriented Programming
##Question: Write two Python programs to calculate the area of a rectangle.
##• Program 1: Use a procedural programming approach.
##• Program 2: Use an object-oriented programming approach.
##Compare both programs and explain how the code is organized.
##Concepts to Use:
##• Variables
##• User-defined functions
##• Function calling
##• Classes and objects
##• Attributes
##• Methods
##• Procedural programming
##• Object-oriented programming

print("========== RECTANGLE AREA CALCULATOR ==========")

##def calculate_area(length, width):
##    area = length * width
##    return area


length = float(input("Enter Rectangle Length: "))
width = float(input("Enter Rectangle Width: "))
calculate_area = length*width



print("---------------------------------------")
print("Length:", length)
print("Width:", width)
print("Area of Rectangle:",calculate_area )
print("---------------------------------------")








































