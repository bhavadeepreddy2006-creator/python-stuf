# Given a circular array of size 
# contiguous subarray of size 
# N and an integer 
# K .
# K , find the maximum sum of any
# The array is circular, meaning: After the last element, array continues again from
# the beginning.
# Input Format
# • 
# • 
# First line contains 
# ◦ 
# T
# For each test case: 
# First line contains 
# ◦ 
# N K
# Second line contains 
# Output Format
# N integers
# Print the maximum possible sum.
# Page 5
# Sample Input
# 1
# 5 3
# 8 1 2 4 5
# Sample Output
# 17
# Explanation:
# Possible circular windows:
# * 
# 8 1 2 = 11
# * 
# * 
# * 
# * 
# 1 2 4 = 7
# 2 4 5 = 11
# 4 5 8 = 17
# 5 8 1 = 14
# Maximum = 17

# using two pointer approch

# k=int(input())
# n=int(input())
# a = list(map(int, input().split()))
# k = k % n
# max_sum=0
# for i in range(n):
#     current_sum = 0
#     current_sum_sum = sum(a[:k])
#     max_sum = current_sum
#     for j in range(k):
#         current_sum  += a[(i - k)] - a[i]
#     max_sum = max(max_sum, current_sum)
#     print(a[i],a[j])
# print(max_sum)

# using sliding window approch
# k=int(input())
# n=int(input())
# a = list(map(int, input().split()))
# k = k % n
# window_sum = sum(a[:k])
# max_sum = window_sum
# for i in range(k, len(a)):
#     window_sum += a[i % n] - a[(i - k) % n]
#     max_sum = max(max_sum, window_sum)
# print(max_sum)


# t = int(input())
n = int(input())
k = int(input())
arr = list(map(int, input().split()))
# First window
window_sum = sum(arr[:k])
max_sum = window_sum
# Slide through all circular windows
for i in range(1, n):
    window_sum = window_sum - arr[i - 1] + arr[(i + k - 1) % n]
    max_sum = max(max_sum, window_sum)
print(max_sum)