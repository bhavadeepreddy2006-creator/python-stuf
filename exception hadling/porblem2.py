'''
An ecomers company validate order processing 
The system should accept:
1.product stock
2.payment status
3.delivery address
raise exception if :
1.stock unavailable
2.payment is empty
3.address is empty
if all validations pass:
print("Order succesfully placed)

'''

class OutOfStock(Exception):
    pass
class PaymentFailed(Exception):
    pass
class NoAddress(Exception):
    pass
class flipcom:
    def __init__(self, stock):
        self.stock = stock
    def product(self):
        cart = int(input("Enter the no of items required : "))
        payment = bool(input("Enter payment staus (true/false) : "))
        address = bool(input("Enter address (true/false) : "))
        try:
            if self.stock != 0:
                self.stock -= cart
            elif self.stock <= 0:
                raise OutOfStock("Sorry, Product is out of stock")
            if payment == False :
                raise PaymentFailed("Payment is not yet done or Failed")
            if address == False :
                raise NoAddress("Address is not Entered, Please Kindly Enter Address")
        except (OutOfStock, PaymentFailed, NoAddress) as e:
            print(e)
        else:
            print("Order placed succesfully. Thank You ! (^_^)")
stock = int(input("Enter the stock : "))
f = flipcom(stock)
f.product()