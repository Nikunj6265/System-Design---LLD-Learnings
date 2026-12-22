from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CreditCard(Payment):

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")


class UPI(Payment):

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")

# Here, the Payment interface (implemented using an abstract base class in Python) forces child classes to implement the pay() method.

def process_payment(payment_method):
    payment_method.pay(500)


process_payment(CreditCard())
process_payment(UPI())

# - Interface tells us: What should a class implement?
# - Polymorphism tells us: How can different objects behave differently through the same method call?