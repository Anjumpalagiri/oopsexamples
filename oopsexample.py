# Simple Bank Customer class
class BankCustomer:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance +  amount
        print(self.name, "deposited", amount, "Balance:", self.balance)

    def check_balance(self):
        print(self.name, "has balance:", self.balance)


# Create customers
customer1 = BankCustomer("Alice", 5000)
customer2 = BankCustomer("Bob", 3000)

# Perform actions
customer1.deposit(1000)
customer1.check_balance()

customer2.deposit(500)
customer2.check_balance()
