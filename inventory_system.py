import csv

def load_inventory(filename):
    inventory = {}

    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            item = row[0].strip()
            quantity = int(row[1])
            price = float(row[2])

            inventory[item] = [quantity, price]
        
    return inventory

def save_inventory(filename, inventory):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Item", "Quantity", "Price"])

        for item in inventory:
            writer.writerow([item, inventory[item][0], inventory[item][1]])

def show_inventory(inventory):
    print("\nInventory:\n")
    for item in inventory:
        print(item, "-", inventory[item][0], "in stock - $", inventory[item][1])

def get_int(prompt):
    while True:
        user_input = input(prompt)
        try:
            number = int(user_input)
            return number
        except ValueError:
            print("Please enter a whole number.")

def sell_item(inventory):
    item = input("Enter the item name: ").strip()

    if item not in inventory:
        print("Item was not found.")
        return

    qty = get_int("Enter a quantity to sell: ")

    if qty <= 0:
        print("The Quantity must be 1 or more.")
        return

    if qty > inventory[item][0]:
        print("There is not enough stock")
        return

    inventory[item][0] = inventory[item][0] - qty

    total = qty * inventory[item][1]

    print("Sale Complete")
    print("Total: $", total)

filename = "C:\Programming\Inventory Assignment - America Castellanos\inventory.csv"

inventory = load_inventory(filename)

choice = ""

while choice != "4":
    print("\n1 View Inventory")
    print("2 Sell Item")
    print("3 Reload Inventory")
    print("4 Exit")

    choice = input("Choose an Option: ").strip()

    if choice == "1":
        show_inventory(inventory)

    elif choice == "2":
        sell_item(inventory)
        save_inventory(filename, inventory)

    elif choice == "3":
        inventory = load_inventory(filename)
        print("Inventory Reloaded.")

    elif choice == "4":
        save_inventory(filename, inventory)
        print("Goodbye!")

    else:
        print("Invalid choice.")
