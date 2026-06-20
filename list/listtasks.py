# Task1 : traverse the list and print square of the elemnts using another list
# l=list(map(int,input().split()))
# largest_num = []
# for i in l:
#     largest_num.append(i*i)        
# print(largest_num)

# Task2: check weather the given key exist in list
# b=[10,20,30,40]
# found=False
# key=eval(input("Enter the key to be checked for:"))
# for i in b:
#     if i==key:
#         found=True
#         break
# if found:
#     print("Element is present")
# else:
#     print("Element does not exist")

# Task3: Find the common elements in both list
# a=[1,2,3,4,5]
# b=[3,4,5,6,7,8]
# print("Common elements: ",end="")
# for i in a:
#     if i in b:
#         print(i,end=" ")


# Task4: swap the fisrt and last elements on the list
# l=list(map(int,input().split()))
# l[0],l[-1]=l[-1],l[0]
# print(l)

# Task5 : print larges number in the tuple
# t=(10,20,30,40)
# max=0
# for i in t:
#     i>max
#     max=i
# print(max)

# Task6 : changeing the tuple to list
# t=(10,20,30,40)
# l=list(t)
# print(l)
# print(type(l))

# Task7 :Find the avg of list
# Note: Take the list as an input form user
# l=list(map(int,input().split()))
# avg=0
# sum=0
# count=0
# for i in l:
#     sum+=i
#     count+=1
# avg=sum/count
# print("The avg is: ",avg)

# Task8: Find all the ood numbers in the lsit
# Note: Take the list as an input form user
# l=list(map(int,input().split()))
# s=[]
# for i in l:
#     if i%2!=0:
#         s.append(i)
# print(s)

# print("odd elements: ",end="")
# for i in l:
#     if i%2!=0:
#         print(i,end=" ")

# Task9: Find the sum of all digits in each element of the list
# l=list(map(int,input().split()))
# s=[]
# for i in l:
#     k=0
#     while i!=0:
#         k=i%10
#         i=i//10
#         k+=i
#     s.append(k)
# print(s)

# Task10: Find the smallest even number in the list
# n = int(input())
# l=list(map(int,input().split()))
# s=999999
# for i in l:
#     if i%2==0:
#         if i<s:
#          s=i
# print(s,end=" ")

#  Task10: Find the element grater than avg
# l=list(map(int,input().split()))
# avg=0
# sum=0
# count=0
# for i in l:
#     sum+=i
#     count+=1
# avg=sum/count
# print("The avg is: ",avg)
# count=0
# for i in l:
#    if i>avg:
#       count+=1
# print("The no greater than avg:",count)

# Task11 : Replacing first element with last element in the list
# l=list(map(int,input().split()))
# max=max(l)
# min=min(l)
# print(max-min)
# a=l[-1]-l[0]
# print(a)

# Task12 : Finding avg of the total elements in the given list
# l=list(map(int,input().split()))
# count=0
# for i in l:
#     k=0
#     if i!=0:
#         k=i%10
#         if k==5:
#             count=count+1
#             continue
# print(count)


# Task13 :Replacing negative values with 0(zero)
# l=list(map(int,input().split()))
# s=[]
# for i in l:
#     k=0
#     while i<0:
#         i=0
#     s.append(i)
# print(s)

# Task14 :Multiplication of all numbers 
# l=list(map(int,input().split()))
# mul=1
# for i in l:
#     mul*=i
# print(mul)

# Task15 :Find the no of elements greater than previous
# l=list(map(int,input().split()))
# i=0
# s=[]
# for l[i] in l:
#     if l[i]>l[i-1]:
#         c=True
#     else:
#         c=False
#     s.append(c)
# print(s)

# Task16 :Count the multiples of 3
# l=list(map(int,input().split()))
# i=0
# c=0
# for l[i] in l:
#     if l[i]%3==0:
#         c+=1
# print(c)

# Task17 : Find the absolute diff b/w first elemet and last element in the list
# l=list(map(int,input().split()))
# print(abs(abs(l[0])-abs(l[-1])))

# Task17 :Print the unique elements in the the list(unique---->elements which only appear once in a list)
# l=list(map(int,input().split()))
# s=[]
# for i in l:
#     if l.count(i)==1:
#         s.append(i)
# print(s) 

# Task18 :movie all the negative numbers to the left
# l=list(map(int,input().split()))
# l.sort()
# print(l)

# approch 2
# n=[]
# p=[]
# result=[]
# for i in l:
#     if i<0:
#         n.append(i)
#     elif i>0:
#         p.append(i)
# result=n+p
# print(result)
# * is used to unpack list 

# Task19 :Find the frequency of the element in the list
# Eg:
# input:[1,2,2,3,3,3]
# output:[1,2,3]
# l=list(map(int,input().split()))
# s=[]
# freq={}
# for i in l:
#     if i in freq:
#         freq[i]=freq[i]+1
#     else:
#         freq[i]=1
# print(freq)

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