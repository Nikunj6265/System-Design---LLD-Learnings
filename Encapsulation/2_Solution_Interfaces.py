# With Encapsulation.

class BankAccount:

    def __init__(self, balance):
        # Protecting the data
        self.__balance = balance

    #Providing controlled access
    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount
            print(f"Deposited: ₹{amount}")

        else:
            print("Invalid deposit amount")

    #Controlling withdrawals
    def withdraw(self, amount):

        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn: ₹{amount}")

        else:
            print("Invalid withdrawal amount or insufficient balance")

    # Reading the private data
    def get_balance(self):
        return self.__balance


account = BankAccount(50000)

account.deposit(10000)

account.withdraw(5000)

print(account.get_balance())
print(account.balance)




