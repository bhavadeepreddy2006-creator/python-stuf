# 3. Nearest Restaurant Recommendations (Find
# K Closest Elements)
# A food delivery application stores restaurant ratings in sorted order. When a
# customer searches for a preferred rating the X , the app needs to recommend K ratings closest to the customer’s preference.
# Given a sorted array, find the 
# Input Format
# K closest elements to 
# First line contains integer N .
# Second line contains N sorted space-separated integers.
# Third line contains integers K and X .
# Output Format
# Print the K closest elements in sorted order.
# Example
# Input
# 7
# 1 2 3 4 5 6 7
# 3 5
# Output
# 4 5 6

n = int(input())
a = list(map(int,input().split()))
k,x = map(int,input().split())
for i in range(n):
    if i == x :
        print(a[i-2:i+1])

# two pointer approch
# n = int(input())
# a = list(map(int,input().split()))
# k,x = map(int,input().split())
left = 0
right = n - 1
while right - left + 1 > k:
    if abs(a[left] - x) > abs(a[right] - x):
        left += 1
    else:
        right -= 1
print(a[left:right + 1])

# slideing window approch
# n = int(input())
# a = list(map(int,input().split()))
# k,x = map(int,input().split())
left = 0
right = k - 1
while right < n:
    if abs(a[left] - x) > abs(a[right] - x):
        left += 1
        right += 1
    else:
        break
print(a[left:right+1])