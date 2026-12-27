from cryptography.fernet import Fernet  # module used for encryption

def load_key():
    with open("key.key", "rb") as file:
        key = file.read()
    return key

def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)


# Generate key only if it doesn't already exist
import os

if not os.path.exists("key.key"):
    write_key()

master_pwd = input("What is the master password? ").lower()

key = load_key()
fer = Fernet(key)


def view():
    with open('password.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            user, passw = data.split(":-", 1)

            print("User -", user, "\nPassword -",
                  fer.decrypt(passw.encode()).decode())


def add():
    name = input('Account name: ')
    pwd = input("Password: ")

    with open('password.txt', 'a') as f:
        f.write(name + ":-" + fer.encrypt(pwd.encode()).decode() + "\n")

    print("Your password added successfully!!")


while True:
    mode = input(
        "1. If you want to add a new password type add\n"
        "2. If you want to view the passwords type view\n"
        "3. If you want to quit type q\n"
    ).lower().strip()

    if mode == "q":
        break

    if mode == "view":
        view()

    elif mode == "add":
        add()

    else:
        print("Invalid Mode")