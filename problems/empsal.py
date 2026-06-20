"""
employe salary manager 
create a class name as Employee
Requirment:
1. private variable .__salary
2. salary should be < 15000
3. method increase_Salary(percent)

if invalied:
    invalied salary

input : 20000
percent : 10

output: 22000

"""

class Employee:

    def __init__(self):
        self.__salary = 0
        # self.__percent = 0

    def set_salary(self,salary):
        if salary >= 15000 :
            self.__salary = salary
        else :
            print("invalied salary")
    def increase_salary(self, percent):
        self.__salary += (self.__salary * percent/100)
    def get_salary (self):
        return self.__salary

salary = int(input("Enter the salay : "))
e = Employee()
e.set_salary(salary)
if salary >= 15000:
    percent = int(input("Enter the percent : "))
    e.increase_salary(percent)
    print(e.get_salary())