class BankAccount:
    def __init__(self, owner, balance=0):
        if not isinstance(owner, str):
            raise ValueError("Owner harus berupa string")

        if balance < 0:
            raise ValueError("Saldo awal tidak boleh negatif")

        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return self.balance
        else:
            raise ValueError("Deposit amount must be greater than zero")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return self.balance
        else:
            raise ValueError("Insufficient funds or invalid withdrawal amount")

    def get_balance(self):
        return self.balance