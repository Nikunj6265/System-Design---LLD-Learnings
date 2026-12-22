class CreditCard:

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card")


class UPI:

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")


class PayPal:

    def pay(self, amount):
        print(f"Paid ₹{amount} using PayPal")

class ApplePay:

    def pay(self, amount):
        print(f"Paid ₹{amount} using Apple Pay")


def process_payment(payment_method):

    payment_method.pay(500)


credit_card = CreditCard()
upi = UPI()
paypal = PayPal()


# We wrote only one function:-

process_payment(credit_card)
process_payment(upi)
process_payment(paypal)

apple_pay = ApplePay()

process_payment(apple_pay)



# -------------------------------------- Polymorphism Through Inheritance ------------------------------------

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


def make_sound(animal):
    animal.sound()


dog = Dog()
cat = Cat()

make_sound(dog)
make_sound(cat)