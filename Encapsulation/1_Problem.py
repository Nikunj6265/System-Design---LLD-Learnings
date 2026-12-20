# Imagine you have a bank account with ₹50,000.

# You can:
# - Check your account balance.
# - Deposit money.
# - Withdraw money.
# But imagine someone directly changes your account balance:

# account_balance = 50000

# account_balance = -100000


# Now your account balance is negative ₹1,00,000!
#The problem: We are allowing anyone to directly access and modify important data without validation.

# According to my notes defination .... go through it one.

class BankAccount:

    def __init__(self, balance):
        self.balance = balance


account = BankAccount(50000)

# Anyone can directly modify the balance
account.balance = -100000

print(account.balance)

# Anyone can modify the balance directly without following any validation.