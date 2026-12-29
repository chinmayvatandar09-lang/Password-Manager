import secrets
import string

passwords = {}

# Load existing passwords.
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, pwd = line.rstrip("\n").split(":", 1)
            passwords[website] = pwd
except FileNotFoundError:
    pass


def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%&"
    return "".join(secrets.choice(chars) for _ in range(8))


def save_passwords():
    with open("passwords.txt", "w") as file:
        for website, pwd in passwords.items():
            file.write(f"{website}:{pwd}\n")

while True:
    print("\n---- Password Manager ----")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Generate Password")
    print("4. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        site = input("Enter website name: ")
        pwd = input("Enter password: ")
        passwords[site] = pwd
        with open("passwords.txt", "a") as file:
            file.write(f"{site}:{pwd}\n")
        
        print("Password saved.")
    elif choice == "2":
        if passwords:
            for site, pwd in passwords.items():
                print(f"{site}: {pwd}")
        else:
            print("No passwords saved.")
    elif choice == "3":
        print("Generated password:", generate_password())
    elif choice == "4":
        break
    else:
        print("Invalid choice. Please select 1-4.")
