'''
two pointers:


one pointer is start
one pointer is end


operations:
swapping
moves toward the center


arr=[1,2,3,5,7,10,11,15]
        L R
     L>R

example:
sum of any two digits should be equal to equal to target
target =15
arr = [1,2,3,5,7,10,11,15]

''' 

# a = list(map(int, input().split()))
# a.sort()  # Ensure the list is sorted
# target = 15
# left = 0
# right = len(a) - 1
# # while left < right:
#     if a[left]!=a[right]:
# #     current_sum = a[left] + a[right]
# #     if current_sum == target:
# #         print("pair is found:", a[left], a[right])
# #         break
# #     elif current_sum < target:
# #         left += 1
# #     else:
# #         right -= 1
# # else:
# #     print("no pair found")

# Revarse a list using two pointer approch
# a = list(map(int, input().split()))
# a.sort()
# left = 0
# right = len(a) - 1
# while left<right:
#         a[left],a[right]=a[right],a[left]
#         right -= 1
#         left += 1
# print(a)

# check weather the list is a palindrome using tow pointers
# a = list(map(int, input().split()))
# left = 0
# right = len(a) - 1
# while left<right:
#         if a[left]==a[right]:
#                 print("palindrome")
#         right -= 1
#         left += 1

# a = list(map(int, input().split()))
# left = 0
# right = len(a)-1
# palindrome=True
# while left<right:
#       if a[left]!=a[right]:
#           palindrome=False
#           break
          
#           left+=1
#           right-=1
# if palindrome:
#      print("palindrome") 
# else:
#      print("not palindrome")

# Move zeroes to the end of the list
# a = list(map(int, input().split()))
# left = 0
# right = len(a) - 1
# while left < right:
#     if a[left] == 0:
#         left += 1
#     elif a[right] != 0:
#         right -= 1
#     else:
#         a[left], a[right] = a[right], a[left]
#         left += 1
#         right -= 1
# print(a)

# a = list(map(int, input().split()))
# left = 0
# for i in range(len(a)):
#     if a[i] != 0:
#         a[left] = a[i]
#         left += 1
# while left < len(a):
#     a[left] = 0
#     left += 1
# print(a)

# sort the binary array using two pointer approch
# a = list(map(int, input().split()))
# left = 0
# right = len(a) - 1
# while left<right:
#         if a[left]==0:
#                 left += 1
#         elif a[right]==1:
#                 right -= 1
#         else:
#                 a[left],a[right]=a[right],a[left]
#                 right -= 1
#                 left += 1
# print(a)

'''
rotate list by k positions
given and k integer,rotate the 
list to the left by k position
'''   
# a = eval(input())
# arr = list(map(eval, input().split()))
# k = eval(input())

# k = k % a
# arr = arr[-k:] + arr[:-k]

# print(*arr)   
    #or


# a = list(map(eval, input().split()))
# k = eval(input())

# for i in range(k+1):
#     first = a.pop(0)
#     a.append(first)
# print(a)
# print(len(a))

# n = eval(input())
# a = list(map(eval,input().split()))
# freq = {}
# key = eval(input())
# for i in a:
#     if i in freq:
#         freq[i] += 1
#     else:
#         freq[i] = 1
# print(freq[key])

