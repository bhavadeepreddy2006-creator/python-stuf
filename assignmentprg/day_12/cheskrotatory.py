# Problem Statement
# Given an array of integers, determine whether it is a sorted array rotated some
# number of times.
# An array is considered sorted and rotated if:
# Print 
# It was originally sorted in increasing order.
# Then rotated left or right.
# "YES" if valid, otherwise 
# Input Format
# First line contains T
# For each test case: 
# First line contains N
# Second line contains 
# Output Format
# Print 
# "YES" or "NO" .
# Sample Input
# 2
# 5
# 3 4 5 1 2
# 5
# 3 5 4 1 2
# Sample Output
# YES
# NO

a = list(map(int, input().split()))
n = len(a)
count = 0
for i in range(1, n):
    if a[i] < a[i - 1]:
        count += 1
if count == 0 or (count == 1 and a[0] == a[-1]):
    print("YES")
else:
    print("NO")
