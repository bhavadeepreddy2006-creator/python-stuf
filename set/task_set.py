# Task1 : create a list with squares of numbers
# covert the list with squares of the numbers to set
# Try to repeat the squares two times add the multiples of 2 to the same set at a singele time
# separate the set with 2 diff sets multiples of 2 and squares
# now perform all the set operations on the set

# a=[]
# for i in range(1,10):
#     j=i*i
#     a.append(j)
# print(a)
# s=set(a)
# print(s)

# s.add(64)
# for i in range(1,5):
#     k=i*2
#     s.add(k)

# s.intersection(a)
# print(s)

# Task2 : Find the logest cosecutive sequence 
# input: [100,4,200,1,3,2]
# Output:[4]
# using sets
a=[100,4,200,1,3,2]
s=set(a)
longest=0
for i in s:
    if i-1 not in s:
        length=1
        while i+length in s:
            length+=1
        longest=max(longest,length)
print(longest)