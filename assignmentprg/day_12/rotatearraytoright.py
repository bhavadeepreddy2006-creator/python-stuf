# summary
# Rotate Array to Right
# Problem Statement
# You are given an array of N integers and an integer K. Rotate the array to the
# right by K positions.
# Rotation means:
# The last element moves to the front.
# All other elements shift one position to the right.
# Print the final rotated array.

# Input Format
# First line contains integer T — number of test cases.
# For each test case: First line contains integers N and K Second line contains N space-separated integers

# Output Format
# For each test case, print the rotated array.

# arr = eval(input())
# a = list(map(eval, input().split()))
# k = eval(input())
# k = k % len(a)
# a = a[-k:] + a[:-k]
# print(*a)

# print(a[-k: ])
# print(a[ :-k])


# program using two pointer approch
# a = list(map(eval, input().split()))
# k = eval(input())
# for i in range(1,k+1):
#     last = a[-1]
#     for j in range(len(a)-1, 0, -1):
#         a[j] = a[j-1]
#     a[0] = last
# print(*a)

# using sliding window approch
# a = list(map(eval, input().split()))
# k = eval(input())
# k = k % len(a)
# a[:] = a[-k:] + a[:-k]
# print(*a)
