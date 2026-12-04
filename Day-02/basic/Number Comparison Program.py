##2. Number Comparison Program
##Question: Write a Python program to accept two numbers from the user and compare them. Display
##whether the first number is greater than, less than or equal to the second number.
##Concepts to Use:
##• Variables
##• User input
##• Type conversion
##• Comparison operators (==, !=, >, <, >=, <=)
##• Boolean values (True, False)
##• print() function

print("Number Comparison Program")

a=float(input())
b=float(input())

if a>b:
    print(a,"is greater than",b)
elif b>a:
    print(b,"is greater than",a)
else:
    print(f"both {a}and{b} are equal")
    
