class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Поповнення на {amount}. Баланс: {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Знято {amount}. Баланс: {self.balance}")
        else:
            print("Недостатньо коштів!")


acc = BankAccount("123456", 100)
acc.deposit(50)
acc.withdraw(120)