##4. Student Eligibility Checker
##Question: Write a Python program to check whether a student is eligible for a scholarship.
##Conditions:
##• Student age must be between 18 and 25.
##• Student percentage must be greater than or equal to 85.
##• Family annual income must be less than ₹3,00,000.
##Display whether the student is eligible or not.
##Concepts to Use:
##• Variables
##• User input
##• Type conversion
##• Comparison operators
##• Logical operators (and, or, not)
##• Boolean expressions
##• print() function

print("Student Eligibility Checker")

a=int(input("Enter Age:"))
p=float(input("Enter Percentage:"))
f=float(input("Enter FamilyIncome:"))
if a>18 and a<25 and p>=85 and f<300000:
    print("Student is eligible for scholarship")
else:
    print("Student is not eligible for scholarship")
    
        
    
    
