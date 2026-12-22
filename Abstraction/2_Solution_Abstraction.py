class CreditCard(PaymentMethod):

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")


class UPI(PaymentMethod):

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")


class PayPal(PaymentMethod):

    def pay(self, amount):
        print(f"Paid ₹{amount} using PayPal")


class NetBanking(PaymentMethod):
    pass


net_banking = NetBanking() # raise an error - TypeError: Can't instantiate abstract class NetBanking with abstract method pay

# You don't need to know:
# - How the payment gateway connection works.
# - How card details are validated.
# - How the transaction is processed.