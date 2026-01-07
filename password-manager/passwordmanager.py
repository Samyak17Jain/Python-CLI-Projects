from cryptography.fernet import Fernet


PASSWORD_FILE = "passwords.txt"
KEY_FILE = "key.key"


def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)

def load_key():
    with open(KEY_FILE, "rb") as key_file:
        return key_file.read()


def add_password(fernet):
    website = input("Enter website: ")
    username = input("Enter username: ")
    password = input("Enter password: ")
    encrypted = fernet.encrypt(password.encode()).decode()
    with open(PASSWORD_FILE, "a") as f:
        f.write(f"{website} | {username} | {encrypted}\n")
    print("Password saved successfully!")


def view_passwords(fernet):
    try:
        with open(PASSWORD_FILE, "r") as f:
            for line in f.readlines():
                website, username, encrypted = line.strip().split(" | ")
                decrypted = fernet.decrypt(encrypted.encode()).decode()
                print(f"{website} | {username} | {decrypted}")
    except FileNotFoundError:
        print("No saved passwords found.")

try:
    key = load_key()
except FileNotFoundError:
    generate_key()
    key = load_key()

fernet = Fernet(key)


while True:
    print("\n1. Add Password")
    print("2. View Passwords")
    print("3. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        add_password(fernet)
    elif choice == "2":
        view_passwords(fernet)
    elif choice == "3":
        break
    else:
        print("Invalid option. Try again.")
