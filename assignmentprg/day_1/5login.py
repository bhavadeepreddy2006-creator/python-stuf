username=int(input("Enter username: "))
password=input("Enter password: ")
count=0
if(len(password)<8):
    print("WARNING: Weak password")
    if(username==1234 and password=="1234"):
        print("Login successful")
    else:
        print("Login failed")
        count+=1
        if(count==3):
            print("User blocked")


'''
#If login fails 3 times, then block the user
attempts=0
while(attempts<3):
    username=eval(input("Enter username:"))
    password=eval(input("Enter password"))
    if(username=="admin" and password=="admin123"):
        print("Login successful")
        break
    else:
        print("Login failed")
        attempts+=1
if(attempts==3):
    print("User blocked")
'''


