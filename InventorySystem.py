"""
Inventory Management System
Data structure: dict where key = product name (lowercase, for consistent lookup)
value = {"price": float, "quantity": int}
"""

LOW_STOCK_THRESHOLD = 10

inventory = {}


# ---------- 1. ADD NEW PRODUCT ----------
def add_product():
    print("\n--- Add New Product ---")
    name = input("Enter product name: ").strip()
    key = name.lower()

    if key in inventory:
        print(f"⚠️  '{name}' already exists. Use 'Update' to change its price/quantity.")
        return

    try:
        price = float(input("Enter price (KES): "))
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("❌ Invalid input. Price must be a number and quantity must be an integer.")
        return

    if price < 0 or quantity < 0:
        print("❌ Price and quantity cannot be negative.")
        return

    inventory[key] = {"name": name, "price": price, "quantity": quantity}
    print(f"✅ '{name}' added successfully.")


# ---------- 2. DISPLAY ALL INVENTORY (TABULAR) ----------
def display_inventory():
    print("\n--- Current Inventory ---")
    if not inventory:
        print("Inventory is empty.")
        return

    # Header
    print(f"{'No.':<5}{'Product':<20}{'Price (KES)':<15}{'Quantity':<10}{'Total Value':<15}")
    print("-" * 65)

    total_value = 0
    for i, item in enumerate(inventory.values(), start=1):
        item_total = item["price"] * item["quantity"]
        total_value += item_total
        print(f"{i:<5}{item['name']:<20}{item['price']:<15,.2f}{item['quantity']:<10}{item_total:<15,.2f}")

    print("-" * 65)
    print(f"{'TOTAL INVENTORY VALUE:':<50}KES {total_value:,.2f}")


# ---------- 3. SEARCH PRODUCT BY NAME ----------
def search_product():
    print("\n--- Search Product ---")
    name = input("Enter product name to search: ").strip().lower()

    if name in inventory:
        item = inventory[name]
        print(f"\n✅ Product Found:")
        print(f"Name:     {item['name']}")
        print(f"Price:    KES {item['price']:,.2f}")
        print(f"Quantity: {item['quantity']}")
        print(f"Value:    KES {item['price'] * item['quantity']:,.2f}")
    else:
        print(f"❌ Product '{name}' not found in inventory.")


# ---------- 4. UPDATE PRODUCT PRICE OR QUANTITY ----------
def update_product():
    print("\n--- Update Product ---")
    name = input("Enter product name to update: ").strip().lower()

    if name not in inventory:
        print(f"❌ Product '{name}' not found.")
        return

    item = inventory[name]
    print(f"Current details -> Price: {item['price']}, Quantity: {item['quantity']}")
    print("What would you like to update?")
    print("1. Price")
    print("2. Quantity")
    print("3. Both")
    choice = input("Enter choice (1-3): ").strip()

    try:
        if choice == "1":
            item["price"] = float(input("Enter new price: "))
        elif choice == "2":
            item["quantity"] = int(input("Enter new quantity: "))
        elif choice == "3":
            item["price"] = float(input("Enter new price: "))
            item["quantity"] = int(input("Enter new quantity: "))
        else:
            print("❌ Invalid choice.")
            return
    except ValueError:
        print("❌ Invalid input type.")
        return

    print(f"✅ '{item['name']}' updated successfully.")


# ---------- 5. DELETE PRODUCT ----------
def delete_product():
    print("\n--- Delete Product ---")
    name = input("Enter product name to delete: ").strip().lower()

    if name in inventory:
        confirm = input(f"Are you sure you want to delete '{inventory[name]['name']}'? (y/n): ").strip().lower()
        if confirm == "y":
            deleted_item = inventory.pop(name)
            print(f"✅ '{deleted_item['name']}' deleted from inventory.")
        else:
            print("Deletion cancelled.")
    else:
        print(f"❌ Product '{name}' not found.")


# ---------- 6. LOW STOCK ALERT ----------
def low_stock_alert():
    print(f"\n--- Low Stock Alert (Quantity < {LOW_STOCK_THRESHOLD}) ---")
    low_stock_items = {k: v for k, v in inventory.items() if v["quantity"] < LOW_STOCK_THRESHOLD}

    if not low_stock_items:
        print("✅ No low stock items. All products are sufficiently stocked.")
        return

    print(f"{'Product':<20}{'Quantity':<10}")
    print("-" * 30)
    for item in low_stock_items.values():
        print(f"{item['name']:<20}{item['quantity']:<10}")


# ---------- 7. TOTAL INVENTORY VALUE ----------
def total_inventory_value():
    total = sum(item["price"] * item["quantity"] for item in inventory.values())
    print(f"\n💰 Total Inventory Value: KES {total:,.2f}")
    return total


# ---------- MENU ----------
def print_menu():
    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add New Product")
    print("2. Display All Inventory")
    print("3. Search Product by Name")
    print("4. Update Product Price/Quantity")
    print("5. Delete Product")
    print("6. Show Low Stock Alert")
    print("7. Calculate Total Inventory Value")
    print("8. Exit")


def main():
    while True:
        print_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            display_inventory()
        elif choice == "3":
            search_product()
        elif choice == "4":
            update_product()
        elif choice == "5":
            delete_product()
        elif choice == "6":
            low_stock_alert()
        elif choice == "7":
            total_inventory_value()
        elif choice == "8":
            print("Exiting Inventory Management System. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()