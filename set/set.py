# what is set?
# collection of unordered unique elements
# -> unordered
# -> unique(never allows duplications)

# why set?
# -> Fast searching  Time complexity is O(1)
# -> Duplicates romoval

# How to create a set?

# 1st Method
numbers = {1,2,3,4,2,5,2,6}
print(numbers)
print(type(numbers))

#2nd Method
s=set([1,8])
print(s)
print(type(s))

#To crete an empty set
s=set()

#checking the mutability
#numbers[0]=10 #no assignment is accepted

#Because set has no indexing
numbers.add(10)
print(numbers)


# Multiple elements addition:
s.update([1,8,9,2,3,4,5,7,15,12,13,14,11])
print(s)

# Deleting an element from the set
s.remove(2)
print(s)
# print(s.remove(10))
# Discard
print(s.discard(10))

# pop deletes random elements from the set
s.pop()

print(12 in s)

# what is hashing?
# hashing will convert data into the unique hash value

# python uses:
# 1.hash tables
# 2.hash functions
# target =10
# set = {1,2,3,4,10}
# unlike linear search 
# hash(10)
# it directly jump to target

# search,insert, delete-->O(1)

a={1,2,3,4,5}
b={6,7,8,9,10}
print(a|b)
print(a.union(b))

a={1,4,6,8,7,9}
b={4,7,1,6,9,3,8}
print(a&b)
print(a.intersection(b))
