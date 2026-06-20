'''
NESTED LOOP:
loop inside the loop

first loop:outer loop
second loop:inner loop

first loop acts like ------> row
second loop acts like------> column


outerloop run once where as inner loop runs completely until outer loop ends

'''
# example:

# i=1
# while i<=3:
#     j=1
#     while j<=3:
#         print(i,j)
#         j+=1
#     i+=1

#Task1: printing * square pattern(4*5)

#using while loop 

# i=1
# while i<=4:
#     j=1
#     while j<=4:
#         print("*",end=" ")
#         j+=1
#     print()
#     i+=1

#unsing for loop

# for i in range(4):
#     for j in range(4):
#         print("*",end=" ")
#     print()


#Task2: Rightangel triange pattern
#row==col

# for i in range(5):
#     for j in range(i):
#         print("*",end=" ")
#     print()

#Task3 :Number pattern
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()

#Task4: Rverse rightange triange

# k=int(input("Enter value:"))
# for i in range(k,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

#Task5: 

# sample output:
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5

# n=int(input("Enter n value:"))
# for row in range(1,n+1):
#     for col in range(row):
#             print(row,end=" ")
#     print()

#Task6: Reverse number pattern

# sample output:

# 5 4 3 2 1
# 5 4 3 2
# 5 4 3
# 5 4
# 5

# k=int(input("Enter value:"))
# for i in range(k+1,1,-1):
#     n=k
#     for j in range(i-1,0,-1):
#         print(n,end=" ")
#         n-=1
#     print()

# n=int(input("Enter the value:"))
# for row in range(n):
#     for col in range(n,row,-1):
#         print(col,end=" ")
#     print()

#Task7: printing alphabet right angle triangle

# sample output:
# A 
# B C 
# D E F 
# G H I J 
# K L M N O 

# k=int(input("Enter value:"))
# n=65
# for i in range(k):
#     for j in range(i+1):
#         print(chr(n),end=" ")
#         n+=1
#     print()


#Task8 :odd number print
# sample output:

# 1 
# 1 3
# 1 3 5
# 1 3 5 7

# k=int(input("Enter value:"))
# n=1
# for i in range(k):
#     n=1
#     for j in range(i+1):
#         print(n,end=" ")
#         n+=2
#     print()

# k=int(input("Enter value:"))
# n=1
# for i in range(1,k+1):
#     for j in range(1,i+1):
#         n=(2*j)-1
#         print(n,end=" ")
#     print()

#Task9: Equivilateral trinage(pyramid)

# spaces---
# stars---
# row---

# sample output:

#     *
#    * *
#   * * *
#  * * * *
# * * * * *

# Row | spaces |stars
# 1       4       1
# 2       3       2
# 3       2       3
# space =n-1
# stars =i

# k=int(input("Enter value:"))
# for i in range(1,k+1):
#     for s in range(1,k-i+1):
#         print(" ",end="")
#     for j in range(i):
#         print("*",end=" ")
#     print()


# n=5
# for i in range(1,6):
#     for s in range(1,n-i+1):
#         print(" ",end="")
#     for j in range(i):
#         print("*",end=" ")
#     print()

#Task10: Reverse Equivilateral trinage(pyramid)

# sample output:
# * * * * * * 
#  * * * * * 
#   * * * * 
#    * * * 
#     * * 
#      * 

# k= int(input("Enter the value:"))
# for i in range(k):
#     for s in range(i+1):
#         print(" ",end="")
#     for j in range(k-i):
#             print("*",end=" ")
#     print()
