from abc import ABC, abstractmethod

# we should have several interfaces not one general
# now we include twofactor auth in payment processor
# now in credit Cards dont have 2 factor auth
# paypal also dont support
# in the pay method it should verify the auth first

# we can also add the auth method in one abs class
# which we have created and put every concept over there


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

    @abstractmethod
    def auth_sms(self, code):
        pass


class DebitPaymentProcessor(PaymentProcessor):
    def __init__(self,security_code):
        self.security_code = security_code
        self.verified = False

    def pay(self, order):
        if not self.verified:
            raise Exception("Not authorized")
        print("Processing debit payment type")
        print(f"Verifying security code: {self.security_code}")
        order.status = "paid"

    def auth_sms(self, code):
        print(f"Verifying SMS code {code}")
        self.verified = True

class CreditPaymentProcessor(PaymentProcessor):
    def __init__(self,security_code):
        self.security_code = security_code

    def pay(self, order):
        print("Processing credit payment type")
        print(f"Verifying security code: {self.security_code}")
        order.status = "paid"

    def auth_sms(self, code):
        raise Exception("Credit card payments don't support SMS code authorization.")


class PaypalPaymentProcessor(PaymentProcessor):
    def __init__(self,email):
        self.email = email
        self.verified = False

    def pay(self, order):
        if not self.verified:
            raise Exception("Not authorized")
        print("Processing paypal payment type")
        print(f"Using email address: {self.email}")
        order.status = "paid"

    def auth_sms(self, code):
        print(f"Verifying SMS code {code}")
        self.verified = True

order = Order()
order.add_item("Keyboard", 1, 50)
order.add_item("SSD", 1, 150)
order.add_item("USB cable", 2, 5)

print(order.total_price())
processor = PaypalPaymentProcessor(email="abcde@gmail.com")
processor.auth_sms("ABC321")
processor.pay(order)