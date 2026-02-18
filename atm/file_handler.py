# low level file operation

import os
data_path = "data"

def read_file(filename):
    try:
        with open(os.path.join(data_path,filename), "r") as file:
            return file.read()
    except FileNotFoundError:
        return "Not found!"
    
def write_file(filename, content):
    with open(os.path.join(data_path, filename), "w") as file:
        file.write(content)

def append_file(filename, content):
    with open(os.path.join(data_path, filename), "a") as file:
        file.write(content + "\n")