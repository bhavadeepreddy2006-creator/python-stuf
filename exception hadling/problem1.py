# a university wants to automate student
# result processing
# the program should accept:
# 1.marks of 5 subjects
# 2.raise exception
# if
# 1.marks are negative
# 2.marks exceed 100
# 3.non numeric input
# 4.calculate average and grade
# rules:
# avg >= 75 ->distinction
# avg >= 60 ->first class
# avg >= 40 ->pass


# class InvaliedMarks(Exception):
#     pass
# class MarksExced(Exception):
#     pass
# class NonNumericInput(Exception):
#     pass

# s_name = input("ENter students name :")
# s_no = int(input("Enter no of subjects:"))
# s_marks = []
# for _ in range(s_no):
#     try:
#         mark = int(input(f"Enter marks fo subject {_+1}: "))
#         if mark < 0:
#             raise InvaliedMarks("Marks cannot be negative")
#         if mark > 100:
#             raise MarksExced("Marks cannot exceed 100")
#         if not isinstance(mark, (int, float)):
#             raise NonNumericInput("Marks must be numeric")
#     except (InvaliedMarks, MarksExced, NonNumericInput) as e:
#         print("Error:", e)
#     else:
#         s_marks.append(mark)
# if s_marks:
#     average = sum(s_marks)/len(s_marks)
#     print(average)
#     if average >= 75:
#         print("Distinction")
#     elif average >= 60:
#         print("First Class")
#     elif average >= 40:
#         print("Pass")
#     else:
#         print("Fail")

        # OR

# class Invalidmarkserror(Exception):
#     pass
# class Student:
#     def __init__(self):
#         self.marks = []
#     def input_marks(self):
#         try:
#             for i in range(5):
#                 marks = int(input(f"enter subject {i+1} marks"))
#                 if marks <  0 or marks > 100:
#                     raise Invalidmarkserror("marks should be blw 0 and 100 ")
#                 self.marks.append(marks)
#             average = sum(self.marks)/5
#             print("average:",average)
#             if average >= 75:
#                 print("distinction")
#             elif average >= 60:
#                 print("first class")
#             elif average >= 40:
#                 print("pass")
#             else:
#                 print("fail")
#         except ValueError:
#             print("only numerics are allowed")
#         except Invalidmarkserror as e:
#             print(e) 
# o = Student()
# o.input_marks()
