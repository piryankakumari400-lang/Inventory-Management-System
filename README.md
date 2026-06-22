
📦 Inventory Management System (Python + SQLite)

A simple, beginner-friendly **command-line inventory management system** built with Python and SQLite. It lets you add, view, update, delete, and search inventory items, generate low-stock reports, and export your data to CSV — all from the terminal.

## ✨ Features

- ➕ **Add items** — name, quantity, and price, with input validation
- 📋 **View all items** — neatly listed with per-item and grand total stock value
- ✏️ **Update items** — modify quantity and price for an existing item
- ❌ **Delete items** — with a confirmation prompt to prevent accidental deletes
- 📉 **Low stock report** — instantly see items with quantity below 5
- 🔍 **Search items** — partial, case-insensitive name matching
- 📤 **Export to CSV** — save your full inventory for use in Excel/Sheets
- 🛡️ **Input validation** — guards against empty names, negative values, and non-numeric input

## 🛠️ Tech Stack

- **Python 3** — core application logic
- **SQLite3** — lightweight, file-based database (no setup required)
- **CSV module** — for data export

## 📂 Project Structure

```
inventory-management-system/
├── inventory.py        # main application
├── inventory.db         # auto-created SQLite database (on first run)
└── inventory.csv        # generated when you export data
```

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher (no external libraries needed — uses only the standard library)

### Installation

```bash
git clone https://github.com/<your-username>/inventory-management-system.git
cd inventory-management-system
python inventory.py
```

The database (`inventory.db`) is created automatically the first time you run the script.

## 💻 Usage

Run the script and choose an option from the menu:

```
===== INVENTORY SYSTEM =====
1. Add Item
2. View Items
3. Update Items
4. Delete Items
5. Low Stock Report
6. Search Item
7. Export to CSV
8. Exit
```

Follow the on-screen prompts to manage your inventory.

## 📸 Sample Output

```
===== INVENTORY LIST =====
ID: 1
Name: USB Cable
Quantity: 20
Price per unit: 150.0
Total value: 3000.0
------------------------------

Total inventory value: 3000.00
```

## 🧪 Sample Test Cases

| # | Action | Input | Expected Result |
|---|--------|-------|------------------|
| 1 | Add item | Name="USB Cable", Qty=20, Price=150 | Item added successfully! |
| 2 | Add item | Qty=-5 | Error: Quantity and price must be positive values. |
| 3 | Update item | ID=1, new Qty=50, Price=160 | Item updated successfully! |
| 4 | Update item | ID=999 (non-existent) | Item not found! |
| 5 | Delete item | ID=1, Confirm="y" | Item deleted successfully! |
| 6 | Search item | Name="USB" | Shows matching results |
| 7 | Add item | Name="   " (empty) | Error: Product name cannot be empty. |
| 8 | Add item | Qty="abc" | Invalid input! Quantity must be a number. |

## 🔮 Future Improvements

- [ ] Add a GUI (Tkinter or web-based with Flask)
- [ ] Support for categories/suppliers
- [ ] Edit item name (currently only quantity/price are editable)
- [ ] Import items from CSV
- [ ] Unit tests with `pytest`

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Piryanka Kumari**
- GitHub: [Piryanka Kumari](https://github.com/piryankakumari400-lang)
- LinkedIn: [Piryanka Kumari](www.linkedin.com/in/piryanka-kumari-9518b429a)

---

⭐ If you found this project useful, consider giving it a star on GitHub!
