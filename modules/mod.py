
'''
Module:
A module is a simply a python file cotaining code

why??
1. large file
2. Hard to maintain
3. Dificult to reuse

modules:
reusability
organisation of code
readability
collaboration
'''
'''
import hello
print(hello.add(1,2))

# from looping import new
# print(new.hello())

from math import sqrt,pow
sqrt(3)
pow(2,2)

# To import all the fucntions from a module
# from math import *

# from looping  import new 
# new.hello()

import random

print(random.randint(1,20))


fruits = ["Apples","Banana","Pineapple"]
print(random.choice(fruits))

# random()-->0.0 - 1.0
print(random.random())

# suffle()
cards = [1,2,3,4]
random.shuffle(cards)
print(cards)

# Dice simulater
import math
print(random.randint(1,6))

import datetime
print(datetime.date.today())

# custom date
d = datetime.date(2026,6,18)
print(d)

# Build the age calculator
birth_year = 2006
current_year = datetime.date.today().year
print(current_year-birth_year)
'''
a=[7,4,8,2,9]
count = 1
max_i = a[0]
for i in range(1,len(a)):
    if a[i] > max_i:
        count += 1
        max_i = a[i]
print(count)