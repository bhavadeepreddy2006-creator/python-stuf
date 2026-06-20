# s="College"

# sub stirngs:
# [c]
# [co]
# [col]
# [coll]
# [colle]
# [colleg]

# arr=[1,4,5.6,8,9]
# sub array must be in sequence
# sub array should have a continuity
# [1]

# when elements are skiped it is called as sub sequence
# [1,4] wrong # subsequence
# derived from continuous part where the subsequence is any selected elements

# [4,5,6]-->con be a sub array

# concept         subarray    subsequence

# continuity      yes         no
# skiping allowed no          yes
# order           yes         no
# derived form    continuous  derived form original array


# eg:
# arr=[1,2,4,5,6,7,8,9,11]

# subarray:[1,2,4]
# subarray:[4,5,6,7]

# subsequence:[1,2,4,5]

# Task : 

# arr=[2,1,5,1,3,2]
# k=3
# max_sum =0
# for i in range(len(arr)-k):
#     tot=0
#     for j in range(k):
#         tot+=arr[i]
#     print(tot)


# for i in range(len(arr)-k+1):
#     current_sum = 0
#     for j in range(i,i+k):
#         current_sum += arr[j]

#     if current_sum > max_sum:
#         max_sum = current_sum
# print(max_sum)


# Sliding window
# a = [2,1,5,1,3,2]
# k=3
# window_sum = sum(a[:k])
# max_sum = window_sum
# for i in range(k,len(a)):
#     outgoing = a[i-k]
#     incoming = a[i]
#     window_sum = window_sum - outgoing + incoming
#     max_sum=max(max_sum,window_sum)
# print(max_sum)

'''
# freq count
# array rotation
# reverse array or string
# move 00
# tow pointer approcha
'''

# find the first continuous subarray whose sum equal to the targate
# a = [1,4,20,3,10,5]
# k=3
# window_sum = sum(a[:k])
# targate=33
# b=[]
# for i in range(k,len(a)):
#     outgoing = a[i-k]
#     incoming = a[i]
#     window_sum = window_sum - outgoing + incoming
#     if window_sum==targate:
#         b.append(a[i-2])
#         b.append(a[i-1])
#         b.append(a[i])
# print(b)

# Brutforce method
a = [1,4,20,3,10,5]
k=3
targate=33
b=[]
for i in range(len(a)-k+1):
    current_sum = 0
    for j in range(i,i+k):
        current_sum += a[j]
    if current_sum == targate:
        print(a[i:i+k])
        # b.append(a[i+1])
        # b.append(a[i+2])
# print(b)
