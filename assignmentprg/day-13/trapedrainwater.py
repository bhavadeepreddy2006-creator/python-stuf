# 1. Rainwater Storage Between Buildings 
# (Trapping Rain Water)
# A city is designing a smart drainage system for a street where buildings have
# different heights. After heavy rainfall, water gets trapped between taller
# buildings.
# You are given an array where each element represents the height of a
# building. Your task is to calculate the total amount of rainwater that can be
# stored between the buildings after rainfall.
# Input Format
# First line contains an integer 
# Second line contains 
# heights.
# Output Format
# N — number of buildings.
# N space-separated integers representing building
# Print the total units of trapped rainwater.
# Sample Input
# 6
# 3 0 0 2 0 4
# Sample Output
# 10
# Explanation:
# The amount of water trapped on top of each building is as follows:
# Building 1: 0 units
# Building 2: 3 units
# Building 3: 3 units
# Building 4: 1 unit
# Building 5: 3 units
# Building 6: 0 units
# Total trapped water = 0 + 3 + 3 + 1 + 3 + 0 = 10 units

a = [3, 0, 0, 2, 0, 4]
n = len(a)
left_max = [0]
right_max = [0]
left_max[0] = a[0]
for i in range(1, n):
    left_max[i] = max(left_max[i - 1], a[i])
right_max[n - 1] = a[n - 1]

for i in range(n - 2, -1, -1):
    right_max[i] = max(right_max[i + 1], a[i])
trapped_water = 0
for i in range(n):
    trapped_water += min(left_max[i], right_max[i]) - a[i]
print(trapped_water)

