# Now let say we need to add new payment type
# we can add new subclasses for each different payment types
# and then use that
from abc import ABC, abstractmethod


class Order:
    def __init__(self):
        self.items = []
        self.quantities = []
        self.prices = []
        self.status = "open"
    def add_item(self, name, quantity, price):
        self.items.append(name)
        self.quantities.append(quantity)
        self.prices.append(price)
    def total_price(self):
        total = 0
        for i in range(len(self.prices)):
            total += self.quantities[i] * self.prices[i]
        return total
    def set_status(self,status):
        self.status = status


class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self,order,security_code):
        pass

class DebitPaymentProcessor(PaymentProcessor):
    def pay(self,order,security_code):
        print("Processing debit payment type")
        print(f"Verifying security code: {security_code}")
        order.set_status("paid")

class CreditPaymentProcessor(PaymentProcessor):
    def pay(self, order, security_code):
        print("Processing credit payment type")
        print(f"Verifying security code: {security_code}")
        order.set_status("paid")



order = Order()
order.add_item("Keyboard", 1, 50)
order.add_item("SSD", 1, 150)
order.add_item("USB cable", 2, 5)

print(order.total_price())
payment = DebitPaymentProcessor()
payment.pay(order=order, security_code="0372846")

# although above we increased cohesion like order have single respo. and PaymenntPRocessor also has single resp but
# we introduced coupling