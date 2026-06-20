s1=int(input("Enter length of side 1"))
s2=int(input("Enter length of side 2"))
s3=int(input("Enter length of side 3"))

if(s1==s2) and (s2==s3):
    print("Equilateral Triangel")
elif(s1==s2 or s1==s3 or s3==s2):
    print("Isocelas Trinangle")
else:
    print("Scalen Triangle")