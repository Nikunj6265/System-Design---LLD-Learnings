#This will give you an error
class BankAccount:

    def __init__(self, p):
        # protected variable
        self.__balance = p


account = BankAccount(10000)

#AttributeError: 'BankAccount' object has no attribute '__balance'
print(account.__balance)


#This is not , it will work
class BankAccount:

    def __init__(self, p):
        self.__balance = p


account = BankAccount(10000)

# because python name mangling
print(account._BankAccount__balance)

###### Learnings ######
# When you create the object:
account = BankAccount(10000)

# Python internally stores:
account._BankAccount__balance = 10000