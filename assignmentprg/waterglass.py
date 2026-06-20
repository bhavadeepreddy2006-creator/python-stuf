#claps=list(map(int,input().strip()))

'''
list -->[10,20]

'''
# Problem Statement
# A fitness app tracks daily water intake.
# You are given:
# • Number of glasses consumed each hour
# Stop counting when total glasses become greater than or equal to 8.
# Input Format
# First line contains integer N
# Second line contains N integers
# Output Format
# Hours: X
# Water Intake: Y

#read number of hours
n=int(input("Enter the no.of hours:"))
#read the glasses counsumed
glasses=list(map(int,input().strip()))
#store total no of glass water
total=0
#count of hours
hours=0
#loop though each glass of water
for glass in glasses:
    #add water intake
    toatal=toatal+glass
    #Increment the hours count

    hours=hours+1

    if toatal >8:
        break
print(hours)
print(total)