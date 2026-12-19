import platform
import random
import string               
import datetime


def computer_info():
    print("\n===== COMPUTER INFORMATION =====")
    print("Operating system:", platform.system())
    print("OS version:", platform.version())
    print("Python version:", platform.python_version())
    print("Computer name:", platform.node())
    print("Architecture:", platform.machine())

    save_history("Viewed computer information")


def memory_calculator():
    print("\n===== MEMORY CALCULATOR =====")
    print("1. KB to MB")
    print("2. MB to GB")
    print("3. GB to MB")
    print("4. GB to TB")

    try:
        choice = int(input("Choose conversion: "))
        value = float(input("Enter value: "))

        if value < 0:
            print("Value cannot be negative!")
            return

        if choice == 1:
            result = value / 1024
        elif choice == 2:
            result = value / 1024
        elif choice == 3:
            result = value * 1024
        elif choice == 4:
            result = value / 1024
        else:
            print("Invalid choice!")
            return

        print("Result:", result)

        save_history(
            f"Memory conversion: {value}, choice {choice}, result {result}")

    except ValueError:
        print("Invalid input! Please enter a number!")

def password_generator():
    print("\n===== PASSWORD GENERATOR =====")

    try:
        length = int(input("Enter password length: "))

        if length < 8 or length > 64:
            print("Password length must be between 8 and 64 characters!")
            return

        characters = string.ascii_letters + string.digits + string.punctuation

        password = ''.join(
            random.choice(characters) for i in range(length)
        )

        print("Generated password:", password)

        save_history("Generated a password")

    except ValueError:
        print("Invalid input! Please enter a number!")


def password_checker():
    print("\n===== PASSWORD CHECKER =====")

    password = input("Enter password to check: ")

    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    print("Password strength score:", score, "/ 5")

    save_history("Checked password strength")


def it_commands():
    print("\n===== IT COMMANDS =====")

    commands = {
        "ping": "Check the network connection to a server",
        "ipconfig": "Display IP configuration information",
        "ifconfig": "Display network interface configuration information",
        "cd": "Change the current directory",
        "mkdir": "Create a new directory",
        "python": "Run a Python script or start the Python interpreter",
        "clear": "Clear the terminal screen",
        "cls": "Clear the command prompt screen",
    }

    for command, description in commands.items():
        print(f"\n{command}:")
        print(f"  Description: {description}")

    save_history("Viewed IT commands")


def save_history(action):
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("history.txt", "a", encoding="utf-8") as file:
        file.write(f"{date} - {action}\n")


def show_history():
    print("\n===== HISTORY =====")

    try:
        with open("history.txt", "r", encoding="utf-8") as file:
            history = file.read()

        if history:
            print(history)
        else:
            print("No history found.")
    except FileNotFoundError:
        print("No history found.")


def main():
    while True:
        print("\n")
        print("=" * 35)
        print("           TECHDESK v1.0")
        print("=" * 35)
        print("1. Computer Information")
        print("2. Memory Calculator")
        print("3. Password Generator")
        print("4. Password Checker")
        print("5. IT Commands")
        print("6. Show History")
        print("0. Exit")

        print("=" * 35)

        choice = input("Enter your choice (0-6): ")

        if choice == "1":
            computer_info()
        elif choice == "2":
            memory_calculator()
        elif choice == "3":
            password_generator()
        elif choice == "4":
            password_checker()
        elif choice == "5":
                it_commands()
        elif choice == "6":
            show_history()
        elif choice == "0":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice! Please enter a number between 0 and 6.")

if __name__ == "__main__":
    main()