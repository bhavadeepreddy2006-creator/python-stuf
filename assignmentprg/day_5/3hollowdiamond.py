# Hard Level Problem – Hollow Sandglass Pattern
# Problem Statement
# A game engine generates a hollow sandglass structure using stars.
# Given an integer N, print a hollow sandglass pattern.
# Rules:
# • 
# • 
# • 
# Only outer boundary stars should be printed
# Inner region should contain spaces
# Upper and lower halves must be symmetric
# Input Format
# Single integer N
# Output Format
# Print the hollow sandglass pattern.
# Constraints
# 3 ≤ N ≤ 10
# Sample Input
# 5
# Sample Output
# * * * * *
#  *     *
#   *   *
#    * *
#     *
#    * *
#   *   *
#  *     *
# * * * * *
# Explanation
# Upper Half:
# • 
# • 
# Stars decrease
# Leading spaces increase
# Lower Half:
# • 
# • 
# Stars increase again
# Leading spaces decrease
# Only the borders are printed using stars.
# Pattern complexity: T(n)=n2

'''
Sample Output
* * * * *
 *     *
  *   *
   * *
    *
   * *
  *   *
 *     *
* * * * *
'''

# n=int(input("Enter n value:"))
# #upper half
# for row in range(n):
#     for col in range(row):
#         print(" ",end="")
#     for col in range(n-row):
#         if col==0 or col==n-row-1 or row==0:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
#lower half
# for row in range(n-1):
#     for col in range(n-row-2):
#         print(" ",end="")
#     for col in range(row+2):
#         if col==0 or col==row+1 or row==n-2:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# n=int(input("Enter n value:"))
# #upper half 
# for row in range(n):
#     for col in range(row):
#         print(" ",end=" ")
#     for col in range(n-row):
#         if row==0 or col==0 or col==n-row-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# #lower half
# for row in range(n-1):  
#     for col in range(n-row-2):
#         print(" ",end=" ")
#     for col in range(row+2):
#         if row==n-2 or col==0 or col==row+1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
