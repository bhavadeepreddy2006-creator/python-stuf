c,r = map(int,input("Enter the no of rows and columns : ").split())
# c = int(input("Enter the no of columns : "))

for i in range(r):
    for j in range(c):
        if i == 0 and j == 0:
            print("/",end="")
        elif i == 0 and j == 1:
            print("\\",end="")
        elif i >= 1 and j == 0 and i != r-1:
            print("@",end="")
        elif i >= 1 and j == c-1 and i != r-1:
            print("&",end="")
        elif i == r-1 :
            print("#",end="")
    print()