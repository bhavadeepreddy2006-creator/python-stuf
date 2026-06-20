# Problem Statement
# A digital display system prints a staircase pattern using binary digits (0 and 1).
# Given an integer N, print a pattern such that:
# Each row starts with 1
# Digits alternate between 1 and 0
# Number of elements in each row equals the row number
# Input Format
# Single integer N
# Output Format
# Print the binary staircase pattern.

n=int(input("Enter n value:"))
for row in range(n):
    for col in range(row+1):
        if col%2!=0:
            print("0",end=" ")
        else:
            print("1",end=" ")
    print()