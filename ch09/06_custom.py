# Custom exceptions


class InsufficientFunds(Exception):
    """Not enough money."""
    pass


class InvalidAmount(Exception):
    """Amount must be positive."""
    pass


class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmount(
                "Deposit must be > 0"
            )
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmount(
                "Amount must be > 0"
            )
        if amount > self.balance:
            raise InsufficientFunds(
                f"Need ${amount}, "
                f"have ${self.balance}"
            )
        self.balance -= amount


# --- Usage ---
acct = BankAccount(100)

try:
    acct.withdraw(150)
except InsufficientFunds as e:
    print(f"Denied: {e}")

try:
    acct.deposit(-50)
except InvalidAmount as e:
    print(f"Invalid: {e}")

acct.deposit(200)
acct.withdraw(50)
print(f"Balance: ${acct.balance}")
