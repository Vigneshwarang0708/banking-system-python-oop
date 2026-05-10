class BalanceException(Exception):
    pass
class BankAccount:
    def __init__(self,initialamount,accountName):
        self.balance=initialamount
        self.Name=accountName
        print(f"Account '{self.Name}' has the Total '${self.balance:.2f}'")

    def getbalance(self):
        print(f"Account '{self.Name}' has the Balance '${self.balance:.2f}")
    
    def deposit(self,amount):
        self.balance=self.balance+amount
        print(f"Successfully deposited the amount of {amount}")
        print(f"Account '{self.Name}' has the Balance '${self.balance:.2f}")
    
    def possibletransaction(self,amount):
        if amount <= self.balance:
            return
        else:
            raise BalanceException("Sorry!,You not have a sufficient Money")
        
    def withdraw(self,amount):
        try:
            self.possibletransaction(amount)
            self.balance=self.balance-amount
            print(f"You have Successfully Withdraw the Rupees of {amount} \n")
            print(f"Now Your Balance ")
            self.getbalance()
        except BalanceException as error:
            print(f"Withdraw Intrupted: {error}") 
            self.getbalance()
    
    def transaction(self,account,amount):
        try:
            self.possibletransaction(amount)
            self.withdraw(amount)
            account.deposit(amount)
        except BalanceException as error:
            print(f"Transfer Error! {error}")

class InterestRewards(BankAccount):
    def deposit(self,amount):
        self.balance=self.balance + (amount * 1.05)
        print(f"DEposit Complete with 5% Interest")
        self.getbalance()

class SavingsAccount(InterestRewards):
    def __init__(self,initialamount,accountName):
        super().__init__(initialamount,accountName)
        self.interest_rate=0.05
    def withdraw(self, amount):
        try:            
            self.possibletransaction(amount)
            self.balance=self.balance-(amount+(self.interest_rate))
            print(f"You have Successfully Withdraw the Rupees of {amount} \n")
            print(f"Now Your Balance ")
            self.getbalance()     
        except BalanceException as error:
            print(f"Withdraw Intrupted: {error}") 
            self.getbalance()