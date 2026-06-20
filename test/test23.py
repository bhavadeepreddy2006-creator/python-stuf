# sample output:
# * * * * * * 
#  * * * * * 
#   * * * * 
#    * * * 
#     * * 
#      * 

# print("First Program")
# k= int(input("Enter the value:"))
# for i in range(k+1):
#     for s in range(i):
#         print(" ",end="")
#     for j in range(k-i+1):
#         print("*",end=" ")
#     print()

#sample output:

#      1 
#     1 2 
#    1 2 3 
#   1 2 3 4 
#  1 2 3 4 5 

# print("second program")
# k= int(input("Enter the value:"))
# for i in range(1,k+1):
#     for s in range(k-i+1):
#         print(" ",end="")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()

# 1.First 2hours --->30 per hour
# 2.next 3hours --->50 per hour
# 3.above 5hours --->80 per hour
# constraints:
# if total_parking_fee >500:
#     add maintenance charge of 15%
# if duration <=1hour:
#     provide discount of Rs.20

# print("Third program")
# t=float(input("Enter the time:"))
# fee=0
# float(fee)
# disc=20
# ch=0
# k=t
# if (t<=2):
#     fee=2*30
# elif(t<=5):
#     fee=60+(t-2)*50
# else:
#     fee=60+150+(t-5)*80
# if(fee>=500):
#     ch=fee//15
#     fee+=ch
#     print("Charge:",ch)

# if k<=1:
#     fee-=disc
#     print("Discount:",disc)


# print("Parking fee: ",fee)

# a = 5
# a += 2 * 3
# print(a)

print(type(10.5))