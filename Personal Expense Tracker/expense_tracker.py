import sqlite3
from tabulate import tabulate
from datetime import datetime

# === Database Setup ===
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL NOT NULL,
        category TEXT NOT NULL,
        date TEXT NOT NULL,
        note TEXT
    )
""")
conn.commit()

# === Function: Add Expense ===
def add_expense():
    try:
        amount = float(input("Enter amount (e.g., 250.75): ₹"))
        category = input("Enter category (e.g., Food, Transport): ")
        date = input("Enter date (YYYY-MM-DD): ")
        note = input("Optional note: ")
        datetime.strptime(date, "%Y-%m-%d")

        cursor.execute("""
            INSERT INTO expenses (amount, category, date, note)
            VALUES (?, ?, ?, ?)
        """, (amount, category, date, note))
        conn.commit()
        print("✅ Expense added successfully.\n")
    except Exception as e:
        print(f"⚠️ Error: {e}\n")

# === Function: View All Expenses ===
def view_expenses():
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    rows = cursor.fetchall()
    if rows:
        print(tabulate(rows, headers=["ID", "Amount", "Category", "Date", "Note"], tablefmt="grid"))
    else:
        print("No expense records found.\n")

# === Function: Filter Expenses ===
def filter_expenses():
    print("\n1. Filter by Category")
    print("2. Filter by Date")
    choice = input("Choose filter: ")

    if choice == "1":
        category = input("Enter category to filter: ")
        cursor.execute("SELECT * FROM expenses WHERE category = ?", (category,))
    elif choice == "2":
        date = input("Enter date (YYYY-MM-DD) to filter: ")
        cursor.execute("SELECT * FROM expenses WHERE date = ?", (date,))
    else:
        print("Invalid choice.\n")
        return

    rows = cursor.fetchall()
    if rows:
        print(tabulate(rows, headers=["ID", "Amount", "Category", "Date", "Note"], tablefmt="grid"))
    else:
        print("No matching records found.\n")

# === Function: Update Expense ===
def update_expense():
    try:
        expense_id = int(input("Enter the ID of the expense to update: "))
        cursor.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
        record = cursor.fetchone()
        if record:
            print(f"Current record: {record}")
            amount = float(input("New amount (₹): "))
            category = input("New category: ")
            date = input("New date (YYYY-MM-DD): ")
            note = input("New note: ")
            datetime.strptime(date, "%Y-%m-%d")

            cursor.execute("""
                UPDATE expenses
                SET amount = ?, category = ?, date = ?, note = ?
                WHERE id = ?
            """, (amount, category, date, note, expense_id))
            conn.commit()
            print("✅ Expense updated successfully.\n")
        else:
            print("⚠️ No record found with that ID.\n")
    except Exception as e:
        print(f"⚠️ Error: {e}\n")

# === Function: Delete Expense ===
def delete_expense():
    try:
        expense_id = int(input("Enter the ID of the expense to delete: "))
        cursor.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
        record = cursor.fetchone()
        if record:
            confirm = input(f"Are you sure you want to delete {record}? (y/n): ")
            if confirm.lower() == 'y':
                cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
                conn.commit()
                print("🗑️ Expense deleted successfully.\n")
            else:
                print("Deletion cancelled.\n")
        else:
            print("⚠️ No record found with that ID.\n")
    except Exception as e:
        print(f"⚠️ Error: {e}\n")

# === Main Menu ===
def main_menu():
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Choose an option (1–6): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            update_expense()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

    conn.close()

# === Entry Point ===
if __name__ == "__main__":
    main_menu()
