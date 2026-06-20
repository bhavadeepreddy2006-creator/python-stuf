amt=int(input("Enter cart value:"))
prime=input("Enter membership status:")
disc=0
adisc=0

if (amt>=5000):
    disc=amt*0.25
elif(amt>=3000):
    disc=amt*0.15
elif(amt>=1000):
    disc=amt*0.1
else:
    print("no disc")
    disc=0

prime=prime.lower
if(prime=="yes"):
    adisc=amt*0.5

gst=amt*0.18

discount=disc+adisc
print("Discount applyed:",discount)
print("GST :",gst)

famt=amt-discount
famt=famt+gst

print("Final Amount:",famt)
