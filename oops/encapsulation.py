'''
what is encapsulation ?
Building data and methid together  into a singe unit

And encapsulation is about ristricting direct access to the data 

Enncapsulation protects the data from 
* unautharised access
* Accidental modifications


Similarly in OOPS : 
data is hidden inside the class accessed using methods

key-idea : 
data + methods
    |
combined into a singel unit
    |
controlled access

Features of Encapsulation
1. Seccurity
2. Data Intigrity(Hiding)
3. Controlled access
4. Better Maintainence of data
5. Better organisation of data

'''
# No encapsulation
# balence = 50000
# balence  -= 50000

# with encapsulation:
# class bank :
#     def __init__(self):
#         self.balence = 1000
    
#     def deposit(self, amount):
#         self.balence += amount
    
#     def show_balence(self):
#         print(self.balence)

# b1 = bank()
# b1.deposit(5000)
# b1.show_balence()

# data Hiding
# restricting access to direct variables

'''
Goal :  prevent data modification ad missuse of data

Access modifiers in python:
1. Public : nothing to be mentioned 
2. Protected : single ("_") before the name class
3. Private : double ("__") before the name of class
'''

# 1. Public : Members can be accesed anywhere in the whole program
# In python default class access modifier is public if not defined at the time of class creation
# Access anywhere   No restricntion     Defult behaviour

# 2. Protected :  singe underscore "_"
# should not be accessed directly outside the class
# Eg:

# class Student:
#     def __init__(self):
#         self._marks = 90

# s1 = Student()
# print(s1._marks)

''''
protected members are not exactly protected
_marks : protected by convention


please dont access it directly

where to use :
1. During inheritance
2. for internal usage
'''

# Private :  __ double underscore
# used for storint data hiding

# class student:

#     def __init__(self):
#         self.__marks = 55
# s1 = student()
# print(s1.__marks)

# Name Mangling

# __marks
#   |
# _student__marks

'''
Privent : Accidental direcet access     Accidental overriding '''

# class student:
#     def __init__(self):
#         self.__marks = 55
#     def show(self):
#         print(self.__marks)
# s1 = student()
# s1.show()
# print(s1.__marks)


# Try to access using name mangling
# class stu:
#     def __init__(self):
#         self.__marks = 65
# s1 = stu()
# print(s1._stu__marks) #using name mangling

'''
Access Modifier | syntax | Accessible outside
1. Public        variable       yes
2. Private      _variable   yes(convention only)
3. private      __variable  No direct access

'''

#task
#create a class named "bankaccount"
#balance -->private
#deposit
#withdraw amount
#check for balance
#print balance using name manling

# class BankAccount:
#     def __init__(self):
#         self.__balance = 10000   # private variable

#     def deposit(self, amount):
#         self.__balance += amount
#         print("Deposited:", amount)

#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#             print("Withdrawn:", amount)
#         else:
#             print("Insufficient balance")

#     def show_balance(self):
#         print("Balance:", self.__balance)


# b1 = BankAccount()

# b1.deposit(5000)
# b1.withdraw(3000)
# b1.show_balance()
# print(b1._BankAccount__balance)

'''
getters and setters:
getter -- read the data
setter --> modify/update the data

#why use?
student.marks = -90
no validation '''
#without getters and setters
# class Student:
#     def __init__(self):
#         self.marks = 99
# s1 =Student()
# s1.marks = -50 #accepted
# print(s1.marks)
 
#using getters and setters
# class Student:
#     def __init__(self):
#         self.__marks = 98
#     #getter method
#     def get_marks(self):
#         return self.__marks
#     #setter method
#     def set_marks(self,value):
#         if value >= 0:
#             self.__marks = value
#         else:
#             print("invalid marks")
# b1 = Student()
# print(b1.get_marks())
# b1.set_marks(95)
# print(b1.get_marks())
# b1.set_marks(-95)
# print(b1.get_marks())

#task:create a class bankaccount
#create getter for returning balance
#create setter for updating balance
#amount >=0

#task:create a class bankaccount
#create getter for returning balance
#create setter for updating balance
#amount >=0

# class Bank:
#     def __init__(self):
#         self.__balance = 10000
#     def get_balance(self):
#         return self.__balance
#     def set_balance(self,amount):
#         if amount >= 0:
#             self.__balance = amount
#         else:
#             print("insufficient balance")
# b1 = Bank()
# print(b1.get_balance())   
# b1.set_balance(15000)  
# print(b1.get_balance())       

# class Student:
#     def __init__(self):
#         self.__marks = 90
#     #getters
#     @property
#     def marks(self):
#         return self.__marks 
#     @marks.setter
#     def marks(self,value):
#         if value > 0:
#             self.__marks = value 
#         else:
#             print("invalid marks")
# s1 = Student()
# print(s1.marks)

# s1.marks = 93
# print(s1.marks)

# s1.marks = -88
# print(s1.marks)

'''
students marks validator
create a class student class
requirements:
private var --> __marks
methode set_marks(marks)
methode get _marks()

rules:
marks must be btw 0 - 100 other wise print invalid marks

example: input[85]-->85
205--> invalid marks
'''

class student:
    def __init__(self):
        self.__marks = 90
    
    def get_marks(self):
        return self.__marks
    
    def set_marks(self,marks):
        if 0<= marks <= 100:
            self.__marks = marks
        else:
            print("invalied marks")

marks = int(input("Enter marks : "))
s1 =  student()
s1.set_marks(marks)
# if 0<= marks <= 100:
#            print(s1.get_marks())

