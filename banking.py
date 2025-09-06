import random

class BankAccount:
    promo_prize = 2000  
    def __init__(self, name, amount, isPromo=False, isAdmin=False,message_preference="Both"):
        if isPromo:
            amount += self.promo_prize
        self.isAdmin = isAdmin
        self.isFrozen = False
       
        self.account_name = name
        self.account_balance = amount
        self.account_number = random.randint(1000, 9000)
        self.message_preference = message_preference 

    def deposit(self, amount):
        if self.isFrozen:
            return f"Account {self.account_name} is frozen. Deposit blocked."
        self.account_balance += amount
        self.send_message("credit", amount)
        return f"{amount} deposited. New balance: {self.account_balance}"

    def withdrawal(self, amount):
        if self.isFrozen:
            return f"Account {self.account_name} is frozen. withdrawal blocked."
        if amount > self.account_balance:
            return "Insufficient funds."
        else:
            self.account_balance -= amount
            self.send_message("debit", amount)
            return f"{amount} withdrawn. New balance: {self.account_balance}"

    def transfer(self, target_account, amount):
        if self.isFrozen:
            return f"Account {self.account_name} is frozen. transfer blocked."
        if amount > self.account_balance:
            return "Insufficient funds for transfer."
        else:
            self.account_balance -= amount
            target_account.account_balance += amount
            self.send_message("debit", amount)
            target_account.send_message("credit", amount)
            return (f"Transferred {amount} from {self.account_name} "
                    f"to {target_account.account_name}. "
                    f"Your new balance: {self.account_balance}")
    def freeze_account(self, target_account):
        if not self.isAdmin:
            return "Permission denied. Only admins can freeze accounts."
        target_account.isFrozen = True
        return f"Account {target_account.account_name} has been frozen."
    def unfreeze_account(self, target_account):   
        if not self.isAdmin:
            return "Permission denied. Only admins can unfreeze accounts."
        target_account.isFrozen = False
        return f"Account {target_account.account_name} has been unfrozen."
    def send_message(self, transaction_type, amount):
        message = ""
        if transaction_type == "debit":
            message = f"Debit Alert: {amount} has been deducted from {self.account_name}. Balance: {self.account_balance}"
        elif transaction_type == "credit":
            message = f"Credit Alert: {amount} has been added to {self.account_name}. Balance: {self.account_balance}"

        if self.message_preference == "SMS":
            print(f"[SMS to {self.account_name}] {message}")
        elif self.message_preference == "Mail":
            print(f"[Mail to {self.account_name}] {message}")
        elif self.message_preference == "Both":
            print(f"[SMS to {self.account_name}] {message}")
            print(f"[Mail to {self.account_name}] {message}")

ab = BankAccount("AB", 1000, True, message_preference="SMS")
jc = BankAccount("JC", 2000, message_preference="Mail")

print(ab.account_name, ab.account_number, ab.account_balance)
print(jc.account_name, jc.account_number, jc.account_balance)

print(ab.transfer(jc, 1500))  

print("AB balance:", ab.account_balance)
print("JC balance:", jc.account_balance)

admin = BankAccount("AdminUser", 5000, isAdmin=True)

print(admin.freeze_account(ab))   
print(ab.deposit(200))            
print(admin.unfreeze_account(ab))  
print(ab.deposit(200))  