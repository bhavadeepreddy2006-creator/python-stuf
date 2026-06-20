# Problem Statement
# Create a class Student to store and display student details.
# Requirements
# Create instance variables: 
# name , roll_no , marks 
# Use constructor to initialize values.
# Create an instance method 
# display_details() to print student details.
# Create another instance method 
# is_passed() : 
# return 
# "Passed" if marks >= 35
# otherwise return 
# "Failed"
# Example Data
# Sample Input:
# Rahul
# 101
# 78
# Sample Output:
# Name: Rahul
# Roll No: 101
# Marks: 78
# Result: Passed

class student:
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    def disply_details(self):
        print(self.name)
        print(self.roll_no)
        print(self.marks)
    def is_passed(self):
        if self.marks >= 35:
            return "Passed"
        else :
            return "Failed"

name = input("Enter the name of student : ")
roll_no = int(input("Enter the roll no of the student : "))
marks = int(input("Enter the marks of the student : "))
s1 = student(name,roll_no,marks)
s1.disply_details()
print(s1.is_passed())