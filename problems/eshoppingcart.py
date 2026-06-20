'''
task4:
ecommerce shopping cart 
create a class shoppingcart
features:
1.private var -__total
2.add items
3.remove the items
4.apply discount


rules:
1.total should never become zero
2.discount only if total > 1000
methodes
1.add_item(price)
2.remove_item(price)
3.apply_discount(percent)
4.get_total()

'''

class ShoppingCart:
    def __init__(self):
        self.__total = 0
    def add_item(self,price):
        if price > 0:
            self.__total += price
    def remove_item(self,price):
        if price <= self.__total:
            self.__total -= price
    def apply_discount(self,percent):
        if self.__total > 1000:
            self.__total -= (self.__total*percent/100)
    def get_total(self):
        return self.__total
n = int(input())
cart = ShoppingCart()
for _ in range(n):
    price = float(input())
    cart.add_item(price)
remove_price = float(input())
cart.remove_item(remove_price)
discount = float(input())
cart.apply_discount(discount)
print(cart.get_total())