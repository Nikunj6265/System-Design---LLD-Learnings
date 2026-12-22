# Each payment method performs a payment, but the internal implementation is different.

class CreditCard:

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")


class UPI:

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")


class PayPal:

    def pay(self, amount):
        print(f"Paid ₹{amount} using PayPal")


credit_card = CreditCard()
upi = UPI()
paypal = PayPal()

credit_card.pay(500)
upi.pay(500)
paypal.pay(500)


# This works perfectly.

# But there is a problem.

# What if your application has 50 different payment methods?

# You might need to write separate code for each payment method.