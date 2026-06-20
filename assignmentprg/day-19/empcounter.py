# Problem Statement
# Create a class Employee to manage employee records.
# Requirements
# Create: 
# instance variables: name , salary
# class variable: employee_count
# Every time an object is created, increase employee count.
# Create: 
# instance method display_employee()
# class method total_employees() to display total employees
# created.
# Example Data
# Sample Input:
# Employee("Arun", 50000)
# Employee("Sneha", 65000)
# Sample Output:
# Employee Name: Arun
# Salary: 50000
# Employee Name: Sneha
# Salary: 65000
# Total Employees: 2

count = 0
class employee:
    employee_count = count
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        count +=1
    def display_employee(self):
        print("Employee Name : ",self.name)
        print("Salary : ",self.salary)
    def total_employees(employee_count):
        print("Total Employees : ",employee_count)
