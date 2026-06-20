# what is function ?
# A function is a lock of reusable code of specific task.

# why fynctions?
# 1.Avoid Repetition
# 2.Improves redability
# 3.Easy Debug
# 4.Modular programming

# Function definiftion

# def funtion_name(parameters):
#     """Doc Strings"""
#     statements
#     return value

# def -->Keyword
# funtion_name -->identifiers
# parameters --> Inout to the function
# return --> returns some specified value(output)

# Funtion calling: Executing the code
# function_name()

# Functions are         two types
#                       /       \
#         Built IN functions    user defined fucntions

# BuiltIn functions :  Which are already defined 
# example: 
# input()
# sum()
# mean()
# max()

# userDefined Functionos : we will create our logic as per

# creating a function

# def hello():
    # print("hello")

# calling function
# hello()

# parameters : variables passed during the function definition
# def add(a,b):
#     return a+b

# arguments = values passed during the funtion call
# fuction calling

# types of arguments:
# 1.positional arguments:
# arguments passed in order

# example:
# def multiply(a,b):
#     return a*b
#call the function
# multiply(2,3)    

# task:creat a function to calculate
# simple interest using positional args

# def calculate(p,t,r):
#     print(p*t*r//100)
# calculate(10,14,15)

# 3.keyword arguments
# def sub(a,b):
#     print(a-b)
# sub (b=5,a=10)    

#task:call the simple interst function
#using keyword arguments
# def calculate(p,t,r):
#     print(p*t*r//100)
# calculate(p=10,t=20,r=25)  

# 3.default arguments
# example:
# def student(name="nani"):
#     print(f"student name is {name}")
# student()

# def student(name="nani"):
#     print(f"student name is {name}")
# student()

# def student(name="nani"):
#     print(f"student name is {name}")
# student()

# def student(name="nani"):
#     print(f"student name is {name}")
# student("manoj")

# def student(name,branch="cse"):
#     print(f"student name is {name} and branch is {branch}")
# student("manoj")

# task:creat a function to calc 
# squares by default parameters

# Function to calculate square using default parameter

# def square(a,b=2):
#     print(a**b)
# square(10)

#variables length arguments
# def total(*args):
    # print(args)
#call the function 
# total(10,20,30,40)

# def tot(args):
#     return sum(args)
# args = list(map(int,input().split()))
# print(tot(args))


# def emp(**kwargs):
#     print(kwargs)

# emp(ename="hello",eno="09",esal="300k",edept="salse")

# Task : Write args and kwargs together


# def emp(*args,**kwargs):
#     print(args,kwargs)

# emp(10,20,30,40,ename="hello",eno="09",esal="300k",edept="salse")

# return statement: sends the value back to the caller

# def add(a,b):
#     return a+b
# c=add(1,2)
# print(c)
# print                 |   return
# displays the output       sends the value
# cannot reuse              can reuse

# multiple return values:
# def cal(a,b):
    # return a+b,a-b,a/b
# returns the set of values in tuple
# unpacking of the returned tuple

# d,e,f =cal(10,20)
# print(d,e,f)

# Task: Create a function that returns
# Min, Max, Avg of the number

# def mma(a,b):
#     return min(a,b),max(a,b),((a+b)/2)

# mi,ma,av=mma(5,6)
# print(mi)
# print(ma)
# print(av)


# def add(a,b):
#     """This function adds two numbers and returns result"""
#     return a+b

# print(add.__doc__)
# print(help(add))

# def si(p,t,r):
#     """This function finds the simple intrust by taking p=amt, t=time, r= rate of intrust and returns the simple intrust amt in  int fomate"""
#     return ((p*t*r)/100)

# print(si.__doc__)
# print(help(si))

# variables scope 

# 1. Local scope : variable declares inside the function

# def test():
#     x=100
#     print(x)
# test()

# 2. Global scope : outside the function


# balance = 10000
# name = input("Enter the holder name :")
# t=input("Enter the service name : ")
# t= t.lower()

# def bank_transaction(balance,t,name):
#     if t=="account holder":
#         print("acount holder:",name)
#         print("Current balence : ",balance)
#     elif t=="balance":
#         print("Current balence in your acount :",balance)
#     elif t=="withdraw" or t=="deposit":
#         if t=="deposit":
#             damt=int(input("Enter the amount to be depsited : "))
#             balance+=damt
#         elif t=="withdraw":
#             wamt = int(input("Enter the amt to be withdrawed : "))
#             balance -=wamt
#             if wamt>balance:
#                 print("Insufiicient funds")
#     else:
#         print("Transcarion failed!!!")
#     return balance
# print(bank_transaction(balance,t,name))

# num = [1,2,3,4]
# result = list(map(lambda x:x*x,num))
# print(result)

# Task : 
# num = [1,2,3,4]
# result = list(map(lambda x:x*x*x,num))
# print(result)

# what is filter?
# slects the elements based upon the condition

# syntax:
# filter(funtion,iterable)

# Example:
# def is_even(x):
    # return x%2==0

# list =[1,2,3,4,5]
# result = filter(is_even,list)
# print(result)

# def fil(name):
#     for i in name:
#         if i[0]=="a":
#             return(i)
# name = ["anu","aji","aki",]
# frnd = list(filter(fil,name))
# print(frnd)
#             # or
# name = ["anu","aji","aki",]
# result = list(filter(lambda x:x.startswith("a"),name))
# print(result)


# what is reduce()?
# Repeatedly applyies function
# Reduce the iterable to singel value

# syntax:
# reduce(function,iterabel)

# If we want to use reduce in our program we need to import functools i.e. "from functools import reduce"
# from functools import reduce
# nums = [1,2,3,4,5]
# result = reduce(lambda a,b:a+b,nums)
# print(result)

