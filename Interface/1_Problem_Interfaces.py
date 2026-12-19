# Interfaces in Low-Level Design (LLD)

# An interface is a contract that defines what a class must do, 
# without specifying how it should do it.

# In LLD, interfaces help us write flexible, loosely coupled and extensible code.

#All three perform the same operation: pay().
class CreditCard:
    def pay(self, amount):
        print(f"Paid {amount} using Credit Card")


class UPI:
    def pay(self, amount):
        print(f"Paid {amount} using UPI")


class PayPal:
    def pay(self, amount):
        print(f"Paid {amount} using PayPal")


#Imagine your payment service:
class PaymentService:

    def process_payment(self, payment_method, amount):

        if payment_method == "credit_card":
            payment = CreditCard()
            payment.pay(amount)

        elif payment_method == "upi":
            payment = UPI()
            payment.pay(amount)

        elif payment_method == "paypal":
            payment = PayPal()
            payment.pay(amount)

        else:
            print("Invalid payment method")


# Testing
service = PaymentService()

service.process_payment("credit_card", 1000)
service.process_payment("upi", 2000)
service.process_payment("paypal", 3000)

#Problem: Every time you introduce a new payment method, you need to modify PaymentService. Problem: Every time you introduce a new payment method, you need to modify PaymentService.



