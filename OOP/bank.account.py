class BankAccount :
    def  __init__(self , owner , balance=0):
        self.owner = owner
        self.balance = balance 
    def deposit(self , amount): 
        self.balance+=amount 
        print(f" your new balance is {self.balance}thank u ")
    def withdraw(self, amount):
       if amount > self.balance:
           print("insufficent balance")
       else :
           self.balance -=amount
           print(f"new balance is {self.balance}")

    def show_balance(self):
        print("your current is {balance}" )

    
account1 = BankAccount("abdi")
account2 = BankAccount("james")

account1.deposit(40)
account1.deposit(20)
account1.withdraw(10)

account2.deposit(100)
account2.show_balance()

account1.show_balance()


    


    

        