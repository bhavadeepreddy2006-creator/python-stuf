# A mobile phone battery decreases every hour.
# You are given:
# • 
# • 
# Initial battery percentage
# Battery usage per hour
# Keep reducing battery until it becomes less than or equal to 20.
# Input Format
# First line contains integer battery
# Second line contains integer usage
# Output Format
# Hours: X
# Battery Left: Y

ib=int(input("Enter initial battery persentage:"))
ub=int(input("Enter Battery usage per hour:"))
time=0

while 20<=ib<=100:
    ib=ib-ub
    time+=1

print("Hours:",time)
print("Battery Left:",ib)