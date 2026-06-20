'''Inverted Rightangel Triangle'''
# n = int(input())
# for i in range(n):
#     for j in range(n-i):
#         print("*",end=" ")
#     print()

'''Diamond Star Pattern'''
n =  int(input())
for i in range(1,n+1):
    if i%2 != 0:
        k = i//2
        for s in range(n-k):
             print(" ",end="")
        for j in range(i):
                print("*",end="")
        print()

for i in range(n):
     if i%2 == 0 and i != 0 :
        k = i//2
        for s in range(n-k):
               print(" ",end="")
        for j in range(n-i):
             print("*",end="")
        print()
'''
5 # Input
     *
    ***
   *****
    ***
   *
'''

'''Convert Octal to Decimal'''
# octal_string = input()
# decimal = 0
# power = 0

# # Traverse the octal string from right to left
# for i in range(len(octal_string) - 1, -1, -1):
#     digit = int(octal_string[i])
#     decimal += digit * (8 ** power)
#     power += 1

# print(decimal)

'''Toggle Bits After MSB'''
# n = int(input())
# msb_pos = n.bit_length() - 1
# # Create a mask with all bits set after MSB
# mask = (1 << msb_pos) - 1
# # XOR with mask to toggle bits after MSB
# result = n ^ mask
# print(result)

'''Move Zeros to End'''
# n = int(input())
# a = list(map(int,input().split()))
# l = 0
# r = len(a)-1
# while l<r:
#    if a[l] == 0 :
#       l+=1
#    elif a[r] != 0:
#       r-=1
#    else :
#       a[l], a[r] = a[r], a[l]
#       l += 1
#       r -= 1
# print(*a)

'''Count Elements Greater Than All Previous'''
# n = int(input())
# a = list(map(int,input().split()))
# max_a = a[0]
# count = 1
# for i in range(len(a)):
#    if a[i] > max_a:
#       count += 1
#       max_a = a[i]
# print(count)

'''Sort Array of 0s, 1s, 2s'''
# n = int(input())
# a = list(map(int, input().split()))
# low = 0
# mid = 0
# high = n - 1
# while mid <= high:
#    if a[mid] == 0:
#       a[low], a[mid] = a[mid], a[low]
#       low += 1
#       mid += 1
#    elif a[mid] == 1:
#       mid += 1
#    else:
#       a[mid], a[high] = a[high], a[mid]
#       high -= 1
# print(*a)

'''Product of Non-Zero Elements'''
# n = int(input())
# a = list(map(int, input().split()))
# prod = 1
# for i in range(len(a)):
#    if a[i] !=0:
#       prod *= a[i]
# print(prod)

'''Cyclically Rotate Array (First Element Fixed)'''
# n = int(input())
# a = list(map(int, input().split()))
# k = int(input())
# if len(a) > 1:
#    a[1:] = [a[-1]] + a[1:-1]
# print(*a)
