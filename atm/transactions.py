# save and read transactions

from .file_handler import append_file, read_file
def save_transaction(message):
    append_file("transactions.txt", message)

def get_transactions():
    return read_file("transactions.txt")