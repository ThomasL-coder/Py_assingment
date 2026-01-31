from datetime import datetime # Checks if user entered a valid date
import json # To save and load data
import os # To check if file exists


# Tuple for fixed categories
CATEGORIES = ("Food", "Transport", "Bills", "Shopping", "Others")

# File to save/load data
DATA_FILE = "expenses.json"


# Input
def get_float(prompt: str) -> float: #Get a positive float from input
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
            if value <= 0:
                print("Amount must be greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid amount. Please enter a positive number.")


def get_nonempty_str(prompt: str) -> str: #prompt should be a string (like "Enter description: ")
    #Get a non-empty string.
    while True:
        s = input(prompt).strip()
        if s:   # Check if string is not empty
            return s
        print("Input data cannot be empty.")


def get_date(prompt: str) -> str:
    #Get a date string in YYYY-MM-DD format.
    while True:
        s = input(prompt).strip()   # s user input
        try:
            # Validate format
            date_value = datetime.strptime(s, "%Y-%m-%d")   # Takes a string and converts it into a datetime object only if the string matches the format
            return date_value.strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")


def choose_category() -> str:
    print("Choose a category:")
    for i, category in enumerate(CATEGORIES, start=1):  # i = number,enumerate Gives index number and give item
        print(f"{i}. {category}")

    while True:
        choice = input("Enter category number: ").strip()
        try:
            number = int(choice)
            if 1 <= number <= len(CATEGORIES):  # Check if number is within range(1 to 5 in this case)
                return CATEGORIES[number - 1]    # Subtract 1 because index starts from 0
            print("Please choose a valid number from the list.")
        except ValueError:
            print("Invalid input. Please enter a number.")


# Core code functions
def add_expense(expenses: list[dict]) -> None:  # None means the function doesn't return value
    #Expenses should be a list, and each item in that list should be a dictionary.
    print("Add Expense")
    amount = get_float("Amount spent: ")
    category = choose_category()
    description = get_nonempty_str("Description: ")
    date_str = get_date("Date (YYYY-MM-DD): ")

    # Expense is a dict
    expense = {
        "amount": amount,   #float
        "category": category,   #str
        "description": description, #str
        "date": date_str,   #str
    }

    # Store all expenses in a list
    expenses.append(expense)    #Add one expense to the list
    print("Expense added.")


def view_expenses(expenses: list[dict]) -> None:    #Display all expenses
    print("View Expenses")
    if not expenses:
        print("No expenses recorded found.")
        return
    for i, e in enumerate(expenses, start=1):   # i is the item number, e is the one expense dict
        print(f"{i}. {e['date']} | {e['category']:<9} | ${e['amount']:.2f} | {e['description']}")
                                  # <9 means left align and 9 spaces
def view_summary(expenses: list[dict]) -> None:  
    print("Expense Summary")
    if not expenses:
        print("No expenses recorded found.")
        return

    total_spent = sum(e["amount"] for e in expenses) # e means one expense dict at a time 
    avg_spent = total_spent / len(expenses) # len(expenses) how many expenses are there

    # Totals per category
    per_category = {category: 0.0 for category in CATEGORIES}
    for e in expenses:
        per_category[e["category"]] += e["amount"]  # e represents one expense e.g. e[food]=e[amount]

    # Unique values
    used_categories = {e["category"] for e in expenses}  # unique categories used
    used_dates = {e["date"] for e in expenses}          # unique dates recorded

    print(f"Total expenses count: {len(expenses)}")
    print(f"Total amount spent: ${total_spent:.2f}")    # float with 2 decimal places
    print(f"Average spending per expense: ${avg_spent:.2f}")
    print(f"Unique categories used: {len(used_categories)} -> {sorted(used_categories)}") #converts set → sorted list
    print(f"Unique dates recorded: {len(used_dates)}")

    print("\nTotal spent per category:")
    for category in CATEGORIES:
        print(f"- {category:<9}: ${per_category[category]:.2f}") #Left-align the category name and reserve 9 characters of width

def delete_expense(expenses: list[dict]) -> None:
    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses(expenses)

    try:
        choice = int(input("Enter expense number to delete: "))
        if 1 <= choice <= len(expenses):
            deleted = expenses.pop(choice - 1)  # pop removes an item from the list and returns it
            print(
                f"Deleted: {deleted['date']} | {deleted['category']} | "
                f"${deleted['amount']:.2f} | {deleted['description']}"
            )
        else:
            print("Invalid expense number.")
    except ValueError:
        print("Please enter a valid number.")


# File save/load
def save_expenses(expenses: list[dict], filename: str = DATA_FILE) -> None: #Save expenses list to a JSON file.
    try:
        with open(filename, "w", encoding="utf-8") as f: # Write mode, utf-8 character encoding, f is file object
            json.dump(expenses, f, ensure_ascii=False)    # Allow non ACSII characters
        print(f"Saved {len(expenses)} expenses to '{filename}'.")
    except OSError as e:    # OSError is a base class for I/O errors (files not found)
        print(f"Error saving file: {e}")


def load_expenses(filename: str = DATA_FILE) -> list[dict]: 
    # Load expenses from JSON file; return empty list if file doesn't exist.
    if not os.path.exists(filename):
        return []   # If there is no saved file, just return an empty list.
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)    # Read from a file and convert it to a Python 
    except (OSError, json.JSONDecodeError) as e:    # broken JSON format
        print(f"Error loading file '{filename}': {e}")
        return []


# Menu system
def print_menu() -> None:   #Print menu and the func can only be performs printing
    print("\n< Personal Expense Tracker >")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Summary")
    print("4. Delete Expense")
    print("5. Save and Exit")


def main() -> None: #Main function
    expenses = load_expenses()
    if expenses:
        print(f"Loaded {len(expenses)} expenses from '{DATA_FILE}'.")
    else:
        print("No saved expenses found.")

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            save_expenses(expenses)
            print("Thanks for using the Personal Expense Tracker! Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")



if __name__ == "__main__":  # Run main func if python Personal_Expense_Tracker.py   
    main()
