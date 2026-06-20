'''what is inheritance ?
It is a mechanisam where one class acquires the propertys of another class.
                        OR
One class reuses the features and propertys of another class

Simple Undersatnding of Inheritance :
A child class can use variables and methods of parent class without wrinting code or progrma


Example: 
vehicals:
car, bike, bus

All vehicles have to be start(),stop()
No needed to write repeated code for different type of vehicles

write code once 
    |
    |
use no of times

Importence or Advantages or Why Inheritance

1. Code reusability
2. Reducing the code duplication
3. Better Organisation
4. Eassy maintainence


Terms:
parent-> Base class or super class
child-> sub class or derived class


            parent
              |
            child

'''

# Syntax
# class parent:
#     pass

# class child(parent):
#     pass

# Basic Example:
# class Animal:
#     def eat(self):
#         print("Animal is eating.")

# # child class
# class dog(Animal):
#     pass

# d = dog()
# d.eat()

'''
Dog class does not contain eat()
            |
    python searches in animal class
            |
    method is found and executed

'''

# no inheritance

# class dog:
#     def eat(self):
#         print("Eating")

# class cat:
#     def eat(self):
#         print("Eating")


# with inheritance 

# class Animal:
#     def eat(self):
#         print("Eating")

# class dog(Animal):
#     pass
# class cat(Animal):
#     pass

# c = cat()
# c.eat()

# accessing the parent variables
# class person:
#     def __init__(self):
#         self.name = "Glory"

# class student(person):
#     pass

# s = student()
# print(s.name)

'''
Types of inheritance in pytho
1. Singel inheritance
2. Multiple Ingeritance
3. Multilevel inheritance
4. Hierarichal inheritance
5. Hybrid inheritance


--> 1. Single Inheritance:

one child class inherits from one parent
            parent
              |
            child
            
'''


'''
-->2. Multiple inheritance:
one child class inherits from multiple parents
        parent1     parent2
            \\          /
                chid

'''

# class father:
#     def money(self):
#         print("Money of father")

# class mother:
#     def gold(self):
#         print("gold of mother")

# class child(father,mother):
#     pass

# c = child()
# c.money()
# c.gold()

'''
-->3. multilevel ineritance:
Inheritance chain of multiple level

        grand parent
              |
            parent
              |
            child

'''

# Example:

# class grandparent:
#     def house(self):
#         print("grand parents house")

# class parent(grandparent):
#     def car(self):
#         print("parents car")

# class child(parent):
#     def bike(self):
#         print("childs bike")

# c = child()
# c.house()
# c.car()
# c.bike()

'''
-->4. Heracrchichal inheritance:

multiple child class inheritance from one parent

            parent
            /    \\
        child1  child 2

'''

# class Animal:
#     def eat(self):
#         print("Eating")
# class dog(Animal):
#     def bark(self):
#         print("Barking")
# class cat(Animal):
#     def meow(self):
#         print("Meow")
# d = dog()
# c = cat()
# d.eat()
# d.bark()
# c.eat()
# c.meow()

'''
5.hybrid   inheritance
two or more inheritance types
hierarichal  and multiple

                    A
                   /  \\
                  B    C
                  \\   /
                     D
                     '''
#example:

# class A:
#     def show_a(self):
#         print("class A")
# class B(A):
#     def show_b(self):
#         print("class B")
# class C(A):
#     def show_c(self):
#         print("class C")
# class D(B,C):
#     def show_d(self):
#         print("class D")
# d1 = D()
# d1.show_a()
# d1.show_b()
# d1.show_c()
# d1.show_d()


# class Animal:
#     def bark(self):
#         print("Barking")
# class dog(Animal):
#     pass

# d = dog()
# d.bark()

'''
student and college
create a parent class college
class var -->college name 
create a child class student with:
instance var -- > student_name 
'''
# class college:
#     college_name = "city"
    
# class student(college):
#     def __init__(self, student_name):
#         self.student_name =  student_name
#     def clgname(self):
#         print(self.college_name)
#         print(self.student_name)
# s = student("sai")
# s.clgname()

'''
task:
create:
vechicle class with method start()
car class inheriting vehicle
sportscar class inheriting the car
add method:
speed()
inside the sports car:
call:
start()
speed( using sportscar object)

'''

# class vehicle:
#     def start(self):
#         print("vehicel started")
    
# class car(vehicle):
#     pass

# class sportscar(car):
#     def speed(self):
#         print("high speed sports car")
#     def __init__(self):
#         c = car()
#         c.start()
# s =  sportscar()
# s.speed()

'''
employee skill system
create:
class programmer with method coding()
class designer with method designing()
create a child class employee inheriting
both classes
call both methods using employee objects

'''

# class programmer:
#     def coding(self):
#         print("coding method in programming class")

# class designer:
#     def designing(self):
#         print("designing method in programming class")

# class employee(programmer, designer):
#     pass

# e = employee()
# e.coding()
# e.designing()


'''
Employee Bonus Mgmt
A company wants to calc
yearly bonuses for 
different types of employees 

create a base class Employee:
with:
name , salary 
create method:
calculate bonus()

then create two child classes 
developer
Bonus = 20% of salary 
manager 
Bonus = 35% of salary 

write a program to:
1.Take employee details as input
2.create objects based on employee type
3.Display:
employee name 
role
Bonus amount 

input format:
role,name,salary

output format:
Name:<name>
Role:<role>
Bonus:<bonus>

Sample:
3
Developer Rahu1 50000
Manager   Sneha 80000
Developer Arjun 60000

output:
Name:Rahul
Role:Developer
Bonus:10000.00
'''

# class employee:
#     def __init__(self, name , salary ):
#         self.name = name 
#         self.salary = salary
#     def cal_bonnus(self,bonus):
#         self.bonus = bonus
#         self.bonus = self.salary*bonus/100
#         return self.bonus

# class developer(employee):
#     def find_bons(self,bonus,name,salary):
#         e = employee(name,salary)
#         fbonus = e.cal_bonnus(bonus)
#         return fbonus

# class manager(employee):
#     def find_bous(self,bonus,name,salary):
#         e = employee(name,salary)
#         return e.cal_bonnus(bonus)

# roll1 = input("Enter the roll of employee : ").lower()
# name = input("Enter the name of employee : ")
# salary = int(input("Enter the salary ampunt : "))
# bsal = 0
# if roll1 == "developer":
#     d =  developer(name,salary)
#     bsal = d.find_bons(20,name,salary)
# elif roll1 == "manager":
#     m = manager(name,salary)
#     bsal = m.find_bous(35,name,salary)
# employees = []
# employees.append([name, roll1, salary, bsal])
# for emp in employees:
#     print("\nName :", emp[0])
#     print("Role :", emp[1])
#     print("Salary :", emp[2])
#     print("Bonus :", emp[3])


'''
Online course Access System
An online learning platform provides 
different levels of course access
create a parent class Course: with
-> Student_name 
create a method:
access_level():
Then create two child classes 
->FreeCourse
Access Level = "Limited Access"
->Premium Course 
Acess Level = "Full ACcess"
write a program:
1.Accept student details 
2.Create objects using inheritance 
3.Print Student access information

input:course_type,student_name

sample:
4
Free Amit
Premium Neha
Free Rohan
Premium Rakesh

output:
Student:Amit
Course_type:Free
Access:Limited Access
'''

# class Course:
#     def __init__(self, student_name):
#         self.student_name = student_name

#     def access_level(self):
#         return "no access"

# class FreeCourse(Course):
#     def access_level(self):
#         return "Limited Access"

# class PremiumCourse(Course):
#     def access_level(self):
#         return "Full Access"

# course_type, student_name = input().split()
# course_type.lower()
# if course_type == "free":
#     student = FreeCourse(student_name)
# elif course_type == "premium":
#     student = PremiumCourse(student_name)
# print(f"Student:{student.student_name}")
# print(f"Course_type:{course_type}")
# print(f"Access:{student.access_level()}")

