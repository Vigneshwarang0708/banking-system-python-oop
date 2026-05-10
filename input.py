from bank_accounts import *

Rohith=BankAccount(10000,"Rohith")
Manoj=BankAccount(20000,"Manoj")

# Rohith.getbalance()

# Rohith.deposit(1500)


# Rohith.withdraw(5000)

# Rohith.transaction(Manoj,500)

Rohith=InterestRewards(10000,"Rohith")
Rohith.deposit(1500)

Manoj=SavingsAccount(20000,"Manoj")
Manoj.withdraw(5000)