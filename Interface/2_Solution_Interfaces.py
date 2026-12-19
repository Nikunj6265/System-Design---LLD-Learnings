# Solution: Introduce an interface

# Instead of depending on individual payment classes, define a common contract.

from abc import ABC, abstractmethod


class PaymentInterface(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


# This interface says:

# Any class implementing PaymentInterface must provide a pay() method.

class CreditCard(PaymentInterface):

    def pay(self, amount):
        print(f"Paid {amount} using Credit Card")


class UPI(PaymentInterface):

    def pay(self, amount):
        print(f"Paid {amount} using UPI")


class PayPal(PaymentInterface):

    def pay(self, amount):
        print(f"Paid {amount} using PayPal")

# Now our payment service becomes:

class PaymentService:

    def __init__(self, payment_method: PaymentInterface):
        self.payment_method = payment_method

    def process_payment(self, amount):
        self.payment_method.pay(amount)


# Usage 

payment = UPI()

service = PaymentService(payment)

service.process_payment(1000)