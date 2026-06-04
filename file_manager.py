import os
import random
from datetime import datetime

print("Welcome to Smart File-Based Manager")

while True:
    print("\n===== MENU =====")
    print("1. Add new expense")
    print("2. View all expenses")
    print("3. Add new note")
    print("4. View all notes")
    print("5. Exit\n")

    choice = input("Enter your choice: ")

    # Add Expense
    if choice == "1":
        title = input("Enter expense title: ")
        amount = input("Enter amount: ")

        expense_id = random.randint(1000, 9999)
        current_date = datetime.now().strftime("%Y-%m-%d")

        with open("expenses.csv", "a") as file:
            file.write(f"{expense_id},{current_date},{title},{amount}\n")

        print("Expense saved successfully!")

    # View Expenses
    elif choice == "2":
        if os.path.exists("expenses.csv"):
            print("\n--- Expenses ---")

            with open("expenses.csv", "r") as file:
                data = file.readlines()

                for line in data:
                    print(line.strip())
        else:
            print("No records found yet.")

    # Add Note
    elif choice == "3":
        note = input("Write your note: ")

        with open("notes.txt", "a") as file:
            file.write(note + "\n")

        print("Note saved successfully!")

    # View Notes
    elif choice == "4":
        if os.path.exists("notes.txt"):
            print("\n--- Notes ---")

            with open("notes.txt", "r") as file:
                notes = file.readlines()

                for note in notes:
                    print(note.strip())
        else:
            print("No records found yet.")

    # Exit
    elif choice == "5":
        print("Thank you!\n")
        break

    else:
        print("Invalid choice. Try again.\n")