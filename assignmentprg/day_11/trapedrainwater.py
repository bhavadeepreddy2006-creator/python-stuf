# Problem Statement: Given an array representing heights of buildings, calculate how
# much rain water can be trapped between the buildings after raining. Use the Two Pointers
# approach.
# Input Format:
# First line contains integer N
# Second line contains N space-separated integers
# Output Format: Print total units of trapped water.
# Constraints: 1 ≤ N ≤ 10^5, 0 ≤ height[i] ≤ 10^4
# Sample Input:
# 6
# 3 0 0 2 0 4
# Sample Output:
# 10
# Explanation: Water trapped: Above first 0 (3 units), second 0 (3 units), 2 (1 unit), 0 (3 units).
# Total = 10.
# n = int(input())
heights = list(map(int, input().split()))
left = 0
right = len(heights) - 1
left_max, right_max = 0, 0
trapped_water = 0
while left < right:
    if heights[left] < heights[right]:
        if heights[left] >= left_max:
            left_max = heights[left]
        else:
            trapped_water += left_max - heights[left]
        left += 1
    else:
        if heights[right] >= right_max:
            right_max = heights[right]
        else:
            trapped_water += right_max - heights[right]
        right -= 1
print(trapped_water)