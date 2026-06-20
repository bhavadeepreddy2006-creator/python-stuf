'''
A company wants to create a file analyzer tools
The program should accept 
1. The file name form the user 
2. Permision denied
3. empty file 
Disply:
numbers of lines
number of words
number of chacters

'''


# class PermissionDenied(Exception):
#     pass
# class EmptyFile(Exception):
#     pass
# try:
#     file_name = input("Enter the file name: ")
#     with open(file_name, 'r') as file:
#         content = file.read()
#         if not content:
#             raise EmptyFile("The file is empty")
#         lines = content.splitlines()
#         words = content.split()
#         characters = len(content)
#         print("Number of lines:", len(lines))
#         print("Number of words:", len(words))
#         print("Number of characters:", characters)
# except PermissionError:
#     print("Error: Permission denied. You do not have access to this file.")
# except EmptyFile as e:
#     print("Error:", e)



'''              OR                  '''



# class EmptyFileError(Exception):
#     pass
# class FileAnalyzer:
#     def analyzer(self,filename):
#         try:
#             file = open(filename)
#             content = file.read()

#             if content.strip() == "":
#                 raise EmptyFileError("File is empty")
#             lines = len(content.splitlines())
#             words = len(content.split())
#             characters = len(content)
#             file.close()
#             # Disply the outputs
#             print("Lines : ",lines)
#             print("Words : ",words)
#             print("characters : ",characters)

#         except (FileNotFoundError, EmptyFileError, PermissionError) as e:
#             print(e)

# filename = input("Enter the fileName : ")
# f = FileAnalyzer()
# f.analyzer(filename)