import sqlite3
import csv

# database name stored in one place — easy to change later if needed
DB_NAME = "inventory.db"


# ─── DATABASE SETUP ───────────────────────────────────────────────
def init_db():
    # runs once when program starts
    # if table already exists, nothing happens — safe to run every time
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS inventory (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,  -- id generates automatically
                name     TEXT    NOT NULL,                   -- name cannot be empty
                quantity INTEGER NOT NULL,                   -- quantity cannot be empty
                price    REAL    NOT NULL                    -- price cannot be empty
            )
        """)
        conn.commit()


# ─── ADD ITEM ─────────────────────────────────────────────────────
def add_item():
    try:
        product_name = input("Enter Name: ").strip()  # .strip() removes extra spaces

        # Fix 2 — just check if name is empty, nothing more
        if not product_name:
            print("Error: Product name cannot be empty.")
            return

        quantity = int(input("Enter Quantity: "))  # int() only accepts whole numbers
        price = float(input("Enter Price: "))      # float() accepts decimals too

        # negative values not allowed
        if quantity < 0 or price < 0:
            print("Error: Quantity and price must be positive values.")
            return

       
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO inventory (name, quantity, price)
                VALUES (?, ?, ?)
            """, (product_name, quantity, price))
            conn.commit()

        print("Item added successfully!")

    except ValueError:
        # if user types "abc" in quantity field, this error shows
        print("Invalid input! Quantity must be a number.")

    except sqlite3.IntegrityError:
        print("Error: Something went wrong!")


# ─── VIEW ITEMS ───────────────────────────────────────────────────
def view_items():
    
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM inventory")
        items = cursor.fetchall()  # all items come back as a list
        # get grand total from SQL — no need to calculate manually
        cursor.execute("SELECT SUM(quantity * price) FROM inventory")
        grand_total = cursor.fetchone()[0] or 0  # if empty, show 0

    if not items:
        print("No items found.")
        return

    print("\n===== INVENTORY LIST =====")
    for item in items:
        total_value = item[2] * item[3]  # quantity * price
        print(f"ID: {item[0]}")
        print(f"Name: {item[1]}")
        print(f"Quantity: {item[2]}")
        print(f"Price per unit: {item[3]}")
        print(f"Total value: {total_value}")
        print("-" * 30)

    #  total value of entire stock at the bottom
    print(f"\nTotal inventory value: {grand_total:.2f}")  # .2f = 2 decimal places


# ─── UPDATE ITEM ──────────────────────────────────────────────────
def update_item():
    try:
        item_id = int(input("Enter ID to update: "))

        # first check — does this ID exist?
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM inventory WHERE id = ?", (item_id,))
            item = cursor.fetchone()  # returns one row or None

        if not item:
            print("Item not found!")
            return

        # show current data so user knows what they are changing
        print("Current Data:")
        print(f"Name: {item[1]}, Quantity: {item[2]}, Price: {item[3]}")

        new_quantity = int(input("Enter new quantity: "))
        new_price = float(input("Enter new price: "))

        if new_quantity < 0 or new_price < 0:
            print("Error: Values must be positive!")
            return

        
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE inventory
                SET quantity = ?, price = ?
                WHERE id = ?
            """, (new_quantity, new_price, item_id))
            conn.commit()

        print("Item updated successfully!")

    except ValueError:
        print("Invalid input!")


# ─── DELETE ITEM ──────────────────────────────────────────────────
def delete_item():
    try:
        item_id = int(input("Enter ID to delete: "))

        # find the item first
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM inventory WHERE id = ?", (item_id,))
            item = cursor.fetchone()

        if not item:
            print("Item not found!")
            return

        # Fix 3 — show user what is about to be deleted
        print(f"Found: {item[1]}  (Qty: {item[2]}, Price: {item[3]})")

    #  ask for confirmation — prevents accidental deletes
        confirm = input("Are you sure you want to delete? (y/n): ")
        if confirm.lower() != "y":  # .lower() — both Y and y work
            print("Deletion cancelled.")
            return

        # confirmed — now delete
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM inventory WHERE id = ?", (item_id,))
            conn.commit()

        print("Item deleted successfully!")

    except ValueError:
        print("Invalid input!")


# ─── LOW STOCK REPORT ─────────────────────────────────────────────
def low_stock_report():
    # find all items where quantity is less than 5
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM inventory WHERE quantity < 5")
        items = cursor.fetchall()

    if not items:
        print("No low stock items.")
        return

    print("\n===== LOW STOCK ITEMS =====")
    for item in items:
        print(f"ID: {item[0]}")
        print(f"Name: {item[1]}")
        print(f"Quantity: {item[2]}")
        print("-" * 20)


# ─── SEARCH ITEM ──────────────────────────────────────────────────
def search_item():
    name = input("Enter product name to search: ").strip()

    # empty search not allowed
    if not name:
        print("Search term cannot be empty.")
        return

    # LIKE with % — partial match works too
    # example: typing "USB" will also find "USB Cable"
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM inventory WHERE name LIKE ?", ('%' + name + '%',))
        items = cursor.fetchall()

    if not items:
        print("No matching items found.")
        return

    print("\n===== SEARCH RESULTS =====")
    for item in items:
        total = item[2] * item[3]
        print(f"ID: {item[0]}")
        print(f"Name: {item[1]}")
        print(f"Quantity: {item[2]}")
        print(f"Price: {item[3]}")
        print(f"Total: {total}")
        print("-" * 20)


# ─── EXPORT TO CSV ────────────────────────────────────────────────
def export_to_csv():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM inventory")
        items = cursor.fetchall()

    # Fix 6 — do not create an empty file
    if not items:
        print("Nothing to export — inventory is empty.")
        return

    # create CSV file — can also be opened in Excel
    with open("inventory.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Quantity", "Price"])  # column headings
        for item in items:
            writer.writerow(item)

    # tells user exactly how many items were exported
    print(f"Exported {len(items)} items to inventory.csv")


# ─── MENU ─────────────────────────────────────────────────────────
def menu():
    print("\n===== INVENTORY SYSTEM =====")
    print("1. Add Item")
    print("2. View Items")
    print("3. Update Items")
    print("4. Delete Items")
    print("5. Low Stock Report")
    print("6. Search Item")
    print("7. Export to CSV")
    print("8. Exit")


# ─── MAIN PROGRAM ─────────────────────────────────────────────────

# prepare database and table before anything else runs
init_db()

# infinite loop — keeps running until user presses 8
while True:
    menu()
    choice = input("Choose option: ")

    if choice == "1":
        add_item()
    elif choice == "2":
        view_items()
    elif choice == "3":
        update_item()
    elif choice == "4":
        delete_item()
    elif choice == "5":
        low_stock_report()
    elif choice == "6":
        search_item()
    elif choice == "7":
        export_to_csv()
    elif choice == "8":
        print("Program Exit!")
        break  # loop ends — program exits
    else:
        print("Invalid choice")



# Test 1: Adding an Item
# Input:  choice=1, Name="USB Cable", Quantity=20, Price=150
# Expected Output: "Item added successfully!"

# Test 2: Adding a Negative Quantity
# Input:  choice=1, Name="Pen", Quantity=-5, Price=10
# Expected Output: "Error: Quantity and price must be positive values."

# Test 3: Updating an Existing Item
# Input:  choice=3, ID=1, New Quantity=50, New Price=160
# Expected Output: "Item updated successfully!"

# Test 4: Updating a Non-Existing Item
# Input:  choice=3, ID=999
# Expected Output: "Item not found!"

# Test 5: Deleting an Item (Confirmed)
# Input:  choice=4, ID=1, Confirm="y"
# Expected Output: "Item deleted successfully!"

# Test 6: Searching for an Item
# Input:  choice=6, Name="USB"
# Expected Output: "===== SEARCH RESULTS ====="
# Test 7: Adding an Item with Empty Name
# Input:  choice=1, Name="   "
# Expected Output: "Error: Product name cannot be empty."

# Test 8: Adding an Item with Invalid Quantity (text instead of number)
# Input:  choice=1, Name="Notebook", Quantity="abc"
# Expected Output: "Invalid input! Quantity must be a number."