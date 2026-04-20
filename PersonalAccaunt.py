class Amount:
    def __init__(self, amount: float, transaction_type: str):
        self.amount = amount
        self.timestamp = "N/A"
        self.transaction_type = transaction_type

    def __str__(self):
        return f"{self.transaction_type}: {self.amount:.2f}"


class PersonalAccount:
    def __init__(self, account_number: int, account_holder: str):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = 0.0
        self.transactions = []

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        transaction = Amount(amount, "DEPOSIT")
        self.transactions.append(transaction)
        self.balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        transaction = Amount(amount, "WITHDRAWAL")
        self.transactions.append(transaction)
        self.balance -= amount

    def print_transaction_history(self):
        for t in self.transactions:
            print(t)

    def get_balance(self):
        return self.balance

    def get_account_number(self):
        return self.account_number

    def set_account_number(self, account_number: int):
        self.account_number = account_number

    def get_account_holder(self):
        return self.account_holder

    def set_account_holder(self, account_holder: str):
        self.account_holder = account_holder

    def __str__(self):
        return (
            f"Account #{self.account_number} | "
            f"Holder: {self.account_holder} | "
            f"Balance: {self.balance:.2f}"
        )

    def __add__(self, amount: float):
        self.deposit(amount)
        return self

    def __sub__(self, amount: float):
        self.withdraw(amount)
        return self


if __name__ == "__main__":
    account = PersonalAccount(12345, "John Doe")

    account.deposit(500)
    account.withdraw(150)

    account + 200
    account - 500

    print(account)
    print("\nTransaction history:")
    account.print_transaction_history()
    print("\nCurrent balance:", account.get_balance())