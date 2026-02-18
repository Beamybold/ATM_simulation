#deposit, withdraw, bal

from .file_handler import read_file, write_file
from .transactions import save_transaction

bank_msg = "Thanks for banking with us!"

def get_balance():
    balance = read_file("bank.txt")
    return float(balance) if balance else 0.0

def update_balance(new_balance):
    write_file("bank.txt",float(new_balance))

def deposit(amount):
    if amount <= 0:
        return "Amount must be greater than zero"
    balance = get_balance()
    new_balance = balance + amount
    update_balance(new_balance)
    save_transaction(f"You deposited {amount}.\n Your account balance is now #{new_balance}")
    return f"Deposit successful, {bank_msg}"
    
def withdraw(amount):
    balance = get_balance
    if amount <= 0:
        return "Amount must be greater than zero"
    
    if amount > balance:
        return "Insufficient funds!"
    
    new_balance = balance - amount
    update_balance(new_balance)
    save_transaction(f"You withdrew {amount}. Your account balance is {new_balance}")
    return f"Withdrawal successful! {bank_msg}"