#2-m
class Phone:
    def __init__(self, brand, price):
        self.brand = brand
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, nw):
        self.__price = nw


p1 = Phone('Brand', '1200')
print(p1.price)

res = Phone('Brand', '1200')
print(res.price)

p1.price = 100
print(p1.price)
