pin= int(input("Enter your pin:"))
balence=20000
if(pin==1234):
    print("Cash Withdrawl")    
    amount=int(input("Enter amount to withdraw:"))
    if(amount<=balence and amount%100==0):
        balence=balence-amount
        if(balence>=1000):
            print("Please collect your cash")
            print("Your remaining balance is",balence)
        else:
            print("Insufficient balance")
    else:
        print("Insufficient balance")