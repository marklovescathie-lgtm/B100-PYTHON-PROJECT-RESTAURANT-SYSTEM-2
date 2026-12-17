"""Run the Restaurant System with menu file I/O, user input, and error handling."""

from restaurant_system.menu_item import MenuItem
from restaurant_system.order import Order
from restaurant_system.bill import Bill
from restaurant_system.restaurant import Restaurant


def read_menu_file(filename):
    """Read menu items from a text file formatted as name,price,category."""
    items = []
    file = open(filename, "r")
    for line in file:
        cleaned = line.strip()
        if cleaned != "":
            parts = cleaned.split(",")
            name = parts[0].strip()
            price = float(parts[1].strip())
            category = parts[2].strip()
            item = MenuItem(name, price, category)
            items.append(item)
    file.close()
    return items


def write_bill_file(filename, bill):
    """Write a bill summary to a text file."""
    file = open(filename, "w")
    file.write(str(bill) + "\n")
    file.close()


def show_menu(menu_items):
    """Print numbered menu items for the user."""
    print("\n--- Menu ---")
    index = 1
    for item in menu_items:
        print(str(index) + ". " + str(item))
        index = index + 1


def main():
    """Run an interactive order and billing flow."""
    bistro = Restaurant("GismaCampus Bistro")

    try:
        loaded_items = read_menu_file("menu.txt")
        for item in loaded_items:
            bistro.add_menu_item(item)
    except FileNotFoundError:
        print("menu.txt not found. Adding a default item.")
        bistro.add_menu_item(MenuItem("Soup", 4.50, "Starter"))
    except ValueError:
        print("menu.txt contains invalid price data.")
        return

    order = Order(1, 2)
    show_menu(bistro.menu)

    choice = input("Enter a menu item number to order (or press Enter to finish): ")
    if choice.strip() != "":
        try:
            item_number = int(choice)
            if item_number < 1 or item_number > len(bistro.menu):
                print("That item number is not on the menu.")
            else:
                selected_item = bistro.menu[item_number - 1]
                order.add_item(selected_item)
                print("Added:", selected_item.name)
        except ValueError:
            print("Please enter a valid whole number.")

    try:
        bill = Bill(order)
        print("\n" + str(bill))
        write_bill_file("bill_summary.txt", bill)
        print("Saved summary to bill_summary.txt")
    except ValueError:
        print("Could not generate the bill.")


if __name__ == "__main__":
    main()


 

