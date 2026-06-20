'''
password manager:
create a class password manager
Rules:
1. minimum 8 characters
2. one uppercase
3. one lowercase
4. one digit

if invalid:
    invalied or week password

else :
    password set successfully

Example: "Manish123"
output: password set successfully

'''

# class passwordManager:
#     def __init__(self):
#         self.__password = ""

#     def set_password(self,password):
#         if len(password) >= 8 and any(x.isupper() for x in password) and any(x.islower() for x in password) and any(x.isdigit() for x in password):
#             self.__password = password
#             print("Password set successfully")
#         else:
#             print("Invalid or weak password")
# password = input("Enter the password : ")
# pm = passwordManager()
# pm.set_password(password)
'''

            OR

'''
class passwordManager:
    def __init__(self):
        self.__password = ""

    def set_password(self,password):
        if len(password) >= 8 :
            self.__password = password
        else:
            print("Invalid or weak password")
        upper =  False
        lower = False
        digit = False

        for ch in self.__password:
            if ch.isupper():
                upper = True
            elif ch.islower():
                lower = True
            elif ch.isdigit():
                digit = True
        if upper and lower and digit :
            print("Password set successfully")
        else:
            print("Invalid or weak password")

password = input("Enter the password : ")
pm = passwordManager()
pm.set_password(password)

