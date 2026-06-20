# Problem Statement
# A small robot is moving through 
# If divisible by 2: +5 energy.
# If divisible by 3: -2 energy.
# N checkpoints. At each checkpoint:
# If divisible by both: apply both.
# Start with 0 energy. Calculate final energy after visiting 1 to N.
# Input Format
# A single integer 
# Constraints
# N .
# 1 <= N <= 100000

n=int(input("Enter the checkpoint number:"))
energy=0
while n!=0:
    if (n%2==0) and (n%3==0):
        energy+=5
        energy-=2
    elif n%2==0:
        energy+=5
    elif n%3==0:
        energy-=2
    print("The curent energy is:",energy)
    n=int(input("Enter the next checkpoint number:"))
print("Final energy of the robo is:",energy)