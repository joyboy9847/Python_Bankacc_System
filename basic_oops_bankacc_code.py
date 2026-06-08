class bankaccount:
    def __init__(self,account_holder,balance=0):
        self.holder=account_holder
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount

    def withdraw(self,withdraw):
        if self.balance>=withdraw:
            self.balance-=withdraw
        else:
            print("insufficient balance")

    def display_balance(self):
        print(f"current bank balance {self.balance}")
a=bankaccount('joyal',1000)
a.deposit(50)
a.display_balance()