# BankAccount: methods in practice


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError(
                "Amount must be > 0"
            )
        self.balance += amount
        self.history.append(
            f"+${amount:.2f}"
        )

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError(
                "Amount must be > 0"
            )
        if amount > self.balance:
            raise ValueError(
                "Insufficient funds"
            )
        self.balance -= amount
        self.history.append(
            f"-${amount:.2f}"
        )

    def get_statement(self):
        lines = [
            f"Account: {self.owner}"
        ]
        for entry in self.history:
            lines.append(f"  {entry}")
        lines.append(
            f"Balance: "
            f"${self.balance:.2f}"
        )
        return "\n".join(lines)


# Demo
acct = BankAccount("Alice", 100)
acct.deposit(50)
acct.withdraw(30)
print(acct.get_statement())
