
import os
from datetime import datetime

filename = "daily_log.txt"

# Pre-populate sample entries only if file does not exist
if not os.path.exists(filename):
    with open(filename, "w") as f:
        f.write("09:00 AM - System server startup verified.\n")
        f.write("10:30 AM - Morning attendance synchronized.\n")
        f.write("02:15 PM - Network security patch applied.\n")


# Function to append a new entry
def append_entry(filename, entry):
    with open(filename, "a") as f:
        f.write(entry + "\n")

    print("[SUCCESS] New entry logged to", filename)


# Function to display complete log
def display_log(filename):
    with open(filename, "r") as f:
        entries = f.readlines()

    print("\n========== DAILY LOG BOOK ==========")

    if len(entries) == 0:
        print("No log entries found.")
    else:
        for i, entry in enumerate(entries, start=1):
            print(f"[{i:02}] {entry.strip()}")

    print("\nTotal Logged Entries:", len(entries))
    print("====================================")


# Main Menu
while True:
    print("\n========== OFFICE DAILY LOG BOOK ==========")
    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        entry = input("Enter log entry: ")
        timestamp = datetime.now().strftime("%I:%M %p")
        full_entry = timestamp + " - " + entry

        append_entry(filename, full_entry)

    elif choice == "2":
        display_log(filename)

    elif choice == "3":
        print("Thank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
