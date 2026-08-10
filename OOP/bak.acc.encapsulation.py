class bitcoaccount:
    account_name = "j17"
def _init_(self,name,amount):
    self.name = name 
    self._amount = amount

def get_amount(self):
    return self._amount

def set_amount(self):
    if self.amount >100:
        print("you have {self.amount} in your account")
    else:
        self.amount = 0


account1 = bitcoaccount(100)
print(get_amount(account1))

    
 