# Problem Statement
# A digital door opens only if the entered number is equal to 7.
# The user gets maximum 3 attempts.
# If correct number is entered: Door Opened
# Otherwise: Access Denied
# Input Format
# Three integers representing user attempts
# Output Format
# Door Opened OR Access Denied
# Constraints
# 1 ≤ Number ≤ 100
# Sample Input
# 3
# 5
# 7
# Sample Output
# Door Opened


op="7" 
up=""
i=1
while up!=op and i<=3:
    up=input("Enter the password:")
    i+=1
    if(up!=op):
        print("access denied")
    else:
        print("Door Opened")
    