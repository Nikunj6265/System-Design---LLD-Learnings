class BankAccount:

    def withdraw(self, amount):
        print("Checking account balance...")


class SavingsAccount(BankAccount):

    def withdraw(self, amount):
        #method overriding
        super().withdraw(amount) # calls the parent's withdraw() implementation through Python's method resolution order.

        print("Applying savings account withdrawal rules...")
        print(f"Withdrawing {amount}")


account = SavingsAccount()

account.withdraw(2000)