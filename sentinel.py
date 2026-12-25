
import random
import string
import hashlib
import os
from datetime import datetime

def banner():
    os.system("clear")
    print("=" * 50)
    print("          SENTINEL SECURITY TOOLKIT")
    print("              Version 1.0")
    print("=" * 50)


def password_generator():
    print("\n[ PASSWORD GENERATOR ]")

    try:
        length = int(input("Password length: "))

        if length < 8:
            print("Use at least 8 characters.")
            return

        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.SystemRandom().choice(characters)
                           for _ in range(length))

        print("\nGenerated password:", password)

    except ValueError:
        print("Enter a valid number.")


def password_analyzer():
    print("\n[ PASSWORD ANALYZER ]")

    password = input("Enter password to analyze: ")

    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    print("Strength:", ["Very Weak", "Weak", "Fair",
                        "Good", "Strong", "Very Strong"][score])


def file_integrity():
    print("\n[ FILE INTEGRITY CHECKER ]")

    path = input("Enter file path: ").strip()

    try:
        with open(path, "rb") as file:
            file_hash = hashlib.sha256(file.read()).hexdigest()

        print("SHA-256:", file_hash)

    except FileNotFoundError:
        print("File not found.")

    except PermissionError:
        print("Permission denied.")


def activity_log(action):
    with open("activity.log", "a") as file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp} - {action}\n")


def main():
    while True:
        banner()

        print("\n[1] Password Generator")
        print("[2] Password Analyzer")
        print("[3] File Integrity Checker")
        print("[4] Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            password_generator()
            activity_log("Password generator used")

        elif choice == "2":
            password_analyzer()
            activity_log("Password analyzer used")

        elif choice == "3":
            file_integrity()
            activity_log("File integrity checker used")

        elif choice == "4":
            print("\nSENTINEL shutting down...")
            break

        else:
            print("Invalid selection.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()

