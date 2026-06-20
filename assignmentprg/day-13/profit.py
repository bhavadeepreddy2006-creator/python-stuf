# 2. Best Profit Streak Analyzer (Maximum Product Subarray)
# A company tracks daily profit and loss percentages of a startup project.
# Positive numbers indicate profit growth, while negative numbers indicate losses.
# Management wants to identify the continuous period where the multiplication
# of all daily values gives the maximum overall growth impact.
# Find the maximum product possible from any contiguous subarray.
# Input Format
# First line contains integer N.
# Second line contains N space-separated integers.
# Output Format
# N space-separated integers.
# Print the maximum product of any contiguous subarray.
# Example
# Input
# 5
# 2 3 -2 4 -1
# Output
# 48


n = int(input())
a = list(map(int,input().split()))
max_product = 0
for i in range(n):
    product = 1
    for j in range(i, n):
        product *= a[j]
        max_product = max(max_product, product)
print(max_product)