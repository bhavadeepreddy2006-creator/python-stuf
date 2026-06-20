


# a = [1,4,20,3,10,5]
# targate=33
# window_sum=0
# l=0
# r=1
# for i in range(l,r):
#     window_sum +=a[i]
#     if window_sum < targate:
#         r+=1
#     elif window_sum > targate:
#         l+=1
#     elif window_sum == targate:
#         print(a[l:r+1])

# a = [1,4,20,3,10,5]
# targate=33
# window_sum=0
# l=0
# for r in range(len(a)):
#     window_sum +=a[r]
#     while window_sum > targate:
#         window_sum-=a[l]
#         l+=1
#     if window_sum == targate:
#         print(a[l:r+1])
#         break 

# Task 1:Find the length of the longest continuous subarray that containes no repeating elements
# inpur:[1,2,3,1,2,3,4]
# output: 4

