'''
oops - object oriented programming (paradigm)

programs are organized  using objects
objects contains:
1.data (variables)
2.behaviour(functions/methods)

oops not only focuses on function but also real world entities
car->object
student->object

each object here:
will have properties and actions
            |             |
            variable     methods

earlier the programming was written without oops

1.difficult to manage the large level projects
2.code duplication 
3.less security
4.difficult maintance

oops solve the above problems
1.classes
2.objects
3.encapsulation
4.inheritance
5.abstraction
6.polymorphism
'''

#procedural programming
# name = "ramya"
# marks = 30
# def display():
#     print(name,marks)
# display()

#oop approach:
# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def display(self):
#         print(self.name, self.marks)

# # Object
# s1 = Student("nani", 44)
# s1.display()   # method call

#data+functions:
'''
advantages:
1.code reuasability
2.better organisation - modular and structure
3.security ->encapulation
4.easy maintenance:update,debug
5.real world modelling
6.scalability:large applications


fullstack:
frontend: html,css,js,react js
backend:python,node+express
database:mysql,postresqul,orcale,mongodb
python-flask,django,fastapi,streamlit,gradio
'''
'''
class: blueprint of an object
collection of var, methods??

blueprint:
can be used to build many houses

'''
# class ClassnName:
#     pass

'''
class: keyword creates class
classnames:identifiers
pass:empty block
'''
#object:instance of a class
      #or
#actual memory representation of class

# class Student:
#     pass
# #create an object
# obj = Student
# print(obj)


'''
obj --> instance name (object)
Student-->class name
'''
# class Car:
    # brand = "Audi"
    # method
    #self:refers to the current object
    # def start(self):
    #     print("car started")
#create the objects
#both objects has different memory locations
# c1 = Car()
# c2 = Car()        
# c1.start()
# c2.start()
# c1.brand
#class --> object searches for brand inside the class

#task:create a class named as employee
#create var company name and name_employee
#create two methodes to access name and 

# class employee:
#     company = "Hello"
#     employee_name = "emp 1"
#     # def __init__(self):
#     #     self.company =  company
#     #     self.employee_name =  employee_name

#     def display(self):
#         print(self.employee_name, self.company)

# h = employee()
# print(h)
# print(h.company)
# print(h.employee_name)


'''
constructor : __init__()
special method
Automatically called when oject is created

used : Initializing the object data 
'''

# class student:
#     def __init__(self): #constructor
#         print("Constructor is called. ")
#     def sum(self):
#         print("HEllo")

# s1 = student()
# s1.sum()

'''
student()
|
|
Obejct created


If No constructo --> manually assigns the value

'''

# class student:
#     pass

# s1 = student()
# s1 .name = " Mayyaaa"
# s1.branch = "CSE"

# class student:
#     def __init__(self):
#         self.name = "Mayyaaa"
#         self.age = 20
# obj1 = student()
# print(obj1.name)
# print(obj1.age)

'''
self --> curent object(obj1)
self -->obj1
'''

# class student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# obj1 = student("NANA",40)
# print(obj1.name)
# print(obj1.age)


'''

Step by Step
1. Object memory allocation
2. __init__ is called automaticaly
3. Self points to object
4. Variables initialized
5. Object returned

'''

# parameterized constructor

# class _Test:
#     def __init__(self, x):
#         print("parameterized constructor")
#         self.x = 100
#         print(self.x)
# t = _Test(1)

'''
constructor                   |      normal method
automatically called                manually call it
name fixed:__init__                 any name
used for initialization            used for opeerations
executes during object            
'''
# class Student:
#     def __init__(self):
#         print("constructor")
#     #normal method
#     def display(self):
#         print("normal method")
# s1 = Student()        
# s1.display()

'''
instance variables:
varibles that belong to the object 
seperate copy created for every object

they store:
object - specific data

student | name | marks|
s1        nani   90
s2        don    95
each object stores its own data

'''
# class Student:
#     def __init__(self,name,marks):
#         #instance variables
#         self.name=name
#         self.marks=marks
# s1 = Student("manoj",95)
# s2 = Student("nani",99)
# print(s1.marks,s1.name)
# print(s2.marks,s2.name)

'''
objects does not share instance variable
'''
#instance methodes:
# class Students:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
# #instance method
#     def display(self):
#         print(self.name)
#         print(self.marks)
# s1 = Students("bala",98)
# s1.display()   


'''
#Dyanmic object properties adding the variables dynamically
after creating the object

class Student:
      pass
s1 = Student()

s1.name = "narendra"
'''
# class Student:
#     pass
# s1 = Student()

# s1.name = "narendra"
# s1.age = 21
# print(s1.age,s1.name)

# class variable:
# class student :
#     # class variables
#     college_name = "city"
#     def __init__(self, Branch):
#         # Instance variable
#         self.Branch = Branch
#     # Normal Method
#     def display(self):
#         print(self.college_name)

# s1 = student("cse")
# print(s1.college_name)
# s1.display()


class employee:
    cvar = "hello"

    @classmethod
    def company_name(self):
        print(self.cvar)

e1 =  employee()
e1.company_name()
e2 = employee()
e2.company_name()