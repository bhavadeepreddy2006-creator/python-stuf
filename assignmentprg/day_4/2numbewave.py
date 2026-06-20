# Problem Statement
# A puzzle game creates a zig-zag wave pattern using numbers.
# Given an integer N, print numbers in the following way:
# • 
# • 
# Odd rows should print numbers in increasing order
# Even rows should print numbers in decreasing order
# Input Format
# Single integer N
# Output Format
# Print the zig-zag number wave pattern.
# Sample Output
# 1
# 2 1
# 1 2 3
# 4 3 2 1
# 1 2 3 4 5

n=int(input("Enter n value:"))
for row in range(n):
    if row%2==0:
        for col in range(1,row+2):
            print(col,end=" ")
    else:
        for col in range(row+1,0,-1):
            print(col,end=" ")
    print()
