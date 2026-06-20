# Iterators:
# GIves one element at a time on demand

# pyhton refers this iterators because of its memory efficiency and controlled access


# Iterable : It is an object that can be looped
# 1. List
# 2. Tuple
# 3. Set
# 4. Dict
# 5. String

# Examples:
# nums = [10,20,30,40,50]
# for i in nums:
#     print(i)

# Sysntax of Iterator :

# iterabel_object = [1,2,3,4]
# it = iter(iterabel_object)
# print(it)
# print(next(it))
# # element printed them pause
# print(next(it))
# print(next(it))

# how loop in python works internaly

# Generally iterator will be used internally

# i.e. iter(), next()

# nums = [1,2,3,4]
# it = iter(nums)
# while True:
#     try:
#         x = next(it)
#         print(x)
#     except StopIteration:
#         break

# name = "python"
# it = iter(name)
# print(it) # <str_ascii_iterator object at 0x000002B30E8852A0>
# print(next(it))

# d = {"a":10, "b":20}
# it = iter(d)
# print(next(it))
# print(next(it))


# Huge Memory Iterator approch

nums = iter(range(100000))
# only the current element will be procedded
# creating a custom ierator
# count

class Count:
    # constructor
    def __init__(self, limit):
        self.num = 1
        self.limit = limit
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.num > self.limit :
            raise StopIteration
        x =  self.num
        self.num += 1
        return x
c = Count(5)

for i in c:
    print(i)

# Create a customme iterato for printing even numbers

# class Count:
#     def __init__(self, limit):
#         self.num = 0
#         self.limit = limit
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.num > self.limit :
#             raise StopIteration
#         x =  self.num
#         self.num += 2
#         return x
# c = Count(5)

# for i in c:
#     print(i)
 
 