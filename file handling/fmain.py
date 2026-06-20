'''
Files  helps store data paramanently
File Handling is a process of 
1. Creating files
2. Reading the files
3. Wrinting files
4. updating files
using python

why file handling ?
Data disappers after the program ends

with files:
1. Store data perm
2. Data sharing possible
3. Reports/logs can de generated

Types of files ???
--1. Text Files:
1. .txt
2. .csv
3. .py
4. .json

--2. Binary Files
1. Images
2. Videos
3. Pdf's

# opening files
Syntax:

file = open("Filename","mode")
'''

# file = open("hasing.py","r")
# print(file)

'''
File Modes

Mode    Meaning
r       Read
w       write
a       append
x       create
r+      read + write
w+      write + read
a+      append + read
rb      read binary
wd      write binary

'''

# try:
#     file = open(r"D:\pythonprg\training\infipattern.py","r")
#     data =  file.read()
#     print(data)
#     file.close()
# except FileNotFoundError as e:
#     print("NO File found ", e)

# write mode -w
# file = open(r"D:\pythonprg\training\bin.txt","w")
# file.write("bye raa ............")
# file.close()

#creates file if not exists
#deletes the old and add new content


#append - mode: adds the data at end
# file = open(r"C:\Users\vissa\Desktop\python class\day24  16\data.txt","a")
# file.write("\nhow are you")
# file.close()


# #create mode - x
# file = open("bin.txt","x")
# #gives fileexistserror if already available

'''
#read ()
file = open("bin.txt","r")
print(file.read())
file.close()

#read line()
file = open("bin.txt","r")
print(file.readline())
file.close()

#3.readlines()-reads multiple lines
file = open("bin.txt","r")
lines = file.readlines()
print(lines)
#readlines converts into list


#write()-->write the data to file
file = open("bin.txt","w")
file.write("manish\n")
file.write("rahu\n")
file.close()


#writelines():write list data
names = ["rahul\n","anjali\n","rajesh"]
file = open("bin.txt","w")
file.writelines(names)
file.close()


# Pointer methods:
# return the current cursor position
# tell
file = open("bin.txt",'r')
print(file.tell())
file.read(5)
print(file.tell())
file.close()

# seek(): moves the cursor position
file = open("bin.txt","r")
file.seek(3)
print(file.read())
file.close()

# with open()
with open("bin.txt",'r') as file:
    print(file.read())
# automatic closing

# student record system
name = input("Enter student name : ")
marks = input("Enter marks : ")
with open("bin.txt",'r') as file:
    file.write(name + "" + marks + "\n")
print("Record saved")

#list --employee details:
employees = ["narendra 100000",
             "bala 120000",
             "moin 1000000"]
with open("newfile.txt","w") as file:
    for emp in employees:
        file.write(emp + "\n")
print("report generated")
'''

# import csv
# with open("student.csv","w",newline="") as file:
#     write = csv.writer(file)
#     write.writerow(["Name","Age","Branch"])
#     write.writerow(["Rahul",23,"CSE"])
#     write.writerow(["Sravani",24,"CSE"])

# Read CSV
# with open("student.csv",'r') as file :
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# file = open("hanuman.jpg","rb")
# data = file.read()
# print(data)
# file.close()

# file = open("var.py")
# l =  file.read()
# words = len(l.split())
# lines = len(l.splitlines())
# print(words)
# print(lines)
# file.close()

# search for a word in file
# word = input("Enter the word to search : ")
# with open("var.py","r") as file:
#     content = file.read()
#     if word in content:
#         print("Word found")
#     else:
#         print("Word not found")

# copy content from one file to another
# with open("var.py","r") as file1:
#     content = file1.read()
#     with open("varcopy.py","w") as file2:
#         file2.write(content)


# with open("bin.txt") as file:
#     content = file.read()
#     ch = len(content)
#     print(ch)

'''
Student Record management:
A college wants to maintanin student records permantnly
write a python progrma to 
1. accept student_name and marks
2. stores records in file
name student.txt
3. display all records

'''

# class stumanger:
#     def add_student(self):
#         try:
#             name = input("Name : ")
#             marks = input("Marks : ")
#             with open("student.txt", 'w') as file:
#                 file.write(name +" "+ marks)
#             print("record saved")
#         except Exception as e:
#             print(e)
#     def display_records(self):
#         try:
#             with open("student.txt",'r') as file1:
#                 content = file1.read()
#                 print("student records: ", content)
#         except Exception as e:
#             print(e)
# o = stumanger()
# o.add_student()
# o.display_records()



