#split the name to in a list
#join the string "_"
#Travere over the stirng and find the index of the person name starting with "A"
#print the person name 
#count the len of the name & check "a" occurence
#coutn the len of the name & check "a" occurance
#print the frn name with 30 spaces in center


# friends="sai,praveen,anil,ajay"
# separeted=friends.split(",")
# print(separeted)
# new="_".join(separeted)
# print(new)
# for i in separeted:
#     if i.startswith("s"):
#         print(i)
# print("Length of the name:",len(i))
# print("a occurence:",i.count("a"))
# print(i.center(30))


#how to revese a string without using slicing

# name=input("Enter the string:")
# rev=""
# for i in name:
#     rev=i+rev
# if name==rev:
#     print("Given string is palindrome")
# else:
#     print("Not a palindrome")

# name=input("Enter the string:")
# rev=""
# for i in name:
#     rev=i+rev
# print(rev)

# Task 1:check weather a character is alphabet or not

# str=input("Enter the char:")
# print(str.isalpha())

# A-Z==>65-90
# a-z==>97-122

# str=input("Enter the char:")
# # print(type(str))
# ch=ord(str)
# # print(ch)
# if 65<=ch>90 or 97<=ch>=122:
#     print("True")
# else:
#     print("False")


# Task 2: Find length of the string without using len() function

# str=input("Enter the char:")
# count=0
# for i in str:
#     count=count+1
# print("Lenght is:",count)

# Task 3: Printing the string with out vowels

str=input("Enter the string:")
str=str.lower()
v=["a","e","i","o","u"]
for i in str:
    if i in v:
        continue
    print(i,end="")

for i in str:
    if i.lower() not in v:
        result=i+result
    print(result)