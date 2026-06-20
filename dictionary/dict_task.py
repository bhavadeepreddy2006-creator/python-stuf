# Task1 : Find the frequency of the words
# text = "apple banana pineapple strawberry banana apple"
# text = text.split()
# freq={}
# for ch in text:
#     if ch in freq:
#         freq[ch]+=1
#     else:
#         freq[ch]=1
# print(freq)

# Task2 : Create a dictionary with employe detailes then add brach and phone number at a time
# fetch all the key and values using loops make sure to copy before deleting any pair then pop the last added pair
# Then print the pairs before deleting

# emploee1 = {
#         "empname":"one",
#         "Salary":"20000"
#     }
# emploee2 = {
#         "empname":"two",
#         "Salary":"30000"
#     }
# emploee1.update({"Brach":"hyd","phno":"123456"})
# emploee2.update({"Brach":"hyd","phno":"123456"})
# print("employee1")
# for key,value in emploee1.items():
#     print(key ,":",value)
# print("employee2")
# for key,value in emploee2.items():
#     print(key ,":",value)
# e1=emploee1.copy()
# e2=emploee2.copy()
# emploee1.popitem()
# emploee2.popitem()
# print(e1)
# print(e2)
# print(emploee1)
# print(emploee2)


# Addon make the emploee a nested dic with multiple employees each employee should have a task list with a=[1,2,3]
# Then print the key value usiing looping
 


# Task3 : Group anagram
# input:["eat","tea","tan","ate","nat","bat"]
# output:[[eat,tea,ate],[tan,nat],[bat]]
# text = ["eat","tea","tan","ate","nat","bat"]
# groups={}
# for word in text:
#     key = "".join(sorted(word))
#     if key in groups:
#         groups[key].append(word)
#     else:
#         groups[key]=[word]

# print(list(groups.values()))

# Task4 : top k frequent elements
i=[1,1,1,1,2,2,3]
k=2
freq={}
for j in i:
    if j in freq:
        freq[j]+=1
    else:
        freq[j]=1
result =sorted(freq,key=freq.get, reverse=True) #sorting the dict based on the values and getting the keys in reverse order

print(result[:k])
