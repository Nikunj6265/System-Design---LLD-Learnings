class CreditCard:

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")


class UPI:

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")


class PayPal:

    def pay(self, amount):
        print(f"Paid ₹{amount} using PayPal")



# This works perfectly fine, But there is a problem.s

class NetBanking:

    def make_payment(self, amount):
        print(f"Paid ₹{amount} using Net Banking")

# Notice the problem?
# Other payment classes use pay(), but this developer used make_payment().

# This creates a design problem.

# We need a way to ensure that every payment method follows a common structure.