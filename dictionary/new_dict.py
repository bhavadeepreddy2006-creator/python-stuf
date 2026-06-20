# What is dictionary ?
#     it is a data structure in python which stores key : value pairs

# list --> collecetion of ordered elements
# mutable --> can be modified
# tuple --> collection of ordered elements
# imutable ==> cannot be modified

# dict: collection of key value pairs
# it is a mutable data structure(can also be modified)
# At the same time dict is immutable i.e. keys are mutable and values are mutable 
# Dict doesnot allow duplicates of key in the same dict
# There is no fixed indexing in dict
# completly dependent on the keys
# The time complecity for serching in is O(1)

        # key:Value
        # 08 :"Bhavadeep"
        # dict : {}

# why we use dictionary ?
# when the data is 
# labled 
# properties
# mapping the relationship

# list =["Manish","08",28]
# creation of dictionary
student = {
    "Name" : "Manish",
    "RollNo" : "08",
    "Age" : 28

}
# print(student)


# Second method to create dictionary

student1 = dict(Name = "Ramya",Age = 21,Dept = "CSE")
# print(student1)

# print(student1["Name"])
# print(student1["Age"])

# feature             list        dict
# ordered             yes         no
# access(indexing)    yes         kesy no
# arr[0]              yes         students["keys"]

# employee = {}
# employee["Name"] = "deepu"
# employee["age"] = 21
# print(employee)
# mutaiaing the dict using key
# employee["age"] = 19
# print(employee)

# deleting the key value pari completely from the dict
# employee.pop("age")
# print(employee)
# # methon
# del student1["Dept"]
# print(student1)


# Dictionay methond

print(student.keys())

print(student.values())

print(student.items())

print(student.get("Name"))

# updating a dict
student.update({"Branch" : "CSE", "College" : "City"})
print(student)

# Removing last element form the lsit
student.popitem()
print(student)

for i in student.values():
    print(i)

for key,values in student.items():
    print(key," : ",values)

# Nested dictionarys
students={
    "s1":{
        "Name":"Rajesh",
        "Dept":"CSE"
    },
    "s2":{
        "Name":"Deepthi",
        "Dept":"CSE"
    }
}
# calling only one value form one dictionay
print(students["s1"]["Name"])

# list insde a dictionary
result ={
    "Name" : "BAbu",
    "Marks" : [10,5,9,25]
}
print(result)

# we can store mutilple dict in a list
lst = [
    # 0
    { "Name":"Rajesh","Branch":"cse"},
    # 1
    { "Name":"prasedh","Branch":"DS"}
]
print(lst)
# printing values from the list dict 
print(lst[0]["Branch"])

# Dict comprehension
# {Key:value for variables in iterable}

squares = {x:x*x for x in range(1,11)}
print(squares)

# key:Rules
# int 
# string
# tuple
# list -->no
# dictionary

# student ={
#     1:"hello",
#     "Roll":"08",
#     (1,2) : "TUple",
#     [1,2,3] : "List", #mutable
#     {"Name":"Manish"}:"Hello"# can not be used
# }

b = student.copy()
print(b)

student["RollNo"]=9
print(student)
print(b)

c=student

student["RollNo"]=11
print(student)
print(c)


# why dic is faster

# Hashing dict stores the data in hashtable
# time cplexity
# serching
# inset,deleting

