from abc import ABC, abstractmethod

# we should be able to replace objects and instances of program with
# their subclasses without loosing accuracy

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


class PaymentProcessor(ABC):

    @abstractmethod
    def pay(self, order):
        pass


class DebitPaymentProcessor(PaymentProcessor):
    def __init__(self,security_code):
        self.security_code = security_code
    def pay(self, order):
        print("Processing debit payment type")
        print(f"Verifying security code: {self.security_code}")
        order.status = "paid"


class CreditPaymentProcessor(PaymentProcessor):
    def __init__(self,security_code):
        self.security_code = security_code
    def pay(self, order):
        print("Processing credit payment type")
        print(f"Verifying security code: {self.security_code}")
        order.status = "paid"


class PaypalPaymentProcessor(PaymentProcessor):
    def __init__(self,email):
        self.email = email
    def pay(self, order):
        print("Processing paypal payment type")
        print(f"Using email address: {self.email}")
        order.status = "paid"
# what if instead of security code it should be email and if we sent email
# it's not doing any verification on mail vs security code
# so we are violating the subs principle
# so we initialise the constructor in which it verifies 

order = Order()
order.add_item("Keyboard", 1, 50)
order.add_item("SSD", 1, 150)
order.add_item("USB cable", 2, 5)
print(order.total_price())
payPalProcessor = PaypalPaymentProcessor(email="abcde@gmail.com")
payPalProcessor.pay(order)

print(isinstance(2,int))
print(isinstance(payPalProcessor,PaypalPaymentProcessor))
print(isinstance(payPalProcessor,PaymentProcessor))
