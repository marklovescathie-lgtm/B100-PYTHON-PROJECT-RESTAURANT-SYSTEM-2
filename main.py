from restaurant_system import MenuItem, Order, Bill, Restaurant


def load_menu(filename):

    menu_items = []
    file = open(filename, "r")
    for line in file:
        text = line.strip()
        if text != "":
            parts = text.split(",")
            item = MenuItem(parts[0], float(parts[1]), parts[2])
            menu_items.append(item)
    file.close()
    return menu_items


def save_bill:
    file = open(filename, "w")
    file.write(str(bill))
    file.close()


def main():
   
    restaurant = Restaurant "GismaCampus Bistro"

    try:
        items = load_menu("menu.txt")
        for item in items:
            restaurant.add_menu_item(item)
    except FileNotFoundError:
        print("menu.txt not found. Using a default item.")
        restaurant.add_menu_item(MenuItem("Soup", 4.5, "Starter"))

    order = Order(1)

    print("Menu:")
    number = 1
    for item in restaurant.menu:
        print(str(number) + ". " + str(item))
        number = number + 1

    choice_text = input("Enter item number to add: ")
    try:
        choice = int(choice_text)
        if choice >= 1 and choice <= len(restaurant.menu):
            chosen_item = restaurant.menu[choice - 1]
            order.add_item(chosen_item)
        else:
            print("Invalid item number.")
    except ValueError:
        print("Please enter a number.")

    bill = Bill(order)
    print(bill)
    save_bill("bill_summary.txt", bill)
    print("Bill saved to bill_summary.txt")


if __name__ == "__main__":
    main()

