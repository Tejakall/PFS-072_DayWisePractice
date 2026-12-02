##8. Student Management System Using OOP
##Question: Design a student management application using classes and objects. Store student ID, name, 
##course and marks. Create methods to register a student, display student details and calculate total and 
##average marks.
##Concepts to Use:
##• Classes
##• Objects
##• Attributes
##• Instance methods
##• Constructors (__init__)
##• Instance variables
##• Arithmetic operators
##• Object creation and method calling



print("========== STUDENT MANAGEMENT SYSTEM ==========")

# Creating a Class
class Student:

    # Constructor
    def __init__(self, student_id, name, course, m1, m2, m3, m4, m5):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
        self.m4 = m4
        self.m5 = m5

    # Method to Register Student
    def register_student(self):
        print("\nStudent Registered Successfully!")

    # Method to Calculate Total Marks
    def calculate_total(self):
        total = self.m1 + self.m2 + self.m3 + self.m4 + self.m5
        return total

    # Method to Calculate Average Marks
    def calculate_average(self):
        average = self.calculate_total() / 5
        return average

    # Method to Display Student Details
    def display_details(self):
        print("\n========== STUDENT DETAILS ==========")
        print("Student ID :", self.student_id)
        print("Student Name:", self.name)
        print("Course     :", self.course)

        print("\n---------- SUBJECT MARKS ----------")
        print("Subject 1:", self.m1)
        print("Subject 2:", self.m2)
        print("Subject 3:", self.m3)
        print("Subject 4:", self.m4)
        print("Subject 5:", self.m5)

        print("-----------------------------------")
        print("Total Marks  :", self.calculate_total())
        print("Average Marks:", self.calculate_average())
        print("-----------------------------------")



student_id = int(input("Enter Student ID: "))
name = input("Enter Student Name: ")
course = input("Enter Student Course: ")

m1 = int(input("Enter Subject 1 Marks: "))
m2 = int(input("Enter Subject 2 Marks: "))
m3 = int(input("Enter Subject 3 Marks: "))
m4 = int(input("Enter Subject 4 Marks: "))
m5 = int(input("Enter Subject 5 Marks: "))

s1 = Student(student_id, name, course, m1, m2, m3, m4, m5)

s1.register_student()
s1.display_details()

