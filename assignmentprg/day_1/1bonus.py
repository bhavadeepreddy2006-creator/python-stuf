sal=int(input("Enter salary:"))
exp=int(input("Enter exp:"))
if (exp>=5):
    if(sal<30000):
        bonus=sal*0.2
        sal=sal+bonus
        print(bonus)
        print(sal)
    elif(30000<sal<50000):
        bonus=sal*0.15
        sal=sal+bonus
        print(bonus)
        print(sal)
    elif(sal>50000):
        bonus=sal*0.1
        sal=sal+bonus
        print(bonus)
        print(sal)
else:
    bonus=sal*0.05
    sal=sal+bonus
    print(bonus)
    print(sal)
