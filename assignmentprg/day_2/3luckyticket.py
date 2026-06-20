# Problem Statement
# A bus conductor checks ticket numbers.
# A ticket is called lucky if:
# • 
# It is divisible by both 3 and 5
# Given a ticket number N, determine whether it is lucky.
# Input Format
# Single integer N
# Output Format
# Lucky Ticket OR Not Lucky

tno=int(input("Enter the bus ticket number:"))
b=0
a=tno
c=0
if tno%5==0:
    while a!=0:
        b=a%10
        c+=b
        a=a/10
    if c%3==0:
        print("lucky ticket")
    else:
        print("Not lucky")
