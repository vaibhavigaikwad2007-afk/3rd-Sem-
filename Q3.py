class BankAccount:
    def __init__(self,balance,account_holder):
        self.balance = balance
        self.account_holder = account_holder

    def deposit(self,moneyAdded):
        self.balance += moneyAdded
        print("total balance is:",self.balance) 

    def withdraw(self,moneyDeducted):
        self.balance -= moneyDeducted
        print("total balance is:",self.balance)

    def display_balance(self):
        print("balance is:",self.balance)

p1 =  BankAccount(1000,100)
p1.deposit(200)
p1.withdraw(100)
p1.display_balance()