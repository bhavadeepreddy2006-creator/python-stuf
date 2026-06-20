# from array import array


# a=int(input("enter element a:"))
# b=int(input("enter element b:"))
# a=a^b
# b=a^b
# a=a^b
# print(a,b)

# #without XOR 
# a=a+b
# b=a-b
# a=a-b
#logic

# finding frequency of element in array using dictionary
# a=[1,2,3,4,5,1,2,3]
# freq={}
# for i in a:
#     if i in freq:
#         freq[i]+=1
#     else:
#         freq[i]=1
# print(freq)

# finding frequency of element in array using two point approach
# without sorting
# a=[1,2,3,4,5,1,2,3]
# a.sort()
# freq={}
# count=1
# for i in range(1,len(a)):
#     if a[i]==a[i-1]:
#         count+=1
#     else:
#         freq[a[i-1]]=count
#         count=1
# freq[a[-1]]=count
# print(freq)


# Problem: Pair Frequency Match
# Given an array of N integers and a target value K, find the number of unique pairs (i, j) such that:
# conditions:
# i<j
# arr[i] + arr[j] = K
# A pair is considered unique based on values, not indices.
# Input Format
# First line contains integer N.
# Second line contains N space-separated integers.
# Third line contains integer K.
# Output Format
#  Print the count of unique pairs whose sum equals K.


# a=[1,2,3,4,5,1,2,3]
# k=5
# a.sort()
# left=0
# right=len(a)-1
# count=0
# while left<right:
#     if a[left]+a[right]==k:
#         count+=1
#         left+=1
#         right-=1
#     elif a[left]+a[right]<k:
#         left+=1
#     else:
#         right-=1
# print(count)