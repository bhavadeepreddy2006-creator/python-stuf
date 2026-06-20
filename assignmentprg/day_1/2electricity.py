# units=eval(int(input("Enter no.of units:")))
# bill=0
# if(units>=100 ):
#     bill=units*2
#     units=units-100
# elif(units>=200):
#     bill=bill+(units)


#Take the units as inputs
units =int(input("Enter the units:"))

if (units <=100):
    #Bill for the first 100 units
    bill=units *5
elif( units <=200):
    #first 100 units will be 5/unit
    #next 100 units will be 7/unit
    bill=(100*5)+((units -100)*7)
else:
    #first 100 units ---->5/unit
    #next 100 units ------>7/unit
    #above 200 units ---->10/unit
    bill=(100*5)+(100*7)+((units -200)*10)
print("Final bill Amt:",bill)