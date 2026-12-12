import platform
import random
import string 
import datetime


def computer_info():
    print("\n===== COMPUTER INFORMATION =====")
    print("Operating system:", platdorm.system())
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
        choice = int(input("Choose conversation:"))
        value = float(input("Enter Value:"))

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
            print("Invalid Choice!")
            return
        