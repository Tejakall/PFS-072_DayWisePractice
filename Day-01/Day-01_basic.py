##1. Student Information Display
##Question: Write a Python program to display your name, age, qualification, college name and city using 
##separate print statements.
##Concepts to Use:
##• Python program structure
##• print() function
##• String literals
##• Multiple print statements

name = "Sai Teja Kalluri"
age = 21
qualification = "B-Tech"
college_name = "Malla Reddy University"
city = "Hyderabad"
print(f"My name is {name} age {age} and qualification was {qualification} my college is {college_name} located in {city}.")





##2. Student Marks Calculator
##Question: Write a Python program to calculate the total marks and average marks of a student in five 
##subjects. Display the student name, individual subject marks, total marks and average marks.
##Concepts to Use:
##• Variables
##• Integer and float data types
##• input() function
##• Type conversion using int() and float()
##• Arithmetic operators
##• print() function


print("STUDENT MARKS CALCULATOR")
print("-------------------------------")


name = input("Enter Student Name: ")
s1 = int(input("Enter Subject 1 Marks: "))
s2 = int(input("Enter Subject 2 Marks: "))
s3 = int(input("Enter Subject 3 Marks: "))
s4 = int(input("Enter Subject 4 Marks: "))
s5 = int(input("Enter Subject 5 Marks: "))

total = s1 + s2 + s3 + s4 + s5

average = total / 5

print("\n------ STUDENT MARKS REPORT ------")
print("Student Name:", name)
print("Subject 1:", s1)
print("Subject 2:", s2)
print("Subject 3:", s3)
print("Subject 4:", s4)
print("Subject 5:", s5)
print("Total Marks:", total)
print("Average Marks:", average)



##3. Personal Profile Generator
##Question: Write a Python program to collect personal details from a user and display them in a properly 
##formatted profile.
##Concepts to Use:
##• Variables
##• String data type
##• input() function
##• String concatenation
##• print() function
##• Basic output formatting

print("Personal profile generator")
name = input("Enter User Name:")
age = input("Enter the age: ")
gender = input("Enter Your Gender: ")
qualification = input("Enter Your Qualification: ")
college = input("Enter Your College Name: ")
branch = input("Enter Your Branch: ")
city = input("Enter Your City: ")
email = input("Enter Your Email: ")
phone = input("Enter Your Phone Number: ")
hobby = input("Enter Your Hobby: ")
print("-----------------------------------------------")
print("Name          : " + name)
print("Age           : " + age)
print("Gender        : " + gender)
print("Qualification : " + qualification)
print("College       : " + college)
print("Branch        : " + branch)
print("City          : " + city)
print("Email         : " + email)
print("Phone Number  : " + phone)
print("Hobby         : " + hobby)






















