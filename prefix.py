# prefix sum : one of the most importan techniques used to solve subarray problems

# 1. Fast range sum queries
# 2. Optimisation
# 3. sliding window's alternative
# 4. sub array problems
# 5. compitative programming

# It reduces the repeated calculations and imporoves the time complexity

# What is prefix sum ?
# It stores the cumilative sum of the elements from the beginning of the array to every index

# Eg: [a0,a1,a2,a3,a4,.....]

# then:
# prefix[i] = arr[0]+arr[1]+arr[2]+arr[3]+ .....+arr[i]

# Find the sum from index 1 to 3

# arr = [2,4,1,7,3]
# tot =0
# for i in range(1,4):
#     tot+=arr[i]
# print(tot)

# helo = sum(arr[1:4])
# print(helo)

# calculating the prefix:

# index   arr[i]  prefix[i]
#   0       2       2
#   1       4       2+4=6
#   2       1       6+1=7
#   3       7       7+7=14
#   4       3       14+3=17

# prefix[i] = [2,6,7,14,17]

# prefix[0] = 2 sum of 0 to 0
# prefix[1] = 6 sum of 0 to 1
# prefix[2] = 7 sum of 0 to 2
# prefix[3] = 14 sum of 0 to 3
# prefix[4] = 17 sum of 0 to 4

# prefix sum formula:
# sum = prefix[right] - prefix[left-1]
# special case:
# if left==0:
    # sum = prefix[right]

# find the sum from 1 to 3
# right=3
# left=1

# prefix sum from 1 to 3
# sum = prefix[3] - prefix[0]
# sum = 14 - 2 = 12

# Approch----(1)
# a = [2,4,1,7,3]
# prefix = []
# cur_sum = 0
# left = eval(input("Enter the left value: "))
# right = eval(input("Enter the left value: "))
# for num in a:
#    cur_sum += num
#    prefix.append(cur_sum)
# # print(prefix) # [3, 7, 8, 15, 24, 25]
# if left<0:
#    sum = prefix[right]
# else:
#     sum = abs(prefix[right] - prefix[left])
# print(sum)


# Approch----(2)
# a = [2,4,1,7,3]
# n = len(a)
# prefix = [0]*n

# prefix[0] = a[0]

# for i in range(1,n):
#    prefix[i] = prefix[i-1] + a[i]

# left = eval(input("Enter the left value: "))
# right = eval(input("Enter the left value: "))

# if left<0:
#    sum = prefix[right]
# else:
#     sum = abs(prefix[right] - prefix[left])
# print(sum)

# a = [2,4,1,7,3]
# n = len(a)
# prefix = [0]*n

# prefix[0] = a[0]

# for i in range(1,n):
#    prefix[i] = prefix[i-1] + a[i]

# # left = [1,2,0]
# # right = [4,5,3]
# l=[(1,3),(2,4),(0,3)]
# for i,j in l:
#     if i<=0:
#         sum = prefix[j]
#     else:
#         sum = abs(prefix[j] - prefix[i-1])
#     print(sum)

a = [1,3,5,2,2]
n = len(a)
prefix = [0]*n

prefix[0] = a[0]

for i in range(1,n):
   prefix[i] = prefix[i-1] + a[i]

print(prefix)

a = [1, 2, 3, 2, 2]
n = len(a)

prefix = [0] * n
prefix[0] = a[0]

for i in range(1, n):
    prefix[i] = prefix[i - 1] + a[i]
total_sum = prefix[-1]
#find the equilidrium index
for i in range(n):
    if i ==0:
        left_sum=0
    else:
        left_sum=prefix[i-1]
    right_sum = total_sum - prefix[i]
    if left_sum == right_sum:
        print("equilidrium index",i)