#largest of 4 numbers 
#1. logical operatirs and coditions
a=int(input("Enter a value:"))
b=int(input("Enter b value:"))
c=int(input("Enter c value:"))
d=int(input("ENter d value"))

if (a>b and a>c and a>d):
    print("a is largest ")
elif(b>a and b>c and b>d):
    print("b is largest")
elif(c>a and c>b and c>d):
    print("c is largest")
else:
    print("d is largest")