# Problem Statement
# You are given two strings 
# A .
# A and 
# B . Check whether 
# B can be obtained by rotating 
# A rotation means moving characters from front to back.
# Print 
# "YES" if possible, otherwise 
# Input Format
# • 
# • 
# First line contains 
# T
# For each test case: 
# ◦ 
# "NO" .
# First line contains string 
# ◦ 
# A
# Second line contains string 
# Constraints
# B
# Strings contain lowercase English letters only.
# Page 4
# Sample Input
# 2
# abcd
# cdab
# hello
# llohe
# Sample Output
# YES
# YES
# Explanation:
# abcd → 
# bcda → 
# cdab . So answer is YES.

a = input()
b = input()
if len(a) != len(b):
    print("NO")
else:
    # Check if b is a rotation of a
    if b in (a + a):
        print("YES")
    else:
        print("NO")
